# Computer Vision — Fiche QCM Code

**Python · NumPy · OpenCV · ENSAM Casablanca**

Pour chaque appel, repérer **entrée → paramètres → sortie → cas d’échec**. Les valeurs numériques sont des exemples. Les blocs par section partagent les variables de départ `img`, `gray`, `rgb`, `h`, `w`.

**Index** · [Images et couleurs](#images) · [Vidéo et interface](#interface) · [Transformations](#transformations) · [Histogrammes et masques](#masques) · [Filtres et contours](#filtres) · [Points et descripteurs](#points) · [Matching et homographie](#matching) · [Applications](#applications) · [Formules](#formules)

<a id="images"></a>
## 1. Images et couleurs · C1, TP1–2

```python
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)
if img is None:
    raise FileNotFoundError("image.jpg")
h, w = img.shape[:2]
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
b, g, r = cv2.split(img)
img_bgr = cv2.merge((b, g, r))
saved = cv2.imwrite("gray.png", gray)  # booléen
plt.imshow(rgb)                         # plt.imshow(gray, cmap="gray") pour le gris
```

| Code ou valeur                                 | À lire                                                                                 |
| ---------------------------------------------- | -------------------------------------------------------------------------------------- |
| `imread(path, 1 / 0 / -1)`                     | `1` BGR sans alpha · `0` gris · `-1` canaux/profondeur d’origine · échec → `None`      |
| `img[y, x]` / `img[y, x, 2]`                   | Pixel BGR / composante rouge. Un point géométrique s’écrit `(x, y)`.                   |
| `img.shape`, `dtype`, `size`, `nbytes`         | Dimensions `(H,W,C)` ou `(H,W)` · type · nombre d’éléments · octets                    |
| `np.zeros((h,w,3), np.uint8)`                  | Canevas noir. `np.full((h,w,3), 255, np.uint8)` → blanc.                               |
| `img.copy()`                                   | Copie indépendante. Une tranche NumPy comme `img[10:30, 20:60]` partage les données.   |
| `cv2.imshow("Image", img)` / `plt.imshow(rgb)` | OpenCV BGR / Matplotlib RGB. `plt.subplot(1,3,2)` → grille 1×3, case 2.                |
| HSV `uint8`                                    | H = teinte `0–179` · S = saturation `0–255` · V = valeur `0–255` avec `COLOR_BGR2HSV`. |

<a id="interface"></a>
## 2. Vidéo, dessin et événements · TP1–3

```python
cap = cv2.VideoCapture(0)               # index caméra, ou chemin d’une vidéo
if not cap.isOpened():
    raise RuntimeError("Capture indisponible")
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # demande au pilote
while True:
    ok, frame = cap.read()              # booléen, image BGR
    if not ok:
        break                          # échec ou fin de vidéo
    cv2.imshow("Video", frame)
    if (cv2.waitKey(30) & 0xFF) == 27:
        break                          # 27 = Échap
cap.release()
cv2.destroyAllWindows()
```

`waitKey(0)` attend une touche · `waitKey(30)` temporise et traite les événements · `ord("q")` donne le code de `q`. Propriétés caméra `CAP_PROP_FRAME_HEIGHT`, `CAP_PROP_FPS`, `CAP_PROP_BRIGHTNESS`, `CAP_PROP_CONTRAST`, `CAP_PROP_SATURATION`, `CAP_PROP_HUE` selon le pilote.

```python
canvas = img.copy()
cv2.line(canvas, (10, 20), (90, 60), (0, 255, 0), 2, cv2.LINE_AA)
cv2.rectangle(canvas, (10, 10), (50, 40), (255, 0, 0), 2)
cv2.circle(canvas, (60, 60), 10, (0, 0, 255), cv2.FILLED)
cv2.ellipse(canvas, (60, 60), (30, 15), 20, 0, 180, (0, 255, 255), 2)
pts = np.int32([[10, 10], [50, 10], [30, 40]]).reshape(-1, 1, 2)
cv2.polylines(canvas, [pts], True, (255, 0, 255), 2)
cv2.fillPoly(canvas, [pts], (255, 0, 255))
cv2.putText(canvas, "TP", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
```

| Appel                    | Paramètres à repérer                                                                                                               |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- |
| Dessin                   | Modifie l’image sur place. `thickness=2` → contour, `-1`/`FILLED` → remplissage des formes compatibles. `LINE_AA` → anticrénelage. |
| `circle` / `ellipse`     | Centre puis rayon / demi-axes. Pour `ellipse`, `20` = rotation et `0,180` = début/fin de l’arc, en degrés.                         |
| `polylines` / `fillPoly` | Liste de tableaux de points `int32`. `True` ferme le tracé de `polylines`.                                                         |
| `putText`                | Origine sur la ligne de base, police, échelle, couleur, épaisseur.                                                                 |

```python
def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(x, y)

def on_slide(value):
    print(value)

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", on_mouse)            # passer la fonction
cv2.createTrackbar("Seuil", "Image", 50, 255, on_slide)
value = cv2.getTrackbarPos("Seuil", "Image")
cv2.imshow("Image", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

`50` = position initiale, `255` = maximum. Souris `EVENT_LBUTTONDOWN` → début, `EVENT_MOUSEMOVE` → aperçu sur copie, `EVENT_LBUTTONUP` → validation. `flags` indique l’état des boutons/modificateurs.

**Gestes TP3** · Cercle `rayon = int(np.hypot(x-x0, y-y0))`. Polygone → accumuler les clics, puis `polylines`. Crop par glisser → trier séparément les deux `x` et les deux `y`, puis `img[y0:y1, x0:x1]`.

<a id="transformations"></a>
## 3. Géométrie, intensité et fusion · TP4

```python
roi = img[20:80, 10:60].copy()         # y d’abord, bornes de fin exclues
small = cv2.resize(img, (320, 240), interpolation=cv2.INTER_AREA)
scaled = cv2.resize(img, None, fx=1.0, fy=1.5)
M = cv2.getRotationMatrix2D((w / 2, h / 2), 30, 1.0)
rotated = cv2.warpAffine(img, M, (w, h))
T = np.float32([[1, 0, 40], [0, 1, 20]])
shifted = cv2.warpAffine(img, T, (w, h))

# src et dst contiennent quatre points correspondants, dans le même ordre.
src = np.float32([[0, 0], [w-1, 0], [w-1, h-1], [0, h-1]])
dst = np.float32([[0, 0], [319, 0], [319, 239], [0, 239]])
P = cv2.getPerspectiveTransform(src, dst)
rectified = cv2.warpPerspective(img, P, (320, 240))

bright = np.clip(img.astype(np.float32) + 30, 0, 255).astype(np.uint8)
contrast = np.clip(1.4 * img.astype(np.float32), 0, 255).astype(np.uint8)
blend = cv2.addWeighted(img, 0.7, rotated, 0.3, 0)
```

| Appel                                       | Paramètres et sortie                                                                                     |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `resize(img, dsize, ...)`                   | Taille `(W,H)` ou facteurs `fx,fy`. `INTER_AREA` → réduction, `INTER_LINEAR` → interpolation bilinéaire. |
| `getRotationMatrix2D(center, angle, scale)` | Angle positif antihoraire, facteur d’échelle `1` → inchangée. Sortie `2×3`.                              |
| `warpAffine` / `warpPerspective`            | Matrice `2×3` / `3×3`, puis taille du canevas `(W,H)`. Canevas trop petit → résultat coupé.              |
| `addWeighted(a, alpha, b, beta, gamma)`     | `alpha*a + beta*b + gamma`, images compatibles. `gamma` est un décalage.                                 |
| `uint8` / `cv2.add`                         | Addition NumPy `uint8` → débordement modulo 256. `cv2.add` sur `uint8` → saturation.                     |

**TP4 POO** · Une méthode d’instance reçoit `self`. Le tableau à copier ou à passer à OpenCV est `objet.image` dans la classe du TP.

<a id="masques"></a>
## 4. Histogrammes, masques et morphologie

```python
hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).ravel()
p = hist / hist.sum()                  # histogramme normalisé, image non vide
used, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
mask = cv2.inRange(hsv, np.array([35, 50, 50]), np.array([85, 255, 255]))
selected = cv2.bitwise_and(img, img, mask=mask)

