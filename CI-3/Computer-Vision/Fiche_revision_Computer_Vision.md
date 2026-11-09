# Computer Vision — Cheatsheet

**Cours + Labs + TP · ENSAM Casablanca · Supports 2024/2025**

**Lecture :** mots-clés des supports, préférence aux termes anglais usuels ; explications courtes en français. **Convention :** `img` = BGR `uint8`, `gray` = grayscale, `h,w = img.shape[:2]`. Adapter les chemins et images aux exercices.

**Navigation :** [Basics](#1-image-basics) · [Color](#2-color-spaces--channels) · [I/O](#3-opencv--io) · [Drawing](#4-drawing--interaction) · [Transforms](#5-image-transformations) · [Features](#6-image-characterization) · [Filters](#7-filtering--noise) · [Edges](#8-edge-detection) · [Keypoints](#9-keypoints--descriptors) · [Matching](#10-feature-matching) · [Homography](#11-homography--ransac) · [Evaluation](#12-evaluation) · [Applications](#13-labs--applications) · [Pitfalls](#14-exam-checklist--pitfalls) · [Sources](#15-sources)

## Quick reference

| Besoin                 | Réflexe                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------- |
| Pixel / point / taille | `img[y,x]` / `(x,y)` / `shape=(H,W,C)` ; `resize(...,(W,H))`                            |
| Couleur                | OpenCV **BGR** ; Pillow, Matplotlib, `face_recognition` **RGB**                         |
| HSV standard 8 bits    | H **0–179** ; S,V **0–255**                                                             |
| Débruiter              | Sel-poivre → **median** ; gaussien → **Gaussian** ; préserver les bords → **bilateral** |
| Contours               | **Gaussian → Canny → findContours**                                                     |
| Coins / tracking       | **Harris** / **Shi-Tomasi — Good Features to Track**                                    |
| Descripteur / distance | **SIFT 128 floats → L2** ; **SURF 64 floats → L2** ; **ORB 32 bytes → Hamming**         |
| Matches fiables        | **Lowe ratio / crossCheck → RANSAC**                                                    |
| Homographie            | **3×3**, **8 DOF**, **≥4** correspondances non dégénérées                               |
| Visages                | **Detection → Encoding → Distance → Threshold → Identity / Unknown**                    |

## 1. Image basics

### Concepts

| Mot-clé                                     | Définition / distinction                                                 |
| ------------------------------------------- | ------------------------------------------------------------------------ |
| **Computer Vision / vision par ordinateur** | Extraire et interpréter l'information d'images/vidéos                    |
| **Image processing / traitement d'images**  | Transformer les pixels : améliorer, filtrer, préparer l'analyse          |
| **Acquisition**                             | Lumière → optique/filtres → capteur → signal électrique → numérisation   |
| **Image numérique**                         | Fonction `I(x,y)` échantillonnée et quantifiée ; tableau de pixels       |
| **Échantillonnage / sampling**              | Discrétiser les **positions** ; réduction → perte de détails spatiaux    |
| **Quantification**                          | Discrétiser les **intensités** ; réduction → paliers et perte de nuances |
| **Pixel — picture element**                 | Origine haut-gauche ; x → droite ; y → bas                               |
| **Définition**                              | Dimensions `W×H` ; nombre de pixels `N=W×H`                              |
| **Résolution**                              | Pixels/unité de longueur, ppp/ppi ; dpi = points d'impression            |
| **Bit depth / profondeur**                  | b bits/canal → `L=2^b` niveaux, de 0 à L−1                               |

**Formules :**

- Mémoire brute : `W×H×C×b/8` **octets**, hors compression/métadonnées.
- Taille imprimée : `largeur_pouces=W/ppi`.
- 8/12/14/16 bits → **256 / 4096 / 16384 / 65536** niveaux.
- RGB 8 bits/canal → **24 bits/pixel**, `2^24=16 777 216` triplets.
- Exemple 640×480 BGR : **307 200 pixels**, **921 600 octets = 900 Kio**.

| Image                           | Représentation                                                              | Formats                                                                          |
| ------------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| **Binary / binaire**            | 2 états ; logique 0/1, masque OpenCV souvent 0/255                          | Un tableau `uint8` binaire reste stocké sur 8 bits/élément                       |
| **Grayscale / niveaux de gris** | 1 canal ; 0 noir, 255 blanc en 8 bits                                       | BMP, PNG, JPEG, TIFF…                                                            |
| **Color / couleur**             | 3 canaux, alpha éventuel en supplément                                      | BGR/RGB ; BGRA/RGBA avec alpha                                                   |
| **Raster / matricielle**        | Grille de pixels ; agrandissement limité                                    | JPEG : pertes ; PNG : sans pertes + alpha ; TIFF : scans/imagerie ; BMP : bitmap |
| **Autres raster**               | Palette / données capteur / calques                                         | GIF : palette/animation ; RAW : acquisition ; PSD : calques                      |
| **Vectorielle**                 | Primitives mathématiques ; redimensionnement sans pixellisation intrinsèque | SVG, EPS, PS, FIG ; logos/dessins                                                |

**Attention :** un PDF peut combiner raster et vectoriel. Les TP traitent des images **matricielles**. Certains TP appellent « résolution » les dimensions ; C1 distingue **définition ≠ résolution**.

### Tasks & challenges

| Task                                         | Résultat                             |
| -------------------------------------------- | ------------------------------------ |
| **Classification / reconnaissance d'images** | Catégorie de l'image                 |
| **Object detection**                         | Objets + localisation/boîtes         |
| **Segmentation**                             | Classes/régions au niveau des pixels |
| **Tracking / suivi**                         | Évolution des objets entre frames    |

- **Applications :** OCR, plaques, véhicules autonomes, sport, reconnaissance faciale, pose, recherche/similitude d'images, génération, filtres, réalité augmentée, deepfakes.
- **Challenges :** capteur, bruit/flou, viewpoint, illumination, scale, déformations non rigides, occlusion, clutter/arrière-plan, variation intra-classe, illusions/ambiguïtés.
- **Disciplines liées :** IA, machine learning, deep learning, robotique, image processing, computer graphics, mathématiques/physique, sciences cognitives, électronique, réalité augmentée. **ML ⊃ deep learning** ; la vision utilise aussi des méthodes classiques.

## 2. Color spaces & channels

| Espace             | Composantes / valeurs                                               | À retenir                                                 |
| ------------------ | ------------------------------------------------------------------- | --------------------------------------------------------- |
| **BGR / RGB**      | Blue, Green, Red / Red, Green, Blue                                 | Mêmes composantes, ordre différent                        |
| **HSV / HSB**      | **Hue** = teinte ; **Saturation** = pureté ; **Value** = luminosité | Modèle cylindrique : angle H, rayon S, hauteur V          |
| **H théorique**    | 0≤H<360° ; rouge 0°, vert 120°, bleu 240°                           | OpenCV standard `uint8` : H≈angle/2 → 0–179               |
| **S,V théoriques** | 0–1 ou 0–100 %                                                      | OpenCV `uint8` : 0–255                                    |
| **S=0 / V=0**      | Achromatique / noir                                                 | H peu fiable si S faible ; rouge aux deux extrémités de H |

**BGR :** noir `(0,0,0)` ; blanc `(255,255,255)` ; rouge `(0,0,255)` ; vert `(0,255,0)` ; bleu `(255,0,0)`.

```python
import cv2
import numpy as np

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
b, g, r = cv2.split(img)
Hc, S, V = cv2.split(hsv)
blue = np.zeros_like(img)
blue[:, :, 0] = b
```

**Channel isolé :** carte scalaire → affichage en gris. **Contribution colorée :** garder ce canal dans une image à 3 canaux, autres canaux à zéro.

### RGB → HSV / grayscale

R,G,B normalisés dans [0,1] ; `M=max(R,G,B)`, `m=min(R,G,B)`, `Δ=M−m`.

| Valeur                 | Formule                                         |
| ---------------------- | ----------------------------------------------- |
| V                      | `V=M`                                           |
| S                      | `0` si M=0 ; sinon `Δ/M`                        |
| H, Δ=0                 | `0` par convention                              |
| H, M=R                 | `60×[((G−B)/Δ) mod 6]`                          |
| H, M=G                 | `60×[(B−R)/Δ+2]`                                |
| H, M=B                 | `60×[(R−G)/Δ+4]`                                |
| Encodage OpenCV 8 bits | `Hcv≈H/2`, `Scv≈255S`, `Vcv≈255V`               |
| Grayscale              | `Y≈0.299R+0.587G+0.114B` ; **≠ moyenne simple** |

## 3. OpenCV & I/O

**OpenCV** : bibliothèque de traitement d'images/vidéos et vision, notamment Python/C++/Java. **NumPy** : tableaux/calculs ; **Matplotlib** : graphiques ; **Pillow** : images/dessin RGB/RGBA.

```powershell
python -m pip install numpy matplotlib pillow opencv-python
python -c "import cv2; print(cv2.__version__)"
```

**Contrib :** distribution alternative dans le même environnement, éviter plusieurs distributions OpenCV concurrentes. **SURF :** contrib seul peut être insuffisant ; voir §9. **TP faciaux :** `face_recognition` + dlib.

### Image I/O

| API / attribut                                     | Usage                                                   |
| -------------------------------------------------- | ------------------------------------------------------- |
| `cv2.imread(path,1)` / `IMREAD_COLOR`              | BGR ; alpha ignoré                                      |
| `cv2.imread(path,0)` / `IMREAD_GRAYSCALE`          | 1 canal                                                 |
| `cv2.imread(path,-1)` / `IMREAD_UNCHANGED`         | Profondeur/canaux conservés, alpha éventuel             |
| `img.shape / dtype / size / nbytes`                | Dimensions / type / composantes / octets                |
| `img[y,x] / img[y,x,2]`                            | Pixel BGR / rouge                                       |
| `cv2.imwrite(path,img)`                            | Sauvegarde ; vérifier le booléen renvoyé                |
| `cv2.imshow(name,img)`                             | Affichage ; événements gérés par `waitKey`              |
| `cv2.waitKey(0)` / `waitKey(d)`                    | Attente d'une touche / délai d ms, dépendant du système |
| `cv2.waitKey(d) & 0xFF`                            | ESC=27 ; `ord('q')`, `ord('s')`                         |
| `destroyWindow(name)` / `destroyAllWindows()`      | Fermer une / toutes les fenêtres                        |
| `plt.imshow(rgb)` / `plt.imshow(gray,cmap='gray')` | RGB / grayscale avec Matplotlib                         |

```python
img = cv2.imread("image.jpg")
if img is None:
    raise FileNotFoundError("image.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
if not cv2.imwrite("gray.png", gray):
    raise OSError("Save failed")
cv2.imshow("Gray", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

### VideoCapture / webcam

```python
cap = cv2.VideoCapture(0)  # 0 = webcam ; sinon chemin video
try:
    if not cap.isOpened():
        raise RuntimeError("Capture unavailable")
    while True:
        ok, frame = cap.read()
        if not ok or frame is None:
            break
        cv2.imshow("Video", frame)
        if (cv2.waitKey(30) & 0xFF) in (27, ord('q')):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
```

- `cap.set(cv2.CAP_PROP_FRAME_WIDTH,640)` ; autres propriétés : `FRAME_HEIGHT`, `BRIGHTNESS`, `CONTRAST`, `SATURATION`, `HUE`. Support/plages selon caméra et pilote.
- Délai indicatif : `1000/FPS` ms ; **temps de traitement ajouté**, cadence non garantie.
- Actualiser **la même variable `ok`** à chaque lecture ; `False` → fin/échec.

**Autres capacités citées en C2 — panorama, pas TP détaillés :**

| Domaine                   | Keywords                                                                                            |
| ------------------------- | --------------------------------------------------------------------------------------------------- |
| Traitement / segmentation | Otsu, adaptive thresholding, connected components, GrabCut, morphologie, suppression d'arrière-plan |
| Géométrie                 | Hough, Delaunay, Voronoï, convex hull, ellipse fitting, reconstruction/triangulation 3D             |
| Détection / suivi         | Haar/Viola-Jones, boosted cascades, motion detection, Lucas–Kanade optical flow, MeanShift/CamShift |
| Lecture / effets / DNN    | OCR/text, QR/barcodes, YOLOv3/SSD, face swap, style transfer, colorisation, inpainting              |
| Machine learning          | k-means, AdaBoost/boosting, neural networks, SVM, estimateurs, decision trees, random forests       |

## 4. Drawing & interaction

### Drawing functions

```python
canvas = np.full((380,480,3), 235, np.uint8)
cv2.line(canvas, (20,20), (200,100), (0,255,0), 2, cv2.LINE_AA)
cv2.rectangle(canvas, (30,120), (180,220), (255,0,0), 2)
cv2.circle(canvas, (300,120), 40, (0,0,255), cv2.FILLED)
cv2.ellipse(canvas, (300,260), (70,30), 20, 0, 180, (0,255,255), 2)
pts = np.array([[20,300],[100,250],[180,330]], np.int32).reshape(-1,1,2)
cv2.polylines(canvas, [pts], True, (255,0,255), 2)
cv2.fillPoly(canvas, [pts], (255,0,255))
cv2.putText(canvas, "OpenCV", (20,365), cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0,0,0), 2, cv2.LINE_AA)
```

- Dessin **in-place** ; `.copy()` pour préserver l'original.
- `thickness>0` : contour ; `-1 / FILLED` : remplissage compatible ; **pas un `lineType`**.
- `LINE_4 / LINE_8` : connectivité ; `LINE_AA` : anticrénelage. `polylines` trace ; `fillPoly` remplit.
- `ellipse` : **demi-axes**, orientation, angles début/fin en degrés.
- `putText` : origine sur la baseline ; `fontScale` ≠ points typographiques ; caractères Hershey limités.
- Wrappers `dess_ligne`, `dess_text`… : paramètres par défaut réutilisables. Logo OpenCV : arcs/ellipses colorés + texte.

### Mouse callbacks & TrackBars

**Callback / fonction de rappel :** appelée sur événement ; passer la fonction **sans `()`**.

```python
def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print((x,y), img[y,x])

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", on_mouse)
cv2.createTrackbar("Threshold", "Image", 50, 255, lambda value: None)
threshold = cv2.getTrackbarPos("Threshold", "Image")
```

| Action                            | Événement / état                                                   |
| --------------------------------- | ------------------------------------------------------------------ |
| Appui / relâchement / double clic | `EVENT_LBUTTONDOWN / UP / DBLCLK` ; variantes `RBUTTON`, `MBUTTON` |
| Déplacement / molette             | `EVENT_MOUSEMOVE / MOUSEWHEEL / MOUSEHWHEEL`                       |
| Bouton maintenu                   | `flags & cv2.EVENT_FLAG_LBUTTON` ; variantes R/M                   |
| Modificateur                      | `EVENT_FLAG_CTRLKEY / SHIFTKEY / ALTKEY` dans `flags`              |

| Exercice       | Procédure                                                                                                                              |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Circle**     | DOWN → centre ; MOVE → `r=√((x−xc)²+(y−yc)²)` ; UP → valider                                                                           |
| **Polygon**    | Clic gauche → sommet ; MOVE → segment provisoire ; clic droit → fermer, valider, vider la liste                                        |
| **Crop / ROI** | Capturer 2 coins → trier x et y → borner → vérifier aire>0 → slicing                                                                   |
| **Preview**    | Repartir d'une copie du dessin validé à chaque MOVE : éviter les traces                                                                |
| **TrackBar**   | Créer fenêtre → `createTrackbar(name,window,initial,max,callback)` → callback `f(value)` ou `getTrackbarPos` → boucle `imshow/waitKey` |

## 5. Image transformations

### Resize / crop / affine / perspective

| Opération                    | Formule / propriété                                                              | API                                                              |
| ---------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **Resize**                   | `W'=int(Wp/100)`, `H'=int(Hp/100)` ; mêmes facteurs x/y → proportions conservées | `resize(img,(W',H'))`                                            |
| **Crop / ROI**               | `[y1:y2,x1:x2]` ; borne finale exclue ; vue mémoire sauf `.copy()`               | NumPy slicing                                                    |
| **Translation**              | `x'=x+tx`, `y'=y+ty`                                                             | `warpAffine`                                                     |
| **Affine**                   | `p'=Ap+t` ; matrice **2×3**, droites/parallélisme conservés                      | `getAffineTransform` : **3 paires non colinéaires**              |
| **Rotation**                 | Centre + angle + scale ; angle positif **antihoraire**, degrés                   | `getRotationMatrix2D` + `warpAffine`                             |
| **Perspective / Image Warp** | `s[x',y',1]ᵀ=H[x,y,1]ᵀ` ; **3×3**, parallélisme non garanti                      | `getPerspectiveTransform` : **4 paires**, puis `warpPerspective` |

