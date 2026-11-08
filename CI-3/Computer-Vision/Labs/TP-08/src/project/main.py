"""TP-08 : assemblage d'images independant de l'ordre des entrees."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import cv2
import numpy as np


class StitchingError(ValueError):
    """Images incompatibles ou geometrie du panorama invalide."""


def prepare_images(images, max_size):
    """Trier par contenu, supprimer les doublons, limiter la resolution."""
    if max_size < 64:
        raise StitchingError("max_size doit etre au moins 64 pixels.")
    unique = {}
    for image in images:
        if (not isinstance(image, np.ndarray) or image.dtype != np.uint8
                or image.ndim != 3 or image.shape[2] != 3 or image.size == 0):
            raise StitchingError("Chaque image doit etre un tableau BGR uint8 non vide.")
        # Le nom du fichier et sa position dans la liste ne jouent aucun role.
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
        raise StitchingError("Il faut au moins deux images distinctes.")
    return [(digest, unique[digest]) for digest in sorted(unique)]


def corners(image):
    height, width = image.shape[:2]
    return np.float32([[0, 0], [width, 0], [width, height], [0, height]])


def projected_corners(image, homography):
    """Rejeter un horizon projectif qui traverse l'image avant l'allocation."""
    points = corners(image)
    homogeneous = np.column_stack((points, np.ones(4))) @ homography.T
    denominator = homogeneous[:, 2]
    if (not np.isfinite(homogeneous).all() or np.any(abs(denominator) < 1e-8)
            or not (np.all(denominator > 0) or np.all(denominator < 0))):
        raise StitchingError("Une homographie traverse l'horizon projectif.")
    projected = (homogeneous[:, :2] / denominator[:, None]).astype(np.float32)
    if not cv2.isContourConvex(projected):
        raise StitchingError("Une homographie produit un contour degenere.")
    return projected


def match_pair(first, second, features_first, features_second):
    """Correspondances SIFT reciproques, test de Lowe, puis RANSAC."""
    keypoints_first, descriptors_first = features_first
    keypoints_second, descriptors_second = features_second
    if (descriptors_first is None or descriptors_second is None
            or len(descriptors_first) < 2 or len(descriptors_second) < 2):
        return None
    matcher = cv2.BFMatcher(cv2.NORM_L2)

    def ratio_matches(source, target):
        return {pair[0].queryIdx: pair[0].trainIdx
                for pair in matcher.knnMatch(source, target, k=2)
                if len(pair) == 2 and pair[0].distance < 0.75 * pair[1].distance}

    forward = ratio_matches(descriptors_first, descriptors_second)
    backward = ratio_matches(descriptors_second, descriptors_first)
    pairs = [(i, j) for i, j in sorted(forward.items()) if backward.get(j) == i]
    if len(pairs) < 12:
        return None
    source = np.float32([keypoints_first[i].pt for i, _ in pairs])
    target = np.float32([keypoints_second[j].pt for _, j in pairs])
    # Meme sequence RANSAC pour chaque paire, quel que soit l'ordre fourni.
    cv2.setRNGSeed(42)
    homography, mask = cv2.findHomography(source, target, cv2.RANSAC, 3.0)
    if homography is None or mask is None or not np.isfinite(homography).all():
        return None
    inliers = int(mask.sum())
    if inliers < 12 or inliers / len(pairs) < 0.35:
        return None
    try:
        inverse = np.linalg.inv(homography)
        for image, matrix in ((first, homography), (second, inverse)):
            projected = projected_corners(image, matrix)
            area_ratio = abs(cv2.contourArea(projected)) / np.prod(image.shape[:2])
            if not 0.05 <= area_ratio <= 20:
                return None
    except (np.linalg.LinAlgError, StitchingError):
        return None
    return homography, inverse, inliers, len(pairs)


def align_images(images, graph):
    """Choisir une reference centrale, puis un arbre de liens forts (Prim)."""
    count = len(images)
    distances = np.full((count, count), np.inf)
    np.fill_diagonal(distances, 0)
    for i, neighbours in enumerate(graph):
        for j in neighbours:
            distances[i, j] = 1
    for k in range(count):
        distances = np.minimum(distances, distances[:, k, None] + distances[k, None, :])
    if not np.isfinite(distances).all():
        raise StitchingError(
            "Le graphe des recouvrements est deconnecte : toutes les images doivent "
            "etre reliees par des correspondances fiables. Utiliser des vues avec "
            "plus de texture/recouvrement, prises depuis le meme point de vue.")
    reference = min(range(count), key=lambda i: (
        distances[i].sum(), -sum(edge[1] for edge in graph[i].values()), i))
    transforms = {reference: np.eye(3)}
    while len(transforms) < count:
        _, parent, child = min(
            (-edge[1], i, j)
            for i in sorted(transforms) for j, edge in sorted(graph[i].items())
            if j not in transforms)
        # graph[child][parent][0] transforme enfant -> parent.
        transforms[child] = transforms[parent] @ graph[child][parent][0]
    return reference, [transforms[i] for i in range(count)]


def blend_images(images, transforms, max_canvas_pixels=20_000_000):
    """Projection sur un canevas commun et fusion ponderee par les bords."""
    points = np.vstack([projected_corners(image, matrix)
                        for image, matrix in zip(images, transforms)])
    lower = np.floor(points.min(axis=0))
    upper = np.ceil(points.max(axis=0))
    width, height = (int(value) for value in upper - lower)
    if (width <= 0 or height <= 0 or width >= 32767 or height >= 32767
            or width * height > max_canvas_pixels):
        raise StitchingError("Canevas trop grand : reduire --max-size ou changer les vues.")
    translation = np.array([[1, 0, -lower[0]], [0, 1, -lower[1]], [0, 0, 1]])
    accumulated = np.zeros((height, width, 3), np.float32)
    weights = np.zeros((height, width), np.float32)
    for image, matrix in zip(images, transforms):
        h, w = image.shape[:2]
        y, x = np.indices((h, w))
        # Masque geometrique : les pixels noirs reels restent valides.
        weight = np.minimum(np.minimum(x + 1, w - x),
                            np.minimum(y + 1, h - y)).astype(np.float32)
        weight /= weight.max()
        projection = translation @ matrix
        warped_weight = cv2.warpPerspective(weight, projection, (width, height))
        # Premultiplier pour eviter un liseré noir aux bords interpoles.
        warped_color = cv2.warpPerspective(image.astype(np.float32) * weight[:, :, None],
                                          projection, (width, height))
        accumulated += warped_color
        weights += warped_weight
    valid = weights > 1e-6
    if not valid.any():
        raise StitchingError("Le panorama ne contient aucun pixel valide.")
    accumulated[valid] /= weights[valid, None]
    panorama = np.clip(np.rint(accumulated), 0, 255).astype(np.uint8)
    # Rogner selon la couverture, pas selon la couleur des pixels.
    rows, columns = np.nonzero(valid)
    return panorama[rows.min():rows.max() + 1, columns.min():columns.max() + 1]


def stitch_images(images, max_size=1400):
    """Liste d'images BGR -> (panorama BGR, rapport), invariant par permutation.

    Toutes les vues doivent appartenir au meme graphe de recouvrement.
    Le modele suppose une scene plane ou une rotation autour du centre optique.
    L'egalite des pixels est garantie pour un meme contenu et environnement,
    pas entre differentes versions d'OpenCV ou machines.
    """
    prepared = prepare_images(images, max_size)
    ordered = [image for _, image in prepared]
    sift = cv2.SIFT_create(nfeatures=6000)
    features = [sift.detectAndCompute(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), None)
                for image in ordered]
    graph = [{} for _ in ordered]
    matches = []
    for i, j in itertools.combinations(range(len(ordered)), 2):
        result = match_pair(ordered[i], ordered[j], features[i], features[j])
        if result is not None:
            homography, inverse, inliers, total = result
            graph[i][j] = (homography, inliers)
            graph[j][i] = (inverse, inliers)
            matches.append({"first": i, "second": j, "inliers": inliers, "matches": total})
    reference, transforms = align_images(ordered, graph)
    panorama = blend_images(ordered, transforms)
    report = {"images": [{"id": digest, "width": image.shape[1],
                           "height": image.shape[0], "keypoints": len(features[i][0])}
                          for i, (digest, image) in enumerate(prepared)],
              "reference": reference, "pairs": matches,
              "panorama": {"width": panorama.shape[1], "height": panorama.shape[0]}}
    return panorama, report


def read_images(paths):
    images = []
    for path in paths:
        if not path.is_file():
            raise StitchingError(f"Fichier introuvable : {path}")
        # imdecode/imencode fonctionnent aussi avec les chemins Unicode Windows.
        image = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
        if image is None:
            raise StitchingError(f"Image illisible : {path}")
        images.append(image)
    return images


def main():
    folder = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="*", type=Path, help="Vues dans n'importe quel ordre")
    parser.add_argument("-o", "--output", type=Path, default=folder / "output/panorama.png")
    parser.add_argument("--max-size", type=int, default=1400, help="Taille maximale des vues (1400)")
    parser.add_argument("--show", action="store_true", help="Afficher le resultat ; touche pour fermer")
    parser.add_argument("--verify-order", action="store_true", help="Recalculer en ordre inverse et melange")
    args = parser.parse_args()
    paths = args.images or [folder.parent / "exercice 8" / f"img{i}.jpeg" for i in (1, 2)]
    try:
        images = read_images(paths)
        panorama, report = stitch_images(images, args.max_size)
        if args.verify_order:
            shuffled = np.random.default_rng(42).permutation(len(images))
            for order in (list(reversed(range(len(images)))), shuffled):
                other, _ = stitch_images([images[i] for i in order], args.max_size)
                if not np.array_equal(panorama, other):
                    raise StitchingError("Echec de la verification de l'invariance.")
            report["order_verified"] = True
            print("Ordre inverse et melange : panoramas identiques pixel par pixel.")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        success, encoded = cv2.imencode(args.output.suffix, panorama)
        if not success:
            raise StitchingError(f"Impossible d'encoder : {args.output}")
        encoded.tofile(args.output)
        report_path = args.output.with_suffix(args.output.suffix + ".json")
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"{len(report['images'])} images, {len(report['pairs'])} liens fiables.")
        print(f"Panorama : {args.output.resolve()} ({panorama.shape[1]} x {panorama.shape[0]})")
        if args.show:
            scale = min(1, 1500 / panorama.shape[1], 900 / panorama.shape[0])
            preview = cv2.resize(panorama, None, fx=scale, fy=scale)
            cv2.imshow("TP-08 - Image stitching", preview)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    except (StitchingError, OSError, cv2.error) as error:
        parser.exit(1, f"Erreur : {error}\n")


if __name__ == "__main__":
    main()
