"""Comparer les points SURF avant et apres transformations."""
from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np


def create_surf():
    message = ("SURF indisponible : utiliser OpenCV avec opencv_contrib "
               "et OPENCV_ENABLE_NONFREE=ON. Aucun autre detecteur n'est utilise.")
    if not hasattr(cv2, "xfeatures2d") or not hasattr(cv2.xfeatures2d, "SURF_create"):
        raise RuntimeError(message)
    try:
        # Augmenter hessianThreshold pour obtenir moins de points.
        return cv2.xfeatures2d.SURF_create(hessianThreshold=20000)
    except cv2.error as error:
        raise RuntimeError(message) from error


def show_corners(image, detector=None):
    if detector is None:
        detector = create_surf()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    keypoints = detector.detect(gray, None)
    result = image.copy()
    for keypoint in keypoints:
        x, y = np.round(keypoint.pt).astype(int)
        cv2.circle(result, (x, y), 5, (0, 0, 255), -1)
    return result, len(keypoints)


def transform_images(image):
    height, width = image.shape[:2]
    angle = 30
    matrix = cv2.getRotationMatrix2D((width / 2, height / 2), angle, 1)
    cosine, sine = abs(matrix[0, 0]), abs(matrix[0, 1])
    new_width = int(np.ceil(width * cosine + height * sine))
    new_height = int(np.ceil(height * cosine + width * sine))
    matrix[0, 2] += (new_width - width) / 2
    matrix[1, 2] += (new_height - height) / 2
    rotated = cv2.warpAffine(image, matrix, (new_width, new_height),
                             borderValue=(255, 255, 255))

    dx, dy = 60, 40
    translation = np.float32([[1, 0, dx], [0, 1, dy]])
    translated = cv2.warpAffine(image, translation, (width + dx, height + dy),
                                borderValue=(255, 255, 255))
    resized = cv2.resize(image, None, fx=0.5, fy=0.5,
                         interpolation=cv2.INTER_AREA)
    return [("Originale", image), ("Rotation 30 deg", rotated),
            ("Translation (+60, +40) px", translated),
            ("Redimensionnement x0.5", resized)]


def main():
    path = Path(__file__).resolve().parent / "shape.jpg"
    image = cv2.imread(str(path))
    if image is None:
        raise FileNotFoundError(f"Impossible de lire : {path}")

    detector = create_surf()
    figure, axes = plt.subplots(2, 2, figsize=(12, 9))
    for axis, (title, transformed) in zip(axes.flat, transform_images(image)):
        # Detecter a nouveau les coins dans chaque image transformee.
        result, count = show_corners(transformed, detector)
        axis.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        axis.set_title(f"{title} | {count} points")
        axis.axis("off")
    figure.suptitle(f"SURF - {path.name}")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