```python
h, w = img.shape[:2]
small = cv2.resize(img, (w//2,h//2), interpolation=cv2.INTER_AREA)
x1, x2 = sorted((100,530))
y1, y2 = sorted((100,400))
roi = img[y1:y2, x1:x2].copy()
M = cv2.getRotationMatrix2D((w/2,h/2), 30, 1.0)
rot = cv2.warpAffine(img, M, (w,h))
T = np.float32([[1,0,60],[0,1,40]])
shifted = cv2.warpAffine(img, T, (w+60,h+40))
src = np.float32([[50,40],[300,60],[320,400],[30,380]])
dst = np.float32([[0,0],[319,0],[319,479],[0,479]])
H = cv2.getPerspectiveTransform(src,dst)
rectified = cv2.warpPerspective(img,H,(320,480))
```

- **Interpolation :** réduction → `INTER_AREA` ; courant → `INTER_LINEAR` ; agrandissement → `INTER_CUBIC` ; labels/masques → `INTER_NEAREST`.
- **Rotation sans couper :** `W'=ceil(abs(cosθ)W+abs(sinθ)H)`, `H'=ceil(abs(sinθ)W+abs(cosθ)H)` ; ajuster aussi la translation du centre.
- **Perspective :** même ordre des coins source/destination, p.ex. TL→TR→BR→BL ; points non dégénérés. Redressement d'un plan **≠ correction de distorsion optique**.
- Dimensions de sortie non nulles ; ROI bornée/non vide ; `(W,H)` dans les warps.