K = np.ones((3, 3), np.uint8)
eroded = cv2.erode(mask, K, iterations=1)
dilated = cv2.dilate(mask, K, iterations=1)
opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, K)
closed = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, K)
```

| Appel                                                | Paramètres et sortie                                                                                                  |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `calcHist(images, channels, mask, histSize, ranges)` | `[0]` canal gris (ou B si BGR), `None` tous les pixels, 256 classes sur `[0,256[`. Histogramme brut → effectifs.      |
| `threshold(gray, 127, 255, THRESH_BINARY)`           | `>127` → `255`, sinon `0`. Renvoie seuil utilisé et image. `THRESH_OTSU` combiné au mode binaire → seuil automatique. |
| `inRange(src, low, high)`                            | Bornes inclusives sur tous les canaux. Sortie mono-canal `uint8` 0/255.                                               |
| `bitwise_and(a, a, mask=mask)`                       | Conserve les pixels où le masque est non nul, met les autres à zéro dans la nouvelle sortie.                          |
| Érosion / dilatation                                 | Minimum / maximum local. Blanc → rétrécit / grandit.                                                                  |
| Ouverture / fermeture                                | Érosion puis dilatation → retire petites taches blanches. Inverse → comble petites coupures.                          |

**Caractérisation** · Histogramme = distribution, positions perdues. Texture = variations locales, exemples LBP/GLCM. Région = zone, contour = frontière, point d’intérêt = position locale, descripteur = vecteur de mesures.

<a id="filtres"></a>
## 5. Bruit, filtres, dérivées et contours · TP7

```python
K = np.ones((3, 3), np.float32) / 9
mean = cv2.blur(gray, (5, 5))
custom = cv2.filter2D(gray, -1, K)
smooth = cv2.GaussianBlur(gray, (5, 5), sigmaX=1.2)
median = cv2.medianBlur(gray, 5)
bilateral = cv2.bilateralFilter(gray, 9, 75, 75)

gx = cv2.Sobel(smooth, cv2.CV_32F, 1, 0, ksize=3)
gy = cv2.Sobel(smooth, cv2.CV_32F, 0, 1, ksize=3)
mag = cv2.magnitude(gx, gy)
angle = np.arctan2(gy, gx)
lap = cv2.Laplacian(smooth, cv2.CV_32F, ksize=1)
lap_view = cv2.convertScaleAbs(lap)      # absolu + conversion 8 bits, pour affichage
sharp = np.clip(smooth.astype(np.float32) - 0.5 * lap, 0, 255).astype(np.uint8)

edges = cv2.Canny(smooth, 50, 150, apertureSize=3, L2gradient=True)
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
overlay = img.copy()
cv2.drawContours(overlay, contours, -1, (0, 255, 0), 1)
```

| Appel                                               | Paramètres et sortie                                                                                                                         |
| --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `blur(src, (5,5))` / `filter2D(src, -1, K)`         | Moyenne uniforme / noyau personnalisé. `-1` conserve la profondeur. `filter2D` calcule une corrélation.                                      |
| `GaussianBlur(src, (5,5), sigmaX)`                  | Fenêtre impaire ici. `sigmaX` ↑ → poids plus étalés. `0` → déduit de la fenêtre. `sigmaY=0` reprend `sigmaX` s’il est fourni.                |
| `medianBlur(src, 5)`                                | `5` = côté impair. Médiane → sel et poivre.                                                                                                  |
| `bilateralFilter(src, d, sigmaColor, sigmaSpace)`   | Diamètre · tolérance aux écarts d’intensité · portée spatiale. Préserve mieux les bords.                                                     |
| `Sobel(src, ddepth, dx, dy, ksize=3)`               | `dx,dy` = ordres des dérivées, `ksize` = taille du noyau. `(1,0)` répond aux bords verticaux. `CV_32F` conserve le signe.                    |
| `Laplacian(src, ddepth, ksize=1)`                   | Dérivée seconde `Ixx + Iyy`. Signes utiles pour les passages par zéro.                                                                       |
| `Canny(src, low, high, ...)`                        | Seuils bas/haut · `apertureSize` = taille Sobel · L2 = `sqrt(gx²+gy²)`, défaut L1 = `abs(gx)+abs(gy)`. Sortie 0/255.                         |
| `findContours(mask, mode, method)`                  | `RETR_EXTERNAL` → externes, `RETR_TREE` → hiérarchie complète. `CHAIN_APPROX_SIMPLE` compresse les segments. Retour `(contours, hierarchy)`. |
| `drawContours(img, contours, -1, color, thickness)` | `-1` = tous les contours. Épaisseur `-1` = remplissage.                                                                                      |

**Chaîne Canny** · Lissage explicite → gradient → suppression des non-maxima → double seuil → hystérésis. Les faibles reliés aux forts restent. Seuils ↑ → risque de perdre des bords. Passer `smooth` à Canny, qui calcule son gradient.

```python
rng = np.random.default_rng(0)
gaussian_noise = rng.normal(0, 15, gray.shape)      # moyenne, sigma, dimensions
uniform_noise = rng.uniform(-30, 30, gray.shape)    # min, max, dimensions
noisy = np.clip(gray.astype(np.float32) + gaussian_noise, 0, 255).astype(np.uint8)
u = rng.random(gray.shape)
sp = gray.copy()
sp[u < 0.025] = 0                                 # poivre
sp[u >= 0.975] = 255                               # sel, taux total attendu 5 %
restored = cv2.medianBlur(sp, 5)
mse = np.mean((gray.astype(np.float32) - restored.astype(np.float32)) ** 2)
```

**MSE** · Référence propre et résultat filtré de même taille, convertir avant soustraction. Un noyau normalisé de somme 1 préserve une zone constante. Un noyau dérivatif de somme 0 y donne zéro.

<a id="points"></a>
## 6. Points d’intérêt et descripteurs · TP8

```python
R = cv2.cornerHarris(np.float32(gray), blockSize=2, ksize=3, k=0.04)
marked = img.copy()
if R.max() > 0:
    marked[(R == cv2.dilate(R, None)) & (R > 0.01 * R.max())] = (0, 0, 255)

corners = cv2.goodFeaturesToTrack(gray, maxCorners=100, qualityLevel=0.01, minDistance=10)
fast = cv2.FastFeatureDetector_create(threshold=20, nonmaxSuppression=True)
fast_kp = fast.detect(gray, None)

sift = cv2.SIFT_create(nfeatures=500, contrastThreshold=0.04)
orb = cv2.ORB_create(nfeatures=500, scaleFactor=1.2, nlevels=8, WTA_K=2)
kp, des = sift.detectAndCompute(gray, None)  # None = aucun masque
orb_kp, orb_des = orb.detectAndCompute(gray, None)
view = cv2.drawKeypoints(img, kp, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
```

| Méthode                                                                                     | Paramètres essentiels                                                                                                                                                                             | Sortie                                                                                                                                  |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **Harris** `cornerHarris`                                                                   | `blockSize` voisinage · `ksize` Sobel · `k` pénalité dans `det(M) − k·trace(M)²`                                                                                                                  | Carte de scores `(H,W)`. Grands maxima positifs → coins.                                                                                |
| **Shi–Tomasi** `goodFeaturesToTrack`                                                        | `maxCorners` plafond · `qualityLevel` fraction du meilleur score · `minDistance` espacement en px · `useHarrisDetector=True` change le score                                                      | Coordonnées `(N,1,2)` ou `None`. Score Shi–Tomasi `min(λ₁,λ₂)`.                                                                         |
| **FAST** `FastFeatureDetector_create`                                                       | `threshold` contraste · `nonmaxSuppression` élimine réponses voisines plus faibles                                                                                                                | `KeyPoint` via `.detect`. Arc de pixels clairs/sombres sur un cercle de 16.                                                             |
| **SIFT** `SIFT_create`                                                                      | `nfeatures` nombre de meilleurs points visé · `nOctaveLayers` couches/octave · `contrastThreshold` ↑ → rejette plus de points faibles · `edgeThreshold` ↑ → filtre moins de points sur les arêtes | DoG multi-échelle + orientation. `(N,128)` `float32` usuel → `NORM_L2`.                                                                 |
| **SURF** `cv2.xfeatures2d.SURF_create(hessianThreshold=400, extended=False, upright=False)` | Seuil Hessien ↑ → moins de points · `extended=True` → 128 · `upright=True` → sans orientation                                                                                                     | Filtres boîte + image intégrale, descripteur Haar. 64 flottants par défaut → `NORM_L2`. Compilation contrib/nonfree compatible requise. |
| **ORB** `ORB_create`                                                                        | `nfeatures` plafond · `scaleFactor` pas d’échelle · `nlevels` niveaux · `WTA_K` règle de comparaison                                                                                              | FAST orienté + BRIEF tourné. `(N,32)` `uint8` par défaut, **32 octets**. `WTA_K=2` → `NORM_HAMMING`, `3/4` → `NORM_HAMMING2`.           |

`kp[i].pt` = `(x,y)`, `.size` = diamètre, `.angle` = orientation, `.response` = score. `detectAndCompute` → points et descripteurs alignés. Vérifier `des is None` avant matching. La dilatation seule étend les réponses de Harris. À matrice `M` fixe, `k` ↑ → score `R` ↓. Pour Shi–Tomasi, `qualityLevel` ou `minDistance` ↑ → sélection plus stricte.

<a id="matching"></a>
## 7. Matching, homographie et projection · TP8

```python
def locate_object(a, b):                # a = objet gris, b = scène grise
    sift = cv2.SIFT_create()
    k1, d1 = sift.detectAndCompute(a, None)
    k2, d2 = sift.detectAndCompute(b, None)
    if d1 is None or d2 is None or len(d2) < 2:
        return None

    bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
    pairs = bf.knnMatch(d1, d2, k=2)
    good = [p[0] for p in pairs if len(p) == 2 and p[0].distance < 0.7 * p[1].distance]
    if len(good) < 4:
        return None

    src = np.float32([k1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
    dst = np.float32([k2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
    H, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
    if H is None or inliers is None or inliers.sum() < 4:
        return None
    ha, wa = a.shape
    box = np.float32([[0, 0], [wa-1, 0], [wa-1, ha-1], [0, ha-1]]).reshape(-1, 1, 2)
    return H, inliers, cv2.perspectiveTransform(box, H)
```

| Appel ou valeur                                     | À lire                                                                                                                                                                                                                    |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `BFMatcher(normType, crossCheck=True).match(d1,d2)` | Meilleurs voisins réciproques. Pour `knnMatch(k=2)`, utiliser `crossCheck=False`.                                                                                                                                         |
| `knnMatch(d1,d2,k=2)`                               | Jusqu’à deux voisins cibles par descripteur source. `queryIdx` indexe la source, `trainIdx` la cible.                                                                                                                     |
| `m.distance < 0.7 * n.distance`                     | Lowe. `m` meilleur, `n` deuxième. `0.7 → 0.8` assouplit le test.                                                                                                                                                          |
| `drawMatches(a,k1,b,k2,good[:20],None)`             | Dessine les 20 premières correspondances retenues.                                                                                                                                                                        |
| `findHomography(src,dst,RANSAC,5.0)`                | `5.0` = tolérance de reprojection en px. `maxIters` limite les essais, `confidence` fixe la confiance visée. H `3×3` source→destination, masque d’inliers `0/1`. Quatre paires au minimum en configuration non dégénérée. |
| `perspectiveTransform(points,H)`                    | Projette des points. `warpPerspective(img,H,(W,H_out))` rééchantillonne une image.                                                                                                                                        |

**RANSAC** · Échantillon → H → erreurs → inliers → meilleur consensus. Un seuil plus grand accepte plus d’erreur. Vérifier H, nombre et répartition des inliers. Une seule H convient à un plan ou à une rotation autour du centre optique.

**Piège du TP8 ex. 9** · Avec trois bons matches, `if len(good) >= 4` est sauté. La suite du script essaie quand même de lire `w`, puis échoue. La fonction ci-dessus s’arrête avant cette projection.

<a id="applications"></a>
## 8. Applications · Work et TP visages

| Pipeline            | Appels ou paramètres à reconnaître                                                                                                                                                              |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Filtrage interactif | Curseurs → noyau impair `max(3, 2*(value//2)+1)` → filtre → Sobel pour affichage → Canny sur l’image filtrée → contours sur copie. Ordonner les seuils avec `sorted((low, high))`.              |
| Pièces              | Gris → gaussien → Canny → fermeture → contours/ellipses, ou Hough sur le gris lissé → calibration → diamètre le plus proche.                                                                    |
| Panorama            | SIFT → Lowe dans les deux sens + réciprocité → H/RANSAC → projection des coins → canevas commun → `warpPerspective` → fusion pondérée. Vérifier inliers et recouvrement. Parallaxe → décalages. |
| Visage              | Détecter la boîte → encoder le visage → comparer à la galerie → appliquer le seuil → nom ou `Unknown`.                                                                                          |
| Maquillage          | Détecter les landmarks → polygones lèvres/sourcils sur image Pillow → couleur et alpha.                                                                                                         |

```python
circles = cv2.HoughCircles(smooth, cv2.HOUGH_GRADIENT, dp=1, minDist=30,
                           param1=120, param2=32, minRadius=15, maxRadius=150)
for c in contours:
    area, perimeter = cv2.contourArea(c), cv2.arcLength(c, True)
    circularity = 4 * np.pi * area / perimeter**2 if perimeter > 0 else 0
    if len(c) >= 5:
        center, axes, angle = cv2.fitEllipse(c)
```

`HoughCircles` → `(1,N,3)` avec `(x,y,r)` pour cet appel, ou `None`. `dp` = rapport image/accumulateur, `minDist` = espacement des centres, `param1` = seuil haut Canny interne, `param2` = seuil de votes. `arcLength(c, True)` ferme le contour. `fitEllipse` → centre, longueurs d’axes, angle. Calibration dans le même plan `px_par_mm = diamètre_ref_px / diamètre_ref_mm`, puis `diamètre_mm = 2*r / px_par_mm`.

```python
import face_recognition as fr
from PIL import Image, ImageDraw

def identify_face(vec, known_vectors, names, tolerance=0.6):
    if len(known_vectors) == 0:
        return "Unknown"
    distances = fr.face_distance(known_vectors, vec)
    i = int(np.argmin(distances))
    return names[i] if distances[i] <= tolerance else "Unknown"

rgb_face = fr.load_image_file("groupe.jpg")       # RGB
boxes = fr.face_locations(rgb_face, model="hog")
vectors = fr.face_encodings(rgb_face, boxes)       # liste de vecteurs de 128 valeurs
for (top, right, bottom, left), vec in zip(boxes, vectors):
    crop = rgb_face[top:bottom, left:right]
    # Appeler identify_face avec les vecteurs et noms de la galerie, dans le même ordre.

pil = Image.fromarray(rgb_face)
draw = ImageDraw.Draw(pil, "RGBA")
for face in fr.face_landmarks(rgb_face):
    draw.polygon(face["top_lip"], fill=(150, 0, 60, 100))
```

`fr.compare_faces(known_vectors, vec, tolerance=0.6)` → liste de booléens. Tolérance ↓ → plus strict. Premier `True` suit l’ordre de la galerie. Vérifier que la liste d’encodings est non vide avant `[0]`. `model="hog"` ou `"cnn"` choisit le détecteur de `face_locations`. Pour `cv2.imshow`, convertir le crop RGB avec `COLOR_RGB2BGR`.

<a id="formules"></a>
## 9. Repères de cours et formules

| Sujet                     | À retenir                                                                                                                                                                                                       |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Acquisition et numérique  | Lumière → capteur → échantillonnage des positions → quantification des intensités. `b` bits/canal → `2**b` niveaux. Mémoire brute `W*H*C*b/8` octets. Définition `W×H`, résolution en pixels/unité de longueur. |
| Formats et couleur        | Raster = grille, vectoriel = primitives. JPEG avec pertes, PNG sans pertes avec alpha possible. Gris `0.299R + 0.587G + 0.114B`. HSV normalisé `V=max(R,G,B)`, `S=(max-min)/max` si `max>0`.                    |
| Tâches et difficultés     | Classification → classe, détection → boîtes, segmentation → pixels, tracking → positions dans le temps. Bruit, éclairage, échelle, rotation, occultation, point de vue.                                         |
| Caractéristiques          | Harris `det(M)−k·trace(M)²` · Shi–Tomasi `min(λ₁,λ₂)` · SIFT `4×4×8=128` · SURF Hessienne pour détecter, Haar pour décrire · ORB `32×8=256` bits par défaut.                                                    |
| Géométrie                 | H a 8 degrés de liberté. `p' ~ H @ p` → diviser les deux premières coordonnées par la troisième.                                                                                                                |
| Mesures                   | MSE `mean((ref-result)**2)` · précision `TP/(TP+FP)` · rappel `TP/(TP+FN)` · répétabilité = mêmes structures retrouvées après transformation.                                                                   |
| Autres usages cités en C2 | Seuillage adaptatif/Otsu, segmentation, Hough, flux optique, OCR, QR, 3D, DNN.                                                                                                                                  |

**Sources** · [Cours](Cours/) · [TP1](Labs/TP-01/) · [TP2](Labs/TP-02/) · [TP3](Labs/TP-03/) · [TP4](Labs/TP-04/) · [TP7](Labs/TP-07/) · [TP8](Labs/TP-08/) · [Applications Work](Labs/Work/) · [TP visages](TPs/) · [OpenCV, points et contours](https://docs.opencv.org/4.x/dd/d1a/group__imgproc__feature.html) · [OpenCV, SIFT](https://docs.opencv.org/4.x/d7/d60/classcv_1_1SIFT.html) · [OpenCV, homographie](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html) · [face_recognition](https://face-recognition.readthedocs.io/en/latest/face_recognition.html).

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
