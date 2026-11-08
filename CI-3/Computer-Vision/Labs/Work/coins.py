from dataclasses import dataclass
from decimal import Decimal
import math
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
WINDOW = "Pieces - MAD"
HEADER_HEIGHT = 105

MIN_RADIUS = 15
MAX_RADIUS = 150
CANNY_HIGH = 120
HOUGH_THRESHOLD = 32

SOURCE = "image"
CAMERA_ID = 0
IMAGE_PATH = ROOT / "images/coins.jpg"

# MAD -> diametre en mm
COIN_VALUES = {
    0.10: 20.0,
    0.20: 23.0,
    0.50: 21.0,
    1.00: 24.0,
    2.00: 26.0,
    5.00: 25.0,
    10.00: 27.0,
}


@dataclass(frozen=True)
class Denomination:
    name: str
    centimes: int
    diameter_mm: float


@dataclass(frozen=True)
class Coin:
    x: float
    y: float
    radius: float


def supported_values(coin_values=None):
    mapping = COIN_VALUES if coin_values is None else coin_values
    values = []
    for amount, diameter in mapping.items():
        centimes = Decimal(str(amount)) * 100
        diameter = float(diameter)
        if (not centimes.is_finite() or centimes <= 0
                or centimes != centimes.to_integral_value()
                or not math.isfinite(diameter) or diameter <= 0):
            raise ValueError("Piece : valeur MAD positive a deux decimales et diametre positif requis.")
        values.append(Denomination(f"{amount:g} MAD", int(centimes), diameter))
    if not values:
        raise ValueError("Ajouter au moins une piece dans COIN_VALUES.")
    return values