### Brightness / contrast / blending / masks

| Opération                 | Règle                                                                           |
| ------------------------- | ------------------------------------------------------------------------------- |
| **Brightness & contrast** | `g=clip(αf+β,0,255)` ; α contraste, β luminosité ; calcul float                 |
| **HSV adjustment**        | BGR→HSV → modifier H/S/V avec leurs bornes → HSV→BGR                            |
| **Blending / fusion**     | `g=αf1+(1−α)f2`, α∈[0,1] ; 0=f2, 1=f1, 0.5=moyenne                              |
| **Conditions de fusion**  | Même taille, canaux, type ; alignement géométrique si nécessaire                |
| **Mask**                  | Blanc/non nul : garder ; noir : rejeter                                         |
| **Bitwise**               | `bitwise_and / or / xor / not` : logique sur les bits ; ≠ blending arithmétique |

```python
adjusted = np.clip(img.astype(np.float32)*1.2+15,0,255).astype(np.uint8)
# img2 = seconde image BGR valide
img2 = cv2.resize(img2,(img.shape[1],img.shape[0]))
blend = cv2.addWeighted(img,0.7,img2,0.3,0)
hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv,np.array([35,50,50]),np.array([85,255,255]))
selected = cv2.bitwise_and(img,img,mask=mask)
inverse = cv2.bitwise_not(mask)
```

Plage HSV verte : **exemple à régler**, pas seuil universel.

**POO — TP-04 :** `__init__` initialise ; `self.image` stocke ; méthodes `affiche / redimention / crop / rotation / fusion` ; `if __name__ == '__main__':` = lancement direct. Les ajustements photométriques/masques complètent les opérations annoncées par le TP.

## 6. Image characterization

**Caractéristique / feature** = propriété mesurable. **Descripteur / signature** = vecteur représentant des caractéristiques pour comparer, reconnaître, suivre.

| Famille                      | Exemple / intérêt                                                | Limite                                                                |
| ---------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------- |
| **Spécifique au domaine**    | Visage, empreinte, propriété conceptuelle                        | Dépend de l'application                                               |
| **Générale**                 | Couleur, texture, forme                                          | Pas de sens sémantique garanti                                        |
| **Globale**                  | Image entière/zones régulières : histogrammes, Fourier, textures | Localisation fine perdue                                              |
| **Locale**                   | Arêtes, coins, points/régions d'intérêt                          | Dépend de la stabilité des primitives ; supporte certaines occlusions |
| **Bas niveau / low-level**   | Pixels, couleurs, gradients                                      | Localisable, peu sémantique                                           |
| **Haut niveau / high-level** | Objets/concepts construits sur le bas niveau                     | Interprétation plus abstraite                                         |

**Local features :** sélectionner moins de points → représentation compacte, calcul réduit, robustesse recherchée. **Plus de points ≠ meilleurs points.**

### Histogram

- `h(k)=nombre de pixels de niveau k` ; **bins** = classes ; 8 bits → 256 bins si 1 bin/niveau ; `Σh(k)=N`.
- Normalisation : `p(k)=h(k)/N`, `Σp(k)=1` ; moins de bins → moins de détails, signature compacte.
- **Marginal :** histogramme de chaque canal ; **joint :** combinaisons de couleurs ; **local :** ROI/masque.
- Histogrammes séparés → corrélations entre canaux perdues ; histogramme global → disposition spatiale perdue.
- Gauche = sombre ; droite = clair ; plage resserrée = faible dynamique. Images différentes → histogramme parfois identique.

```python
hist = cv2.calcHist([gray],[0],None,[256],[0,256]).ravel()
p = hist / gray.size
```

### Texture / regions / edges

- **Texture :** organisation/répétition spatiale des motifs ; granularité, uniformité, régularité ; fine/grossière, lisse, tachetée, granuleuse.
- **Statistique :** co-occurrences, longueurs de plages, voisinage, autocorrélation, Markov/autorégressif, morphologie ; espaces transformés : densité spectrale, Fourier, Karhunen–Loève, Walsh–Hadamard, Slant, filtres/extrema.
- **Structurelle :** primitives + règles de placement ; graphes/structures syntaxiques ; textures macroscopiques.
- **Approche région :** homogénéité ; **approche contour :** discontinuité.
- **Contour :** maximum local du gradient ou passage par zéro du Laplacien après traitement adapté.
- **Uniform region :** peu de variation ; **edge/arête :** ambiguïté tangentielle ; **corner/coin :** variation dans plusieurs directions.

