# Computer Vision - L'essentiel

## 1. Repères et préparation
**But :** préparer les pixels avant de détecter, décrire ou mesurer.
Pixels : `img[y,x]` ; points : `(x,y)` ; `shape=(H,W,C)` ; taille de sortie : `(W,H)`. OpenCV = BGR ; affichage Matplotlib = RGB.
```python
import cv2
import numpy as np
img = cv2.imread("image.jpg")
if img is None:
    raise FileNotFoundError("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
h, w = gray.shape
```
8 bits = 0..255. Gris : `0.299R+0.587G+0.114B`. Mémoire brute : `W*H*C*b/8` octets. Calculs signés : convertir en flottant.

## 2. Transformations utiles
**But :** isoler, redimensionner, aligner ou mélanger.
```python
roi = img[20:100, 30:150].copy()  # y, x
small = cv2.resize(img, (320, 240),
                   interpolation=cv2.INTER_AREA)
M = cv2.getRotationMatrix2D((w/2,h/2),30,1)
rot = cv2.warpAffine(img, M, (w,h))
```
Crop = extraire ; resize = rééchantillonner. Masque : `INTER_NEAREST`. Affine : 2x3, 3 paires non colinéaires ; perspective : 3x3, 4 paires en position générale. Fusion : `cv2.addWeighted(a,.7,b,.3,0)` sur images compatibles.

## 3. Filtres : réduire le bruit
**Étapes :** identifier le bruit > choisir le filtre > régler le voisinage > vérifier les détails.
- Moyenne : simple ; floute aussi les bords.
- Gaussien : bruit additif / préparation aux dérivées.
- Médian : bruit sel-poivre ; non linéaire.
- Bilatéral : débruiter en préservant mieux les bords ; non linéaire.
```python
avg = cv2.blur(gray, (5,5))
g = cv2.GaussianBlur(gray, (5,5), 1.2)
med = cv2.medianBlur(gray, 5)
bil = cv2.bilateralFilter(gray, 9, 75, 75)
K = np.ones((3,3), np.float32) / 9
custom = cv2.filter2D(gray, -1, K)
```
Noyau = poids du voisinage. Somme 1 : conserve une zone constante ; somme 0 : réponse nulle sur celle-ci. `filter2D` calcule une corrélation ; équivaut à la convolution pour un noyau symétrique centré.

<!-- column -->

## 4. Sobel : variations directionnelles
**But :** mesurer force et direction des changements d'intensité.
**Étapes :** lisser > dériver en x/y > magnitude/orientation.
```python
g = cv2.GaussianBlur(gray, (5,5), 1.2)
gx = cv2.Sobel(g, cv2.CV_32F, 1,0,ksize=3)
gy = cv2.Sobel(g, cv2.CV_32F, 0,1,ksize=3)
mag = cv2.magnitude(gx, gy)
angle = np.arctan2(gy, gx)
view = cv2.convertScaleAbs(mag)
```
`G=sqrt(Ix²+Iy²)` ; `theta=atan2(Iy,Ix)`. Sobel x révèle surtout les bords verticaux. Garder les signes jusqu'au calcul de l'orientation.

## 5. Laplacien : dérivée seconde
**But :** relever les variations rapides ; accentuer les détails ou chercher des passages par zéro après lissage.
**Étapes :** lisser > dérivée seconde > interpréter les signes.
```python
lap = cv2.Laplacian(g, cv2.CV_32F, ksize=3)
view = cv2.convertScaleAbs(lap)
```
`Delta I = Ixx + Iyy`. Sensible au bruit. Laplacien = trace de la Hessienne, pas son déterminant. Une vue en valeur absolue perd les passages par zéro.

## 6. Canny : bords fins et reliés
**But :** produire une carte binaire de bords.
**Étapes :** gaussien > gradient > NMS > deux seuils > hystérésis.
```python
edges = cv2.Canny(g, 50, 150,
                  L2gradient=True)
contours, hierarchy = cv2.findContours(
    edges, cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE)
```
NMS : garde les maxima suivant le gradient. Hystérésis : garde les faibles reliés aux forts. Seuils bas : plus de parasites ; hauts : plus de bords perdus. Canny = pixels de bord ; `findContours` = courbes.

## 7. Masques et morphologie
**But :** sélectionner une région, nettoyer ou reconnecter.
```python
_, mask = cv2.threshold(gray, 0, 255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU)
K = np.ones((3,3), np.uint8)
mask = cv2.morphologyEx(
    mask, cv2.MORPH_CLOSE, K)
```
Blanc = premier plan. Érosion : rétrécit ; dilatation : agrandit. Ouverture = érosion puis dilatation, retire de petits éléments. Fermeture = inverse, comble de petites coupures.

<!-- page -->

