import hashlib
from itertools import combinations
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
WINDOW = "TP-08 - Panorama"
IMAGE_PATHS = [ROOT / "images/img1.jpeg", ROOT / "images/img2.jpeg"]
MAX_IMAGE_SIZE = 1400
SIFT_FEATURES = 6000
MATCH_RATIO = 0.75
MIN_MATCHES = 12
MIN_INLIER_RATIO = 0.35
RANSAC_THRESHOLD = 3.0


def prepare_images(images, max_size):
    if max_size < 64:
        raise ValueError("max_size doit etre au moins 64 pixels.")
    unique = {}
    for image in images:
        if (not isinstance(image, np.ndarray) or image.dtype != np.uint8
                or image.ndim != 3 or image.shape[2] != 3 or image.size == 0):
            raise ValueError("Chaque image doit etre un tableau BGR uint8 non vide.")
        digest = hashlib.sha256(str(image.shape).encode() + image.tobytes()).hexdigest()
        if digest in unique:
            continue
        scale = min(1.0, max_size / max(image.shape[:2]))
        if scale < 1:
            image = cv2.resize(image, (max(1, round(image.shape[1] * scale)),
                                       max(1, round(image.shape[0] * scale))),
                               interpolation=cv2.INTER_AREA)
        unique[digest] = image
    if len(unique) < 2:
        raise ValueError("Il faut au moins deux images distinctes.")
    return [unique[digest] for digest in sorted(unique)]


def projected_corners(image, homography):
    height, width = image.shape[:2]
    points = np.float32([[0, 0], [width, 0], [width, height], [0, height]])
    homogeneous = np.column_stack((points, np.ones(4))) @ homography.T
    denominator = homogeneous[:, 2]
    if (not np.isfinite(homogeneous).all() or np.any(abs(denominator) < 1e-8)
            or not (np.all(denominator > 0) or np.all(denominator < 0))):
        raise ValueError("Une homographie traverse l'horizon projectif.")
    projected = (homogeneous[:, :2] / denominator[:, None]).astype(np.float32)
    if not cv2.isContourConvex(projected):
        raise ValueError("Une homographie produit un contour degenere.")
    return projected


def ratio_matches(source, target):
    matcher = cv2.BFMatcher(cv2.NORM_L2)
    return {pair[0].queryIdx: pair[0].trainIdx
            for pair in matcher.knnMatch(source, target, k=2)
            if len(pair) == 2 and pair[0].distance < MATCH_RATIO * pair[1].distance}


def match_pair(first, second, features_first, features_second):
    keypoints_first, descriptors_first = features_first
    keypoints_second, descriptors_second = features_second
    if (descriptors_first is None or descriptors_second is None
            or len(descriptors_first) < 2 or len(descriptors_second) < 2):
        return None
    forward = ratio_matches(descriptors_first, descriptors_second)
    backward = ratio_matches(descriptors_second, descriptors_first)
    pairs = [(i, j) for i, j in sorted(forward.items()) if backward.get(j) == i]
    if len(pairs) < MIN_MATCHES:
        return None
    source = np.float32([keypoints_first[i].pt for i, _ in pairs])
    target = np.float32([keypoints_second[j].pt for _, j in pairs])
    cv2.setRNGSeed(42)
    homography, mask = cv2.findHomography(source, target, cv2.RANSAC, RANSAC_THRESHOLD)
    if homography is None or mask is None or not np.isfinite(homography).all():
        return None
    inliers = int(mask.sum())
    if inliers < MIN_MATCHES or inliers / len(pairs) < MIN_INLIER_RATIO:
        return None
    try:
        inverse = np.linalg.inv(homography)
        for image, matrix in ((first, homography), (second, inverse)):
            projected = projected_corners(image, matrix)
            area_ratio = abs(cv2.contourArea(projected)) / np.prod(image.shape[:2])
            if not 0.05 <= area_ratio <= 20:
                return None
    except (np.linalg.LinAlgError, ValueError):
        return None
    return homography, inverse, inliers