## 7. Filtering & noise

### Convolution / kernel

`J(x,y)=ΣuΣv K(u,v)I(x−u,y−v)`.

- **Kernel / noyau :** poids du voisinage ; somme=1 → constante préservée ; somme=0 → réponse dérivative nulle sur une constante, hors bords.
- `filter2D` effectue une **corrélation** ; noyau symétrique centré → même résultat que convolution.
- Noyau plus grand → lissage/coût accrus, détails/localisation dégradés ; gestion des bords influence le résultat.
- **Median, bilateral : non linéaires**, pas une convolution à noyau fixe.

```text
Mean / moyenneur       Gaussian 3×3         Sharpen / accentuation
     1 1 1                  1 2 1                0 -1  0
1/9 [1 1 1]           1/16 [2 4 2]             [-1  5 -1]
     1 1 1                  1 2 1                0 -1  0
```

| Filtre                    | API                                | Usage / paramètres                                                               |
| ------------------------- | ---------------------------------- | -------------------------------------------------------------------------------- |
| **Mean / moyenneur**      | `cv2.blur(img,(5,5))`              | Poids égaux ; simple, bords floutés ; tailles paires possibles                   |
| **Custom kernel**         | `cv2.filter2D(img,-1,K)`           | `-1` : profondeur conservée ; `K=np.ones((3,3),np.float32)/9`                    |
| **Gaussian / gaussien**   | `cv2.GaussianBlur(img,(5,5),1.2)`  | Centre plus pondéré ; avant dérivées/Canny ; dimensions impaires dans ces appels |
| **Median / médian**       | `cv2.medianBlur(img,5)`            | Médiane ; sel-poivre ; k impair >1                                               |
| **Bilateral / bilatéral** | `cv2.bilateralFilter(img,9,75,75)` | Pondération spatiale + intensité ; préserve les bords ; plus coûteux             |

**Gaussian :** `Gσ(x,y)=exp(−(x²+y²)/(2σ²))/(2πσ²)` ; **σ = écart-type**, σ²=variance. σ↑ → poids étalés/lissage accru ; à fenêtre fixe, très grand σ → poids presque uniformes. `sigmaX=0` → estimation par OpenCV.

**Bilateral :** `d` = diamètre ; `sigmaColor`↑ → mélange de différences d'intensité plus grandes ; `sigmaSpace`↑ → portée spatiale accrue. Paramètres excessifs → détails perdus.

### Noise / bruit & MSE

| Bruit                            | Modèle                     | Premier essai                             |
| -------------------------------- | -------------------------- | ----------------------------------------- |
| **Gaussian noise**               | `J=I+n`, `n~N(μ,σ²)`       | Gaussian, comparer bilateral              |
| **Uniform noise**                | `n~U(a,b)` ajouté à I      | Mean / Gaussian                           |
| **Salt-and-pepper / sel-poivre** | Pixels remplacés par 0/255 | **Median** : résiste aux valeurs extrêmes |

```python
rng = np.random.default_rng(42)
noisy = np.clip(img.astype(np.float32)+rng.normal(0,25,img.shape),
                0,255).astype(np.uint8)
u = rng.random(img.shape[:2])
sp = img.copy()
sp[u < 0.025] = 0
sp[u >= 0.975] = 255  # 5 % attendu, partage sel/poivre

def mse(reference, result):
    return float(np.mean((reference.astype(np.float32)-
                          result.astype(np.float32))**2))
```

**MSE / EQM :** `(1/N)Σ(Iref−Itest)²`, N=composantes comparées ; 0=identique. **MSE↓ ≠ qualité visuelle/tâche garantie.**

**Comparaison correcte :** image propre conservée → même bruit, graine fixe → chaque filtre sur **la même entrée bruitée** → comparer à la **référence propre**, mêmes dimensions/couleurs → inspecter bords/détails/tâche. Contre le bruité : mesure du changement, **pas du débruitage**. Éviter JPEG intermédiaire.

## 8. Edge detection

### Sobel / gradient

`∇I=(Ix,Iy)` ; **magnitude** `G=√(Ix²+Iy²)` ; **orientation** `θ=atan2(Iy,Ix)`.

**Différences centrées du cours SIFT :** `Ix≈I(x+1,y)−I(x−1,y)`, `Iy≈I(x,y+1)−I(x,y−1)` ; norme/orientation calculées sur l'image lissée à l'échelle choisie.

```text
Sobel x                Sobel y, axe y vers le bas
-1  0  1               -1 -2 -1
-2  0  2                0  0  0
-1  0  1                1  2  1
```

```python
gx = cv2.Sobel(gray,cv2.CV_32F,1,0,ksize=3)
gy = cv2.Sobel(gray,cv2.CV_32F,0,1,ksize=3)
mag = cv2.magnitude(gx,gy)
theta = np.arctan2(gy,gx)
gx_view = cv2.convertScaleAbs(gx)
gy_view = cv2.convertScaleAbs(gy)
mag_view = cv2.convertScaleAbs(mag)
```

- `(dx,dy)` = **ordres de dérivation** : `(1,0)` / `(0,1)` ; pas tailles ni forces.
- **Sobel x → variations x → bords verticaux** ; **Sobel y → bords horizontaux**.
- Gradient : vers intensité croissante, normal au contour ; signe du masque inversé → signe changé, norme conservée.
- Calcul **signé/float** ; magnitude/orientation **avant** absolu. `convertScaleAbs` = absolu + échelle + saturation 8 bits, **pas normalisation automatique**.
- Sobel : dérivation + lissage transversal ; grand noyau → compromis bruit/coût/localisation.

### Laplacian / sharpening

`ΔI=Ixx+Iyy` : dérivée **seconde**, variations rapides, forte sensibilité au bruit.

```text
Laplacian              Identity − Laplacian
 0  1  0                0 -1  0
 1 -4  1               -1  5 -1
 0  1  0                0 -1  0
```

```python
smooth = cv2.GaussianBlur(gray,(5,5),0)
lap = cv2.Laplacian(smooth,cv2.CV_32F,ksize=1)
lap_view = cv2.convertScaleAbs(lap)
sharp = np.clip(gray.astype(np.float32)-lap,0,255).astype(np.uint8)
```

**Sharpening :** `I−λΔI`, λ>0 pour ce signe de noyau. Inverser le signe du noyau → adapter la formule. Conserver les signes pour **zero-crossings** ; absolu seulement pour visualiser.

### Canny — 5 steps

1. **Gaussian smoothing / lissage** → réduire le bruit.
2. **Gradient** → force + direction.
3. **Non-maximum suppression / suppression des non-maxima** → maxima dans la direction du gradient, traits fins.
4. **Double threshold** → fort ≥haut ; faible entre seuils ; rejet sous bas.
5. **Hysteresis / hystérésis** → garder les faibles reliés aux forts, y compris par une chaîne faible.

```python
blur = cv2.GaussianBlur(gray,(5,5),0)
edges = cv2.Canny(blur,50,150,L2gradient=True)
contours, hierarchy = cv2.findContours(
    edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
overlay = img.copy()
cv2.drawContours(overlay,contours,-1,(0,255,0),1)
```