## 8. Coins : idée commune
**But :** localiser des points distinctifs pour le suivi ou le matching.
Déplacer une fenêtre : zone uniforme = peu de changement ; bord = changement dans une direction ; coin = plusieurs directions.
`M = [[sum(w*Ix²), sum(w*IxIy)], [sum(w*IxIy), sum(w*Iy²)]]` : matrice des variations locales.
Deux valeurs propres faibles = uniforme ; une forte = bord ; deux fortes = coin.

## 9. Harris : score de coin
**But :** détecter des coins à une échelle donnée.
**Étapes :** gradients > matrice M > score > seuil > maxima locaux.
`R = det(M) - k*trace(M)²` ; `k` souvent 0.04..0.06. Grand R positif = candidat coin.
```python
R = cv2.cornerHarris(
    np.float32(gray), 2, 3, 0.04)
peaks = (R == cv2.dilate(R, None))
peaks &= (R > 0) & (R > .01 * R.max())
marked = img.copy()
marked[peaks] = (0,0,255)
```
`blockSize` = voisinage d'intégration ; `ksize` = Sobel. La sortie est une carte de scores. Harris seul ne fournit pas de descripteur ni d'invariance d'échelle.

## 10. Shi-Tomasi : coins pour le suivi
**But :** choisir des coins bien localisés et espacés.
**Étapes :** matrice M > score `min(lambda1,lambda2)` > seuil relatif > espacement.
```python
pts = cv2.goodFeaturesToTrack(gray,
    maxCorners=100, qualityLevel=.01,
    minDistance=10)
# pts : (N,1,2), ou None
```
`qualityLevel` : fraction du meilleur score ; `minDistance` : distance minimale en pixels.

## 11. FAST : coins rapides
**But :** détecter vite, notamment pour ORB.
**Étapes :** centre > cercle de 16 pixels > arc consécutif plus clair ou plus sombre > NMS.
```python
fast = cv2.FastFeatureDetector_create(
    threshold=20,
    nonmaxSuppression=True)
kp = fast.detect(gray, None)
```
Seuil plus grand = contraste exigé plus fort. FAST seul : pas de descripteur ni d'invariance d'échelle.

<!-- column -->

## 12. Détecter / décrire / matcher
Détecter = où ? Décrire = quelle apparence locale ? Matcher = quel point correspond ?
`KeyPoint` : position `pt`, taille `size`, orientation `angle`. Le descripteur est un vecteur séparé.
Échelle : adapter la taille du voisinage. Orientation : aligner sa description malgré une rotation.

## 13. SIFT : échelle + orientation
**But :** retrouver des structures malgré changement de taille et rotation.
**Étapes :** pyramide gaussienne > DoG > extrema sur 26 voisins > rejets/affinage > orientation > descripteur.
DoG = différence de deux niveaux gaussiens. Description : 4x4 cellules x 8 orientations = 128 valeurs.
```python
detector = cv2.SIFT_create()
kp, des = detector.detectAndCompute(
    gray, None)
# des : (N,128), ou None ; distance L2
```

## 14. SURF : Hessienne + filtres boîte
**But :** détecter et décrire à plusieurs échelles avec des approximations rapides.
**Étapes :** image intégrale > déterminant approché de Hessienne > maxima en position/échelle > orientation > réponses Haar.
`Dxx*Dyy - (0.9*Dxy)²`. 4x4 régions x 4 sommes = 64 valeurs ; version étendue : 128.
```python
# Nécessite une compilation contrib/nonfree
surf = cv2.xfeatures2d.SURF_create(400)
kp, des = surf.detectAndCompute(gray, None)
```
Seuil Hessien plus grand : moins de points. `upright=True` désactive l'orientation.

## 15. ORB : rapide et compact
**But :** décrire et matcher avec peu de mémoire.
**Étapes :** FAST sur pyramide > sélection des points > orientation > BRIEF orienté.
```python
orb = cv2.ORB_create(nfeatures=1000)
kp, des = orb.detectAndCompute(gray, None)
# des : (N,32) uint8 ; 256 bits par point
```
SIFT : 128 valeurs, L2. SURF : 64 valeurs usuelles, L2. ORB : 32 octets, Hamming ; `WTA_K=3/4` : Hamming2.

## 16. Caractérisation globale
**But :** comparer une distribution de couleur/intensité, sans conserver les positions des pixels.
```python
hist = cv2.calcHist(
    [gray], [0], None, [256], [0,256])
hist = hist / gray.size
```
Histogramme global : compact, perd la géométrie. Features locales : utiles sous occlusion partielle. Texture : organisation des motifs ; forme : géométrie des régions/contours.

<!-- page -->