def align_images(graph):
    count = len(graph)
    distances = np.full((count, count), np.inf)
    np.fill_diagonal(distances, 0)
    for i, neighbours in enumerate(graph):
        for j in neighbours:
            distances[i, j] = 1
    for k in range(count):
        distances = np.minimum(distances, distances[:, k, None] + distances[k, None, :])
    if not np.isfinite(distances).all():
        raise ValueError("Images sans recouvrement fiable : ajouter une vue intermediaire ou changer les photos.")
    reference = min(range(count), key=lambda i: (
        distances[i].sum(), -sum(edge[1] for edge in graph[i].values()), i))
    transforms = {reference: np.eye(3)}
    while len(transforms) < count:
        _, parent, child = min(
            (-edge[1], i, j)
            for i in sorted(transforms) for j, edge in sorted(graph[i].items())
            if j not in transforms)
        transforms[child] = transforms[parent] @ graph[child][parent][0]
    return [transforms[i] for i in range(count)]


def blend_images(images, transforms, max_canvas_pixels=20_000_000):
    points = np.vstack([projected_corners(image, matrix)
                        for image, matrix in zip(images, transforms)])
    lower = np.floor(points.min(axis=0))
    upper = np.ceil(points.max(axis=0))
    width, height = (int(value) for value in upper - lower)
    if (width <= 0 or height <= 0 or width >= 32767 or height >= 32767
            or width * height > max_canvas_pixels):
        raise ValueError("Canevas trop grand : reduire MAX_IMAGE_SIZE ou changer les vues.")
    translation = np.array([[1, 0, -lower[0]], [0, 1, -lower[1]], [0, 0, 1]])
    accumulated = np.zeros((height, width, 3), np.float32)
    weights = np.zeros((height, width), np.float32)
    for image, matrix in zip(images, transforms):
        h, w = image.shape[:2]
        y, x = np.indices((h, w))
        weight = np.minimum(np.minimum(x + 1, w - x),
                            np.minimum(y + 1, h - y)).astype(np.float32)
        weight /= weight.max()
        projection = translation @ matrix
        warped_weight = cv2.warpPerspective(weight, projection, (width, height))
        warped_color = cv2.warpPerspective(image.astype(np.float32) * weight[:, :, None],
                                          projection, (width, height))
        accumulated += warped_color
        weights += warped_weight
    valid = weights > 1e-6
    if not valid.any():
        raise ValueError("Le panorama ne contient aucun pixel valide.")
    accumulated[valid] /= weights[valid, None]
    panorama = np.clip(np.rint(accumulated), 0, 255).astype(np.uint8)
    rows, columns = np.nonzero(valid)
    return panorama[rows.min():rows.max() + 1, columns.min():columns.max() + 1]


def panel(image, title, width, height=600):
    scale = min(width / image.shape[1], height / image.shape[0])
    resized = cv2.resize(image, (max(1, round(image.shape[1] * scale)),
                                 max(1, round(image.shape[0] * scale))),
                         interpolation=cv2.INTER_AREA)
    canvas = np.full((height + 35, width, 3), 30, np.uint8)
    y, x = 35 + (height-resized.shape[0]) // 2, (width-resized.shape[1]) // 2
    canvas[y:y+resized.shape[0], x:x+resized.shape[1]] = resized
    cv2.putText(canvas, title, (10, 24), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 1, cv2.LINE_AA)
    return canvas


images = []
for path in IMAGE_PATHS:
    image = cv2.imread(str(path))
    if image is None:
        raise FileNotFoundError(f"Impossible de lire l'image : {path}")
    images.append(image)
input_images = images
images = prepare_images(images, MAX_IMAGE_SIZE)
sift = cv2.SIFT_create(nfeatures=SIFT_FEATURES)
features = [sift.detectAndCompute(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), None)
            for image in images]
graph = [{} for _ in images]
for first, second in combinations(range(len(images)), 2):
    match = match_pair(images[first], images[second], features[first], features[second])
    if match is not None:
        homography, inverse, inliers = match
        graph[first][second] = (homography, inliers)
        graph[second][first] = (inverse, inliers)
transforms = align_images(graph)
panorama = blend_images(images, transforms)
input_height = 800 // len(input_images) - 35
left = np.vstack([panel(image, path.name, 400, input_height)
                  for path, image in zip(IMAGE_PATHS, input_images)])
preview = np.hstack((left, panel(panorama, "Panorama", 800, left.shape[0] - 35)))

try:
    cv2.namedWindow(WINDOW, cv2.WINDOW_AUTOSIZE)
    cv2.imshow(WINDOW, preview)
    while cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) >= 1:
        if cv2.waitKey(30) & 0xFF in (27, ord("q"), ord("Q")):
            break
finally:
    cv2.destroyAllWindows()