| Réglage / API                | Effet                                                                       |
| ---------------------------- | --------------------------------------------------------------------------- |
| Seuils trop bas / trop hauts | Parasites / contours utiles perdus ; exemples TP : 50/150, 100/200, 150/250 |
| `L2gradient=True` / défaut   | `√(Gx²+Gy²)` / L1 `abs(Gx)+abs(Gy)`                                         |
| `findContours`               | Carte binaire → courbes ; **nombre de contours ≠ nombre d'objets**          |
| `RETR_EXTERNAL`              | Contours externes                                                           |
| `CHAIN_APPROX_SIMPLE`        | Compression des segments                                                    |

**Pipeline TP :** BGR→gray→filtre→Sobel **pour inspection**→Canny **sur le filtré**→contours. Canny recalcule le gradient ; ne pas remplacer son entrée par `mag_view`. Lissage préalable explicite.

## 9. Keypoints & descriptors

**Detection** = où ? **Description** = signature du voisinage. **Matching** = quelle correspondance ?

`cv2.KeyPoint` : `pt=(x,y)`, `size`, `angle`, `response`, `octave`. Orientation/échelle informatives selon détecteur ; FAST seul ne les garantit pas. `detectAndCompute(gray,None)` → `(keypoints,descriptors)` ; descripteurs parfois `None`.

### Detector comparison

| Méthode                                           | Principe                                     | Descripteur                        | Usage / distance                                            |
| ------------------------------------------------- | -------------------------------------------- | ---------------------------------- | ----------------------------------------------------------- |
| **Harris & Stephens**                             | Matrice des gradients ; `det(M)−k·trace(M)²` | Aucun imposé                       | Coins ; rotation, pas invariance d'échelle intrinsèque      |
| **Shi-Tomasi / Good Features to Track**           | `min(λ1,λ2)`                                 | Aucun imposé                       | Coins stables pour tracking                                 |
| **FAST — Features from Accelerated Segment Test** | Intensités sur un cercle                     | Aucun intrinsèque                  | Rapide, temps réel ; pas d'invariance d'échelle intrinsèque |
| **SIFT — Scale-Invariant Feature Transform**      | Extrema de DoG multi-échelles                | **128 floats** usuels              | Scale/rotation ; **L2** ; plus coûteux qu'ORB               |
| **SURF — Speeded-Up Robust Features**             | Hessienne approchée multi-échelles           | **64 floats**, 128 extended        | Scale/rotation selon mode ; **L2**                          |
| **ORB — Oriented FAST and Rotated BRIEF**         | FAST orienté + pyramide                      | **256 bits = 32 bytes** par défaut | Rapide ; rotation/échelles de pyramide ; **Hamming**        |

### Harris — equations & parameters

Fenêtre pondérée w, déplacement `(u,v)` :

`E(u,v)=Σw(x,y)[I(x+u,y+v)−I(x,y)]² ≈ [u v]M[u v]ᵀ`.

**Taylor, ordre 1 :** `I(x+u,y+v)≈I(x,y)+Ix·u+Iy·v` → forme quadratique ci-dessous.

```text
    [ Σw Ix²    Σw IxIy ]
M = [ Σw IxIy   Σw Iy²  ]
R = det(M) − k·trace(M)² = λ1λ2 − k(λ1+λ2)²
```

| Valeurs propres             | Région              | R typique                                   |
| --------------------------- | ------------------- | ------------------------------------------- |
| λ1,λ2 petites               | **Flat / uniforme** | Proche de 0                                 |
| Une grande, une petite      | **Edge / arête**    | Négatif ; ambiguïté tangentielle            |
| Deux grandes et comparables | **Corner / coin**   | Grand positif ; variation toutes directions |

```python
response = cv2.cornerHarris(np.float32(gray),blockSize=2,ksize=3,k=0.04)
marked = img.copy()
if response.max() > 0:
    marked[response > 0.01*response.max()] = (0,0,255)
```

- **Sortie :** carte de scores, pas coordonnées ; sélectionner réponse positive + seuil + maxima locaux.
- `blockSize` : voisinage d'intégration ; `ksize` : ouverture Sobel ; `k` : pénalité, typiquement **0.04–0.06**.
- Seuil↑ → sélection stricte ; lissage → moins de faux coins dus au bruit ; paramètres à expérimenter.
- `dilate(response,None)` agrandit les marques ; **dilatation seule ≠ NMS**.
- M fixé : `∂R/∂k=−trace(M)²` → k↑ diminue R ; à seuil absolu fixe, pas de nouveaux coins. Avec seuil relatif recalculé : effet global non universel.

**Extension couleur du cours :** `Mxx=Sσ(Rx²+Vx²+Bx²)`, `Myy=Sσ(Ry²+Vy²+By²)`, `Mxy=Sσ(RxRy+VxVy+BxBy)` ; Sσ = lissage gaussien, V=vert.

**Signature couleur proposée — 8 composantes :** `v=(R,||∇R||²,V,||∇V||²,B,||∇B||²,∇R×∇V,∇R×∇B)` selon la notation du support ; dérivées du 1er ordre, représentation compacte. **Pas** un descripteur fourni automatiquement par `cornerHarris`.

### Shi-Tomasi

```python
corners = cv2.goodFeaturesToTrack(gray,maxCorners=100,
                                qualityLevel=0.01,minDistance=10)
if corners is not None:
    for x,y in np.rint(corners.reshape(-1,2)).astype(int):
        cv2.circle(img,(int(x),int(y)),3,(0,0,255),-1)
```

- Score = **plus petite valeur propre** ; bien localisé dans plusieurs directions → tracking.
- Entrée : grayscale `uint8/float32` ; sortie : **(N,1,2) float32**, ou `None`.
- `maxCorners` : plafond, pas nombre garanti ; `qualityLevel` : fraction du meilleur score ; `minDistance` : espacement minimal.
- `qualityLevel↑ / minDistance↑` → généralement moins de points. Option `useHarrisDetector=True` → sélection fondée sur Harris.

### FAST

1. Centre p, intensité Ip ; cercle classique : **16 pixels, rayon 3**.
2. Coin si **n pixels consécutifs**, tous `>Ip+t` **ou** tous `<Ip−t` ; même côté du seuil.
3. Test rapide historique : positions **1,5,9,13** ; pour FAST-12, au moins 3 doivent satisfaire le côté clair/sombre.
4. Score de contraste, p.ex. somme des différences absolues sur l'arc, + **NMS** → éviter les points adjacents.

```python
fast = cv2.FastFeatureDetector_create(threshold=20,nonmaxSuppression=True)
keypoints = fast.detect(gray,None)
```

**t↓** → davantage de points/bruit ; **t↑** → moins de points, plus contrastés. FAST-12 : n=12 ; n dépend de la variante, ne pas figer « strictement plus de 3/4 ». Descripteur à ajouter pour matcher.

### SIFT

**Detection :**

1. Gaussian scale-space : `L(x,y,σ)=Gσ*I(x,y)` ; pyramide + octaves.
2. **DoG** : `D=L(x,y,kσ)−L(x,y,σ)` ; approximation économique du LoG normalisé en échelle.
3. Extrema parmi **26 voisins = 8 courants + 9 précédents + 9 suivants**.
4. Raffiner ; rejeter **low contrast** et réponses d'arête.
5. Assigner l'orientation dominante du gradient.

**Descriptor :** voisinage aligné scale/orientation → gradients pondérés gaussiens → **4×4 cellules × 8 directions = 128** → normalisation. Le dessin 2×2 du cours est simplifié. Robustesse scale/rotation, illumination et viewpoint **modérés**, pas toutes déformations.