## 17. Feature matching
**But :** associer les points de deux images.
**Étapes :** détecter/décrire > distance adaptée > filtrer l'ambiguïté > vérifier la géométrie.
L2 : distance entre vecteurs réels. Hamming : nombre de bits différents.
```python
# a, b : images en gris déjà chargées
sift = cv2.SIFT_create()
k1, d1 = sift.detectAndCompute(a, None)
k2, d2 = sift.detectAndCompute(b, None)
if d1 is None or d2 is None or len(d2)<2:
    raise ValueError("Pas assez de features")
bf = cv2.BFMatcher(cv2.NORM_L2)
pairs = bf.knnMatch(d1, d2, k=2)
good = [p[0] for p in pairs if len(p)==2
    and p[0].distance < .7*p[1].distance]
```
Ratio de Lowe : `distance1 < r*distance2` ; r plus petit = plus strict. Ex. 20/50 passe à 0.7 ; 20/22 échoue car ambigu.
Alternative : cross-check = meilleurs voisins réciproques.
```python
# Avec descripteurs ORB, WTA_K=2
bf = cv2.BFMatcher(cv2.NORM_HAMMING,
                    crossCheck=True)
matches = bf.match(d1_orb, d2_orb)
```
Cross-check avec `match()` ; ratio avec `knnMatch(k=2)` et cross-check désactivé. `queryIdx` = source ; `trainIdx` = cible. Un match proche peut être faux.

## 18. Homographie et RANSAC
**But :** aligner deux vues d'un plan, localiser une affiche, préparer un panorama.
Homographie : `s*[x',y',1] = H*[x,y,1]` ; matrice 3x3, 8 degrés de liberté, au moins 4 paires en position générale.
**Étapes RANSAC :** tirer 4 paires > estimer H > compter les inliers selon l'erreur de reprojection > répéter > réestimer sur le consensus.
```python
if len(good) < 4:
    raise ValueError("Moins de 4 matches")
src = np.float32([
    k1[m.queryIdx].pt for m in good
]).reshape(-1,1,2)
dst = np.float32([
    k2[m.trainIdx].pt for m in good
]).reshape(-1,1,2)
H, inliers = cv2.findHomography(
    src, dst, cv2.RANSAC, 3.0)
if H is None or inliers is None:
    raise ValueError("Homographie échouée")
if int(inliers.sum()) < 4:
    raise ValueError("Inliers insuffisants")
```

<!-- column -->

## 19. Projeter et aligner
**Suite de l'axe 18 :** H transforme la source a vers la cible b.
```python
ha, wa = a.shape
corners = np.float32([
    [0,0], [wa-1,0],
    [wa-1,ha-1], [0,ha-1]
]).reshape(-1,1,2)
projected = cv2.perspectiveTransform(
    corners, H)
aligned = cv2.warpPerspective(
    a, H, (b.shape[1], b.shape[0]))
```
Points : `perspectiveTransform`. Image : `warpPerspective`. Vérifier aussi répartition des inliers et forme projetée. Une seule H est limitée par la parallaxe ; canevas trop petit = image coupée.

## 20. Applications : retenir la chaîne
- **Panorama :** recouvrement > features > matching > RANSAC/H > canevas commun > warp > mélange > crop. Un mélange ne corrige pas un mauvais alignement.
- **Pièces :** gris > flou > Canny > fermeture > contours > circularité > calibration > diamètre/classe. `circularité=4*pi*A/P²` ; cercle idéal = 1.
- **Visages :** détection > encoding RGB > distance à la galerie > seuil > identité ou Unknown. Landmarks : positions des éléments du visage pour dessiner/maquiller.
- **Interaction :** callback souris = événements ; trackbar = paramètre réglable ; dessin sur une copie pour préserver l'image de calcul.
```python
# Mesurer un contour c
A = cv2.contourArea(c)
P = cv2.arcLength(c, True)
score = 4*np.pi*A/P**2 if P > 0 else 0
```
Mesure réelle : `px_par_mm = pixels_ref/mm_ref`, puis `diamètre_mm = diamètre_px/px_par_mm`. Même plan/échelle nécessaires.

## 21. Évaluer en trois lignes
- Précision = `TP/(TP+FP)` ; rappel = `TP/(TP+FN)` ; répétabilité = retrouver les mêmes structures après transformation.
- Débruitage : comparer au propre, pas au bruité ; MSE faible n'assure pas une meilleure détection.
- Comparer mêmes images/conditions ; juger temps, mémoire, distribution des points et géométrie finale.
```python
err = ref.astype(np.float32)
err -= result.astype(np.float32)
mse = np.mean(err**2)
```

## 22. Pièges à éviter
`None` après lecture/détection ; ROI vide ; BGR/RGB inversés ; uint8 qui déborde ; mauvais ordre (W,H) ; distance inadaptée au descripteur ; H non vérifiée. Plus de points ne signifie pas de meilleurs matches.
**Réflexe final :** préparer > détecter > décrire > associer > vérifier > interpréter.

Synthèse des cours, TP et applications du workspace. Extraits courts ; paramètres d'exemple à adapter. Les axes 17-19 se suivent ; `a,b` sont deux images grises, `c` un contour ; MSE suppose une référence et un résultat de même taille.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
