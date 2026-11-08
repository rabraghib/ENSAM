from pathlib import Path

import cv2
import numpy as np

FILTERS = ("Gaussien", "Median", "Bilateral", "Moyenneur")
WINDOW = "TP-07 - Pipeline"
ROOT = Path(__file__).resolve().parent
SOURCE = "image"
CAMERA_ID = 0
IMAGE_PATH = ROOT / "images/Originale.jpg"
FILTER_INDEX = 0
KERNEL_SIZE = 5
CANNY_LOW = 50
CANNY_HIGH = 150



def pipeline(image, filter_index=0, kernel=5, low=50, high=150):
    if filter_index not in range(len(FILTERS)):
        raise ValueError("Filtre invalide.")
    if kernel < 3 or kernel > 31 or kernel % 2 == 0:
        raise ValueError("Le noyau doit etre impair, entre 3 et 31.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    if filter_index == 0:
        filtered = cv2.GaussianBlur(gray, (kernel, kernel), 0)
    elif filter_index == 1:
        filtered = cv2.medianBlur(gray, kernel)
    elif filter_index == 2:
        filtered = cv2.bilateralFilter(gray, kernel, 75, 75)
    else:
        filtered = cv2.blur(gray, (kernel, kernel))
    gx = cv2.Sobel(filtered, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(filtered, cv2.CV_32F, 0, 1, ksize=3)
    gradient = cv2.convertScaleAbs(cv2.magnitude(gx, gy))
    edges = cv2.Canny(filtered, min(low, high), max(low, high))
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    overlay = image.copy()
    cv2.drawContours(overlay, contours, -1, (70, 220, 100), 1)
    return gray, filtered, gradient, edges, overlay, len(contours)


def panel(image, title):
    if image.ndim == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    height, width = image.shape[:2]
    scale = min(400 / width, 260 / height)
    resized = cv2.resize(image, (max(1, round(width * scale)),
                                 max(1, round(height * scale))))
    canvas = np.full((295, 400, 3), (30, 25, 22), dtype=np.uint8)
    cv2.rectangle(canvas, (0, 0), (399, 34), (65, 48, 30), -1)
    h, w = resized.shape[:2]
    y, x = 35 + (260 - h) // 2, (400 - w) // 2
    canvas[y:y+h, x:x+w] = resized
    cv2.putText(canvas, title, (10, 24), cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (255, 255, 255), 1, cv2.LINE_AA)
    return canvas


def dashboard(image, result, name, kernel, low, high):
    gray, filtered, gradient, edges, overlay, count = result
    title = f"6. Contours : {count}"
    tiles = [panel(image, "1. Originale"), panel(gray, "2. Gris"),
             panel(filtered, f"3. {name} | {kernel}x{kernel}"),
             panel(gradient, "4. Sobel"),
             panel(edges, f"5. Canny | {low} / {high}"),
             panel(overlay, title)]
    return np.vstack((np.hstack(tiles[:3]), np.hstack(tiles[3:])))



def comparison(image, kernel, low, high):
    rows = []
    for index, name in enumerate(FILTERS):
        _, filtered, _, edges, overlay, count = pipeline(image, index, kernel, low, high)
        rows.append(np.hstack((panel(filtered, name),
                               panel(edges, f"{name} + Canny"),
                               panel(overlay, f"Contours : {count}"))))
    return np.vstack(rows)


def odd_kernel(value):
    valid = max(3, min(31, value | 1))
    if valid != value:
        cv2.setTrackbarPos("Noyau (px impair)", WINDOW, valid)


if SOURCE not in ("image", "camera"):
    raise ValueError('SOURCE doit etre "image" ou "camera".')
image = None
if SOURCE == "image":
    image = cv2.imread(str(IMAGE_PATH))
    if image is None:
        raise FileNotFoundError(f"Impossible de lire l'image : {IMAGE_PATH}")

capture = None
try:
    if SOURCE == "camera":
        capture = cv2.VideoCapture(CAMERA_ID)
        if not capture.isOpened():
            raise RuntimeError(f"Impossible d'ouvrir la camera {CAMERA_ID}.")
        capture.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(WINDOW, 1200, 590)
    defaults = {"Filtre (0-3)": FILTER_INDEX, "Noyau (px impair)": KERNEL_SIZE,
                "Canny bas": CANNY_LOW, "Canny haut": CANNY_HIGH}
    for name, value in defaults.items():
        maximum = 3 if name == "Filtre (0-3)" else 31 if name == "Noyau (px impair)" else 255
        callback = odd_kernel if name == "Noyau (px impair)" else lambda _: None
        cv2.createTrackbar(name, WINDOW, value, maximum, callback)
    previous, show_comparison = None, False
    while cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) >= 1:
        if capture is not None:
            success, image = capture.read()
            if not success or image is None:
                break
        index = cv2.getTrackbarPos("Filtre (0-3)", WINDOW)
        kernel = max(3, cv2.getTrackbarPos("Noyau (px impair)", WINDOW) | 1)
        low, high = sorted((cv2.getTrackbarPos("Canny bas", WINDOW),
                            cv2.getTrackbarPos("Canny haut", WINDOW)))
        state = (index, kernel, low, high, show_comparison)
        if capture is not None or state != previous:
            if show_comparison:
                displayed = comparison(image, kernel, low, high)
            else:
                result = pipeline(image, index, kernel, low, high)
                displayed = dashboard(image, result, FILTERS[index], kernel, low, high)
            cv2.imshow(WINDOW, displayed)
            previous = state
        key = cv2.waitKey(30) & 0xFF
        if key in (27, ord("q"), ord("Q")):
            break
        if key in (ord("c"), ord("C")):
            show_comparison = not show_comparison
            cv2.resizeWindow(WINDOW, 1200, 900 if show_comparison else 590)
        if key in (ord("r"), ord("R")):
            for name, value in defaults.items():
                cv2.setTrackbarPos(name, WINDOW, value)
        if ord("1") <= key <= ord("4"):
            cv2.setTrackbarPos("Filtre (0-3)", WINDOW, key - ord("1"))
finally:
    if capture is not None:
        capture.release()
    cv2.destroyAllWindows()