def detect_coins(image, min_radius=MIN_RADIUS, max_radius=MAX_RADIUS,
                 canny_high=CANNY_HIGH, sensitivity=HOUGH_THRESHOLD):
    if min_radius < 3 or max_radius < min_radius:
        raise ValueError("Rayons invalides : 3 <= minimum <= maximum.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 1.2)
    edges = cv2.Canny(blurred, max(1, canny_high // 2), max(2, canny_high))
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    candidates = []
    for contour in contours:
        area, perimeter = cv2.contourArea(contour), cv2.arcLength(contour, True)
        if perimeter == 0 or len(contour) < 5:
            continue
        if 4 * np.pi * area / perimeter**2 < 0.78:
            continue
        (x, y), (a, b), _ = cv2.fitEllipse(contour)
        radius = (a + b) / 4
        if min(a, b) / max(a, b) >= 0.85 and area / (np.pi * radius**2) >= 0.85:
            candidates.append(Coin(x, y, radius))
    circles = cv2.HoughCircles(
        blurred, cv2.HOUGH_GRADIENT, dp=1, minDist=max(8, min_radius * 1.5),
        param1=max(2, canny_high), param2=max(10, sensitivity),
        minRadius=min_radius, maxRadius=max_radius)
    if circles is not None:
        distance = cv2.distanceTransform(255 - edges, cv2.DIST_L2, 3)
        angles = np.linspace(0, 2 * np.pi, 90, endpoint=False)
        height, width = gray.shape
        for x, y, radius in circles[0]:
            xs = np.rint(x + radius * np.cos(angles)).astype(int)
            ys = np.rint(y + radius * np.sin(angles)).astype(int)
            if xs.min() < 1 or ys.min() < 1 or xs.max() >= width-1 or ys.max() >= height-1:
                continue
            if np.mean(distance[ys, xs] < 2.5) >= 0.75:
                candidates.append(Coin(float(x), float(y), float(radius)))
    height, width = gray.shape
    coins = []
    for coin in candidates:
        x, y, r = coin.x, coin.y, coin.radius
        if not min_radius <= r <= max_radius:
            continue
        if x-r <= 1 or y-r <= 1 or x+r >= width-1 or y+r >= height-1:
            continue
        if any(math.hypot(x-c.x, y-c.y) < 0.85 * (r+c.radius) for c in coins):
            continue
        coins.append(coin)
    return sorted(coins, key=lambda c: (round(c.y / 50), c.x)), edges


def classify_coin(coin, values, pixels_per_mm):
    if pixels_per_mm is None:
        return None
    if not math.isfinite(pixels_per_mm) or pixels_per_mm <= 0:
        raise ValueError("L'echelle px/mm doit etre positive et finie.")
    diameter = 2 * coin.radius / pixels_per_mm
    return min(values, key=lambda value: abs(diameter - value.diameter_mm))


def analyze(image, values, pixels_per_mm=None, **settings):
    coins, edges = detect_coins(image, **settings)
    assignments = [classify_coin(c, values, pixels_per_mm) for c in coins]
    total = sum(v.centimes for v in assignments if v is not None)
    unknown = sum(v is None for v in assignments)
    return coins, assignments, total, unknown, edges


def draw_result(image, result, pixels_per_mm):
    coins, assignments, total, _, _ = result
    overlay = image.copy()
    for coin, value in zip(coins, assignments):
        color = (0, 255, 0) if value is not None else (0, 190, 255)
        cv2.circle(overlay, (round(coin.x), round(coin.y)), round(coin.radius),
                   color, 2, cv2.LINE_AA)
        label = f"{value.centimes / 100:.2f} MAD" if value is not None else "?"
        (width, height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        position = (max(5, min(image.shape[1]-width-5, round(coin.x)-width//2)),
                    max(height+2, min(image.shape[0]-4, round(coin.y)+height//2)))
        for thickness, ink in ((3, (0, 0, 0)), (1, color)):
            cv2.putText(overlay, label, position, cv2.FONT_HERSHEY_SIMPLEX,
                        0.5, ink, thickness, cv2.LINE_AA)
    overlay = cv2.copyMakeBorder(overlay, HEADER_HEIGHT, 0, 0, 0,
                                 cv2.BORDER_CONSTANT, value=(30, 30, 30))
    amount = "Montant : -- MAD" if pixels_per_mm is None else f"Montant : {total / 100:.2f} MAD"
    lines = (f"Pieces : {len(coins)}", amount,
             "Cliquez sur la piece de 1 DH pour calibrer")
    for row, line in enumerate(lines):
        for thickness, color in ((3, (0, 0, 0)), (1, (0, 255, 0))):
            cv2.putText(overlay, line, (10, 30 + row * 30), cv2.FONT_HERSHEY_SIMPLEX,
                        0.65, color, thickness, cv2.LINE_AA)
    return overlay


def select_reference(event, x, y, flags, clicks):
    if event == cv2.EVENT_LBUTTONDOWN and y >= HEADER_HEIGHT:
        clicks[:] = [(x, y - HEADER_HEIGHT)]


if SOURCE not in ("image", "camera"):
    raise ValueError('SOURCE doit etre "image" ou "camera".')
values = supported_values()
scale = None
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
        capture.set(cv2.CAP_PROP_FRAME_WIDTH, 960)
        capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    cv2.namedWindow(WINDOW, cv2.WINDOW_AUTOSIZE)
    current_coins, pending_click = [], []
    cv2.setMouseCallback(WINDOW, select_reference, pending_click)
    previous_scale = object()
    while cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) >= 1:
        if capture is not None:
            success, image = capture.read()
            if not success or image is None:
                break
        if pending_click:
            x, y = pending_click.pop()
            clicked = [c for c in current_coins if math.hypot(x-c.x, y-c.y) <= c.radius]
            if clicked:
                scale = 2 * clicked[0].radius / COIN_VALUES.get(1.00, 24.0)
        if capture is not None or scale != previous_scale:
            result = analyze(image, values, scale)
            current_coins = result[0]
            cv2.imshow(WINDOW, draw_result(image, result, scale))
            previous_scale = scale
        if cv2.waitKey(30) & 0xFF in (27, ord("q"), ord("Q")):
            break
finally:
    if capture is not None:
        capture.release()
    cv2.destroyAllWindows()