```python
sift = cv2.SIFT_create()
kp, des = sift.detectAndCompute(gray,None)  # (N,128), float32 usuel
view = cv2.drawKeypoints(img,kp,None,
    flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
```

### SURF

- Hessienne : `[[Lxx,Lxy],[Lxy,Lyy]]` ; **dérivées secondes** approximées par box filters + images intégrales.
- Réponse : `det(Happrox)=DxxDyy−(0.9Dxy)²` ; maxima locaux **espace + échelle**.
- Descriptor : région orientée **20s×20s** ; réponses Haar dx,dy de taille **2s**, pondération gaussienne (σ≈3.3s dans le cours) ; **4×4** sous-régions × `(Σdx,Σdy,Σabs(dx),Σabs(dy))` = **64** ; extended=128.
- `hessianThreshold↑` → moins de points ; `upright=True` → pas d'orientation estimée, robustesse rotation réduite.

```python
# Requiert une compilation compatible, contrairement aux exemples SIFT/ORB
surf = cv2.xfeatures2d.SURF_create(hessianThreshold=400)
kp, des = surf.detectAndCompute(gray,None)
```

**TP-08 / environnement :** `opencv_contrib` + **`OPENCV_ENABLE_NONFREE=ON`** à la compilation si SURF désactivé ; toolchain indiquée : CMake + Visual Studio, installation dans l'environnement cible. **Module absent ≠ SURF présent mais désactivé** ; `pip install opencv-contrib-python` seul ne suffit pas toujours.

### ORB

**FAST + orientation + pyramide + Rotated BRIEF** : tests d'intensité → bits ; **32 octets, pas 32 bits/floats** par défaut.

```python
orb = cv2.ORB_create(nfeatures=500)
kp, des = orb.detectAndCompute(gray,None)  # (N,32), uint8 par defaut
```

## 10. Feature matching

**BFMatcher / Brute Force :** chaque descripteur source comparé aux cibles → plus proche(s). `DMatch` : **`queryIdx`=source**, **`trainIdx`=cible**, `distance`.

| Distance           | Définition                                | Choix               |
| ------------------ | ----------------------------------------- | ------------------- |
| **L2 / Euclidean** | `√Σ(ai−bi)²`                              | SIFT/SURF flottants |
| **Hamming**        | Nombre de bits différents = popcount(XOR) | ORB par défaut      |
| **Hamming2**       | Distance adaptée aux tests ORB WTA_K=3/4  | `NORM_HAMMING2`     |

**Distance↓ = similarité↑**, pas probabilité d'identité.

| Filtrage            | Critère                                   | Effet                                          |
| ------------------- | ----------------------------------------- | ---------------------------------------------- |
| **crossCheck**      | A choisit B **et** B choisit A            | Meilleurs voisins réciproques                  |
| **Lowe ratio test** | `d1 < r×d2` entre les 2 meilleurs voisins | Rejette les matches ambigus ; r↓ → plus strict |
| **RANSAC**          | Compatibilité avec une géométrie commune  | Rejette les outliers géométriques              |

```python
# des1,des2 = descripteurs SIFT valides
bf = cv2.BFMatcher(cv2.NORM_L2,crossCheck=True)
matches = sorted(bf.match(des1,des2),key=lambda m: m.distance)

# Alternative : ratio test, crossCheck=False
bf = cv2.BFMatcher(cv2.NORM_L2,crossCheck=False)
pairs = bf.knnMatch(des1,des2,k=2)
good = [p[0] for p in pairs if len(p)==2 and
        p[0].distance < 0.7*p[1].distance]
```

**Ne pas utiliser `crossCheck=True` avec `knnMatch(k=2)` directement.** Ratio dans les deux sens + réciprocité explicite possible. `drawMatches(...,matches[:50],...)` visualise, **ne valide pas** la géométrie. Vérifier `None`, types/normes et nombre de voisins.

## 11. Homography & RANSAC

### Model

`s[x',y',1]ᵀ=H[x,y,1]ᵀ`.

```text
    [ h11 h12 h13 ]
H = [ h21 h22 h23 ]
    [ h31 h32 h33 ]
x' = (h11*x+h12*y+h13)/(h31*x+h32*y+h33)
y' = (h21*x+h22*y+h23)/(h31*x+h32*y+h33)
```

- **8 DOF** : 9 coefficients − 1 facteur d'échelle ; **2 contraintes/paire → ≥4 paires**.
- Configuration minimale : points en position générale, pas 3 colinéaires ; davantage de matches en pratique.
- **Valide :** scène/objet **plan**, ou rotation de caméra autour du **centre optique**.
- **Limites :** translation en scène 3D → parallaxe ; objets mobiles, faible texture, motifs répétés, mauvais matches.
- `findHomography(src,dst,...)` : H **source→destination** ; `perspectiveTransform` : points ; `warpPerspective` : image.

### RANSAC — RANdom SAmple Consensus

**Échantillon minimal → modèle → erreurs de reprojection → inliers → répéter → meilleur consensus → réestimation.**

- **Inlier** : erreur sous le seuil ; **outlier** : incompatible avec le modèle.
- **Reprojection error** : distance en pixels entre observation et point projeté.
- Seuil↓ : plus strict, vrais matches parfois rejetés ; seuil↑ : davantage d'erreurs acceptées ; dépend de la résolution.
- Consensus fiable nécessaire ; RANSAC ne répare pas une collection de matches essentiellement faux.
- Valider **H non `None`**, inliers, proportion/répartition, erreur, forme projetée ; **4 inliers ≠ fiabilité garantie**.

### Object localization — procédure complète

```python
obj = cv2.imread("object.jpg",0)
scene = cv2.imread("scene.jpg",0)
if obj is None or scene is None:
    raise FileNotFoundError("Object / scene")
sift = cv2.SIFT_create()
kp1, d1 = sift.detectAndCompute(obj,None)
kp2, d2 = sift.detectAndCompute(scene,None)
if d1 is None or d2 is None or len(d2)<2:
    raise ValueError("Insufficient descriptors")
pairs = cv2.BFMatcher(cv2.NORM_L2).knnMatch(d1,d2,k=2)
good = [p[0] for p in pairs if len(p)==2 and
        p[0].distance < 0.7*p[1].distance]
if len(good)<4:
    raise ValueError("Insufficient matches")
src = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1,1,2)
dst = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1,1,2)
H, mask = cv2.findHomography(src,dst,cv2.RANSAC,5.0)
if H is None or mask is None or mask.sum()<4:
    raise ValueError("Invalid homography")
h, w = obj.shape
corners = np.float32([[0,0],[w-1,0],[w-1,h-1],[0,h-1]]).reshape(-1,1,2)
projected = cv2.perspectiveTransform(corners,H)
result = cv2.cvtColor(scene,cv2.COLOR_GRAY2BGR)
cv2.polylines(result,[np.int32(projected)],True,(0,255,0),3)
```

## 12. Evaluation

| Critère                          | Définition / interprétation                                                              |
| -------------------------------- | ---------------------------------------------------------------------------------------- |
| **Precision / précision**        | `TP/(TP+FP)` = corrects / matches réalisés                                               |
| **Recall / rappel**              | `TP/(TP+FN)` = corrects / correspondances attendues                                      |
| **Repeatability / répétabilité** | Mêmes structures redétectées après transformation ; zone commune + tolérance géométrique |
| **Information content**          | Diversité/discrimination ; entropie `−Σp log p` après partition                          |
| **Complémentarité**              | Caractéristiques différentes apportées par plusieurs détecteurs plutôt que redondantes   |
| **Coût / densité**               | Temps, stockage, nombre et répartition des points                                        |

**Exemple :** 80 matches réalisés, 60 corrects, 100 attendus → **precision=75 % ; recall=60 %**. Même nombre de keypoints avant/après rotation **≠ repeatability** ; vérifier leurs correspondances.

## 13. Labs & applications

### A. Interactive filtering

**BGR → gray → filtre → gradient affiché → Canny → contours superposés.**

- TrackBars : filtre, noyau impair, seuil bas/haut ; `low,high=sorted((low,high))`.
- Noyau via curseur : `k=max(3,value|1)` avec borne max ; contrainte choisie pour l'interface, pas tous les filtres.
- Comparer **Gaussian / Median / Bilateral + Canny**, mêmes données/conditions ; juger détails **et** détection.

### B. Coin detection / mesure de pièces

1. **Gray → Gaussian → Canny → morphological closing** : reconnecter de petites coupures.
2. **Contours** : aire A, périmètre P ; **circularity `4πA/P²`**, proche de 1 pour cercle idéal.
3. **fitEllipse** : ≥5 points ; rapport petit/grand axe + aire/rayon.
4. **HoughCircles** sur grayscale lissé ; vérifier présence de bords, rejeter doublons/candidats invalides.
5. **Calibration** : `s=diamètre_px/diamètre_mm` en px/mm ; rayon r → `diamètre_mm=2r/s`.
6. Diamètre le plus proche → classe ; somme en **centimes entiers**.

```python
circles = cv2.HoughCircles(blur,cv2.HOUGH_GRADIENT,
    dp=1,minDist=30,param1=120,param2=32,minRadius=15,maxRadius=150)
```

| Paramètre               | Signification                                           |
| ----------------------- | ------------------------------------------------------- |
| `dp`                    | Rapport résolution image/accumulateur                   |
| `minDist`               | Distance minimale entre centres                         |
| `param1`                | Seuil haut du Canny interne                             |
| `param2`                | Seuil de vote ; ↓ → davantage de candidats/faux cercles |
| `minRadius / maxRadius` | Bornes en pixels ; sortie parfois `None`                |

**Limites :** même plan/échelle de calibration ; reflets, perspective, occlusions, pièces collées ; diamètre proche ≠ identité certaine. Diamètres/valeurs du script = données d'exercice, pas catalogue à mémoriser.

**Morphology — blanc = foreground :**

| Opération                 | Ordre              | Effet                                              |
| ------------------------- | ------------------ | -------------------------------------------------- |
| **Erosion / érosion**     | Minimum local      | Rétrécit les régions blanches                      |
| **Dilation / dilatation** | Maximum local      | Agrandit les régions blanches                      |
| **Opening / ouverture**   | Erosion → dilation | Supprime de petites régions                        |
| **Closing / fermeture**   | Dilation → erosion | Comble trous/coupures ; peut fusionner des voisins |

### C. Image stitching / panorama

**Overlap → SIFT → matching filtré → RANSAC → homographies → canevas commun → warp → blending → crop.**

1. Comparer les paires ; **graphe de recouvrements connecté** ; vue intermédiaire possible.
2. Choisir une référence centrale ; composer **`H(i→ref)=H(parent→ref)·H(i→parent)`**.
3. Projeter les coins → limites ; translation vers coordonnées positives ; rejeter horizon projectif/géométrie dégénérée/canevas excessif.
4. Fusion : **`P(x)=Σwi(x)Ii(x)/Σwi(x)`** ; poids faibles aux bords ; prémultiplier couleur par poids avant projection.
5. Recadrer selon **couverture géométrique**, pas selon couleur : vrais pixels noirs valides.

**Projet fourni :** tri par empreinte du contenu + dédoublonnage + graine RANSAC fixe + ordre d'accumulation stable → invariance à l'ordre dans un même environnement ; tri **≠ ordre gauche-droite**. Liens privilégiés selon inliers ; comparaisons toutes paires → coût quadratique en vues.

**Paramètres du projet, pas minima théoriques :** SIFT 6000 features ; Lowe **0.75**, réciproque ; RANSAC **3 px** ; **≥12 inliers**, ratio **≥35 %** ; max côté **1400 px**. `--verify-order` vérifie l'égalité pixel par pixel après permutation. Sorties : panorama + rapport JSON.

**Limites :** scènes planes/rotation optique ; parallaxe, mouvement, exposition → doubles contours/raccords ; blending ne corrige pas la géométrie. Pas d'ajustement global, projection cylindrique ni fusion multibande dans ce projet.

### D. Face detection / recognition

**Detection = localiser** ; **recognition = identifier via galerie** ; **encoding = signature**. Une signature faciale de 128 valeurs **≠ SIFT 128**.

| Étape     | `face_recognition`                       | Sortie / règle                                       |
| --------- | ---------------------------------------- | ---------------------------------------------------- |
| Load      | `load_image_file(path)`                  | RGB                                                  |
| Detect    | `face_locations(rgb)`                    | `(top,right,bottom,left)`                            |
| Crop      | `rgb[top:bottom,left:right]`             | Lignes avant colonnes                                |
| Encode    | `face_encodings(rgb,boxes)`              | 128 composantes/visage                               |
| Compare   | `compare_faces(known,enc,tolerance=0.6)` | Booléens ; tolérance↓ → plus strict                  |
| Distance  | `face_distance(known,enc)`               | Euclidienne ; minimum = plus proche, pas pourcentage |
| Landmarks | `face_landmarks(rgb)`                    | Yeux, sourcils, nez, lèvres, menton                  |

**Procédure :** références valides → signatures + noms alignés → détecter/encoder l'inconnu → plus petite distance → seuil → nom ou **Unknown**. Vérifier les signatures avant `[0]`. Premier `True` dépend de l'ordre si plusieurs matches.

```python
import face_recognition
rgb = face_recognition.load_image_file("equipeMA.jpg")
boxes = face_recognition.face_locations(rgb)
encodings = face_recognition.face_encodings(rgb,boxes)
for top,right,bottom,left in boxes:
    crop = rgb[top:bottom,left:right]
    crop_bgr = cv2.cvtColor(crop,cv2.COLOR_RGB2BGR)
```

### E. Face landmarks / digital makeup

**RGB → landmarks → Pillow ImageDraw RGBA → polygones/lignes → save.**

```python
from PIL import Image, ImageDraw
pil = Image.fromarray(rgb)  # une seule fois, AVANT la boucle
paint = ImageDraw.Draw(pil,"RGBA")
for face in face_recognition.face_landmarks(rgb):
    paint.polygon(face['top_lip'],fill=(150,0,0,128))
    paint.polygon(face['bottom_lip'],fill=(150,0,0,128))
pil.save("makeup.png")
```

- `left_eyebrow / right_eyebrow` : sourcils ; `top_lip / bottom_lip` : lèvres ; `left_eye / right_eye` : yeux.
- `polygon` remplit ; `line` trace ; fermer le contour par `points+[points[0]]`.
- **RGBA :** alpha 0=transparent, 255=opaque ; fond opaque : `C=aCdessin+(1−a)Cfond`, `a=alpha/255`.
- Pillow : `(255,0,0)` = **rouge** ; conversion RGB→BGR avant affichage/sauvegarde OpenCV.
- Texte Pillow : `textbbox` → `(left,top,right,bottom)` ; largeur=right−left, hauteur=bottom−top.

### Run the labs

Depuis la racine du dépôt, environnement des labs :

```powershell
.\Labs\.venv\Scripts\python.exe Labs/Work/filtrage.py
.\Labs\.venv\Scripts\python.exe Labs/Work/coins.py
.\Labs\.venv\Scripts\python.exe Labs/Work/stitching.py
.\Labs\.venv\Scripts\python.exe Labs/TP-08/src/project/main.py --show --verify-order
```

`Work` : source image/caméra, chemins et réglages = constantes du script. Projet : `images...`, `-o`, `--max-size`, `--show`, `--verify-order` ; entrées par défaut : les deux vues de l'exercice 8. Import réutilisable : `stitch_images(images,max_size=1400)` → panorama/rapport ; `StitchingError` sur entrées incompatibles.

## 14. Exam checklist & pitfalls

### Règles transversales

- **Read → validate → process → display/save** : image/ROI non vide, shape/dtype/channels ; tester `None` pour corners/descriptors/circles/H.
- **`uint8` overflow** : NumPy peut boucler modulo 256 ; calcul en float → `clip(0,255)` → `uint8`. `cv2.add` sature.
- **Coordonnées :** point `(x,y)` ; tableau `[y,x]` ; taille `(W,H)` ; shape `(H,W,C)`.
- **Original ≠ calcul ≠ overlay** : copies explicites ; pas d'annotations dans la référence.
- **Paths :** éviter les chemins historiques du professeur ; `Path(__file__).resolve().parent` pour chemins relatifs au script.
- **Paramètres :** les justifier ; pas de seuil universel. Robustesse = correspondances valides, pas nombre de points ni aspect du dessin.
- **Vérification :** MSE contre image propre ; precision/recall distincts ; H et inliers contrôlés avant projection.

### Corrections à connaître dans les supports

| Piège du support / script                          | Correction                                                                |
| -------------------------------------------------- | ------------------------------------------------------------------------- |
| Sobel présenté comme moyenneur                     | **Dérivée directionnelle**, pas moyenne                                   |
| `Sobel(...,5,0,ksize=3)` / `(0,5)`                 | `(1,0)` / `(0,1)` pour ces gradients ; ordre 5 incompatible avec ce noyau |
| `sobel_y=convertScaleAbs(magnitude)`               | Convertir **gy**, conserver magnitude séparée                             |
| MSE entrée bruitée vs filtrée                      | Proximité du bruité, pas qualité de reconstruction                        |
| Sel-poivre `u<prob`, `u>=1−prob/2`                 | Environ **1.5×prob** au total ; utiliser prob/2 aux deux extrémités       |
| Tous les noyaux impairs                            | Contrainte propre aux filtres/appels ; mean accepte pair                  |
| Augmenter k donne toujours plus de Harris          | R diminue à M fixé ; seuil relatif peut modifier l'observation            |
| Minima et maxima Harris = coins                    | **Grands maxima positifs** ; dilatation seule ≠ NMS                       |
| σ nommé variance                                   | **σ écart-type**, σ² variance                                             |
| Hessienne = déterminant = Laplacien                | **Matrice / déterminant / trace**, objets différents                      |
| Exemple imprimé « homographie » limité au matching | Ajouter `findHomography` puis projection                                  |
| Projection hors du test `len(good)>=4`             | Arrêter si insuffisant ; vérifier H/masque                                |
| `face_encodings(...)[0]` direct                    | Vérifier qu'un visage valide existe                                       |
| RGB affiché comme BGR                              | `COLOR_RGB2BGR`                                                           |
| `tiroc.copy()`, méthodes/noms absents dans le warp | Copier `tiroc.image` ; API cohérente ; fenêtre créée ; exemple incomplet  |
| `imshow("titre",image)`                            | `imshow(titre,image)` pour utiliser la variable                           |
| Nouvelle image Pillow par visage                   | Image unique avant la boucle ; save après tous les visages                |

**À savoir refaire :** I/O grayscale · canvas/logo · mouse crop/circle/polygon · resize/rotation/warp/blending · comparer 4 filtres · Sobel signé/norme · 5 étapes Canny · valeurs propres Harris · SIFT/ORB + norme · Lowe/RANSAC/localisation · panorama · chaîne faciale.

## 15. Sources

**Couverture :** 3 cours **77 pages** + 6 énoncés **76 pages**, scripts Labs/TPs et applications Work ; ZIP = doublons des scripts. Aucun énoncé TP-05/TP-06 fourni. Sources de compilation OpenCV exclues du programme pédagogique.

| Support                                                                                                                                                                                                                                                                                                | Notions                                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------- |
| [C1 — Introduction à la vision par ordinateur](<D:/GitHub/Study/S9/Computer-Vision/Cours/Computer Vision- Chapitre 1- Introduction à la vision par ordinateur.pdf>)                                                                                                                                    | Basics, acquisition, tâches, difficultés                    |
| [C2 — Introduction à OpenCV](<D:/GitHub/Study/S9/Computer-Vision/Cours/Computer Vision- Chapitre 2- Introduction à OpenCV.pdf>)                                                                                                                                                                        | Outils, capacités, algorithmes cités                        |
| [Modèles de caractérisation des images](<D:/GitHub/Study/S9/Computer-Vision/Cours/Modéles de caractérisation des images.pdf>)                                                                                                                                                                          | Histogrammes, texture, Harris, FAST, SURF, SIFT, évaluation |
| [TP-01](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-01/TP 1.pdf>) · [TP-02](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-02/TP 2.pdf>)                                                                                                                                                                  | I/O, vidéo ; BGR/HSV, dessin                                |
| [TP-03](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-03/TP 3.pdf>) · [TP-04](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-04/TP 4.pdf>)                                                                                                                                                                  | Mouse/TrackBars ; POO, transformations/fusion               |
| [TP-07 — Filtres à convolution](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-07/TP 07 - Les Filtres à convolution.pdf>)                                                                                                                                                                                 | Noise, filtres, MSE, Sobel, Laplacien, Canny                |
| [TP-08 — Points d'intérêt](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-08/TP 8 Les points d'intêrets.pdf>)                                                                                                                                                                                             | Keypoints, descriptors, matching, homographie/RANSAC        |
| [filtrage.py](<D:/GitHub/Study/S9/Computer-Vision/Labs/Work/filtrage.py>) · [coins.py](<D:/GitHub/Study/S9/Computer-Vision/Labs/Work/coins.py>)                                                                                                                                                        | Interactive filtering ; détection/calibration               |
| [stitching.py](<D:/GitHub/Study/S9/Computer-Vision/Labs/Work/stitching.py>) · [projet panorama](<D:/GitHub/Study/S9/Computer-Vision/Labs/TP-08/src/project/main.py>)                                                                                                                                   | Panorama, invariance à l'ordre                              |
| [Face detection](<D:/GitHub/Study/S9/Computer-Vision/TPs/face_detection (1)/face_detection.py>) · [Face recognition](<D:/GitHub/Study/S9/Computer-Vision/TPs/face recognition equipeMA (2)/code_lab - 7.py>) · [Makeup](<D:/GitHub/Study/S9/Computer-Vision/TPs/code_lab_makup (1)/code_lab_makup.py>) | Détection, encoding, galerie, landmarks/Pillow              |

**Vérifications techniques de la fiche :** [OpenCV Harris](https://docs.opencv.org/4.x/dc/d0d/tutorial_py_features_harris.html), [OpenCV FAST](https://docs.opencv.org/4.x/df/d0c/tutorial_py_fast.html), [face_recognition API](https://face-recognition.readthedocs.io/en/latest/face_recognition.html), [Pillow ImageDraw](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html). Contrôles d'erreur, formules de mémoire et rappels photométriques/morphologiques complètent les procédures. Versions/statistiques des diapositives : historiques, pas faits actuels à mémoriser.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
