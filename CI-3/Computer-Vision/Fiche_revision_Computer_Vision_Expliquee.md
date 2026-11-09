# Computer Vision — Guide d'étude expliqué

**ENSAM Casablanca · Cours, TP et applications fournis · Version étendue de la fiche de révision**

- Ce guide explique les notions du programme pour une première étude autonome. Les explications sont en français, avec les termes anglais utilisés en cours et dans OpenCV.
- Il suppose seulement les bases de Python : variables, fonctions, boucles et listes. Les outils mathématiques sont introduits au moment où ils deviennent utiles.

- **Comment l'étudier :** lire dans l'ordre, refaire les petits exemples numériques, puis expliquer avec ses propres mots le rôle de chaque étape d'un algorithme.
- Les blocs de code courts illustrent une idée ; sauf indication contraire, ils supposent les imports et l'image chargée à l'axe 4. Les paramètres numériques sont des exemples à adapter.

- **Fil conducteur :** acquérir une image → comprendre ses pixels → la préparer → extraire des caractéristiques → comparer ou mesurer → interpréter le résultat.

| Bases                              | Analyse                                 | Comparaison et applications          |
| ---------------------------------- | --------------------------------------- | ------------------------------------ |
| [1. Vision](#axe-1)                | [6. Transformations](#axe-6)            | [11. SIFT, SURF, ORB](#axe-11)       |
| [2. Image numérique](#axe-2)       | [7. Caractérisation](#axe-7)            | [12. Matching](#axe-12)              |
| [3. Couleurs](#axe-3)              | [8. Bruit et filtres](#axe-8)           | [13. Homographie et RANSAC](#axe-13) |
| [4. OpenCV](#axe-4)                | [9. Gradients et contours](#axe-9)      | [14. Évaluation](#axe-14)            |
| [5. Dessin et interaction](#axe-5) | [10. Harris, Shi–Tomasi, FAST](#axe-10) | [15. Applications](#axe-15)          |

- Les [sources et pages utiles](#sources) figurent à la fin. Les notions supplémentaires nécessaires pour comprendre les TP sont intégrées ; les sujets seulement cités dans l'introduction sont résumés brièvement.

<a id="axe-1"></a>
## 1. Introduction à la vision par ordinateur

- Pour nous, une photographie montre immédiatement des personnes ou des objets. Pour un ordinateur, elle contient d'abord des nombres.
- La **vision par ordinateur** construit le lien entre ces nombres et une information : présence d'un visage, position d'une pièce, identité d'une personne.

- Le **traitement d'images** transforme l'image : réduire le bruit, modifier la luminosité, redimensionner. La vision utilise souvent ces transformations avant de prendre une décision.
- Par exemple, lisser la photographie d'une pièce prépare sa détection ; estimer son diamètre fournit une information sur l'objet.

| Tâche              | Exemple de sortie                                       |
| ------------------ | ------------------------------------------------------- |
| Classification     | « Cette image contient un chat. »                       |
| Détection d'objets | Une boîte autour de chaque chat.                        |
| Segmentation       | Les pixels appartenant à chaque chat ou à sa classe.    |
| Tracking / suivi   | La position du même chat au fil des images d'une vidéo. |

- La reconnaissance faciale, l'OCR (lecture du texte), les véhicules autonomes, la réalité augmentée et la recherche d'images sont des applications. La vision s'appuie sur les mathématiques, l'optique, l'électronique et l'informatique.
- Elle utilise aussi l'apprentissage automatique (**machine learning**), dont le **deep learning** est une famille, mais de nombreux algorithmes de ce cours fonctionnent sans entraîner de réseau neuronal.

**Pourquoi la vision est difficile :** un même objet ne produit pas toujours les mêmes pixels.

- **Éclairage :** change les intensités.
- **Distance :** change la taille apparente.
- **Perspective :** change la forme apparente.
- **Occlusion :** cache une partie de l'objet.
- **Déformation :** change sa géométrie.
- **Arrière-plan chargé :** introduit des motifs concurrents.
- **Variations dans une classe :** des objets d'une même classe peuvent être très différents.
- **Acquisition et perception :** bruit, flou et ambiguïtés visuelles ajoutent des difficultés.

- On recherche donc des caractéristiques **robustes** : elles restent suffisamment stables lorsque les conditions changent. Cette idée reviendra dans les filtres, les points d'intérêt et le matching.

<a id="axe-2"></a>
## 2. Comprendre une image numérique

### De la lumière aux pixels

- La lumière traverse l'optique, atteint un capteur, puis est transformée en signal électrique et numérisée. Deux opérations rendent l'image numérique :

- **Échantillonnage :** choisir un nombre fini de positions dans l'espace, comme une grille. Une grille trop grossière perd les petits détails.
- **Quantification :** remplacer les intensités mesurées par un nombre fini de valeurs. Trop peu de niveaux produit des paliers visibles dans les dégradés.

- Une image en niveaux de gris peut s'écrire `I(x,y)` : sa valeur donne l'intensité au point `(x,y)`. En mémoire, c'est une matrice, c'est-à-dire un tableau à deux dimensions.

```text
       x →
       0    1    2
y  0 [  0,   0, 255 ]
↓  1 [  0, 128, 255 ]
```

- En 8 bits, `0` représente le noir, `255` le blanc et `128` un gris intermédiaire. L'origine est en haut à gauche ; `x` augmente vers la droite et `y` vers le bas.
- Le pixel `(2,0)` vaut ici `255`. NumPy accède d'abord à la ligne : **`image[y,x]`**.

### Types, dimensions et mémoire

- **Image binaire :** deux états, souvent `0/255` pour les masques OpenCV.
- **Image grayscale :** un canal d'intensité.
- **Image couleur :** généralement trois canaux ; un quatrième canal **alpha** peut coder la transparence.

- Avec `b` bits par canal, on représente `2^b` niveaux : 8 bits donnent 256 niveaux, 12 bits 4096, 14 bits 16384 et 16 bits 65536.
- Trois canaux de 8 bits donnent 24 bits par pixel et `256³ = 16 777 216` triplets de couleur.

- La **définition** est la taille `W × H` en pixels. La **résolution** est une densité, par exemple 300 pixels par pouce (**ppi**, souvent appelée ppp).
- Une image de 1200 pixels de large imprimée à 300 ppi mesure `1200/300 = 4 pouces` de large. Modifier la densité d'impression seule n'ajoute pas de détails numériques.

- La mémoire brute vaut `W × H × C × b/8` octets, avec `C` canaux.
- Une image BGR 640 × 480 en 8 bits occupe `640 × 480 × 3 = 921 600 octets`, soit **900 Kio**. La taille d'un fichier compressé est différente.
- Un masque binaire stocké en `uint8` occupe toujours un octet par pixel, même s'il n'utilise que deux valeurs.

### Raster, vectoriel et formats

- Une image **matricielle / raster** est une grille de pixels : un fort agrandissement révèle ses limites. Une image **vectorielle** décrit des formes mathématiques ; elle peut être redimensionnée sans pixellisation intrinsèque.
- Les TP utilisent des images matricielles.

- **JPEG :** compression avec pertes.
- **PNG :** conservation sans pertes et transparence.
- **TIFF :** notamment utilisé pour l'imagerie et les scans ; **BMP :** format bitmap.
- **GIF :** palette et animation ; **RAW :** données de capture ; **PSD :** calques.
- **SVG, EPS, PS et FIG :** formats vectoriels.
- **PDF :** peut mélanger images raster et éléments vectoriels.

<a id="axe-3"></a>
## 3. Couleurs, canaux et masques

### RGB, BGR et niveaux de gris

- Une couleur RGB est un triplet rouge, vert, bleu. OpenCV utilise généralement **BGR** : les mêmes composantes dans l'ordre inverse. Ainsi, le rouge pur vaut `(255,0,0)` en RGB et `(0,0,255)` en BGR.
- Noir : `(0,0,0)` ; blanc : `(255,255,255)` dans les deux conventions.

- Un **canal** est un tableau de l'intensité d'une composante. Affiché seul, le canal rouge apparaît en gris : les pixels clairs indiquent beaucoup de rouge.
- Pour montrer sa contribution en rouge, on le replace dans une image couleur dont les deux autres canaux sont nuls.

- La conversion en gris utilise approximativement `Y = 0.299R + 0.587G + 0.114B`. Le vert contribue davantage car notre sensibilité visuelle varie avec la couleur.
- Une moyenne simple des trois composantes ne donne donc pas la conversion usuelle. Le gris simplifie les calculs de structure mais supprime les distinctions reposant uniquement sur la couleur.

### HSV : séparer teinte et luminosité

| Composante      | Sens                                    | Exemple                                  |
| --------------- | --------------------------------------- | ---------------------------------------- |
| Hue, H / teinte | Famille de couleur, angle sur un cercle | Rouge, vert, bleu                        |
| Saturation, S   | Éloignement d'un gris de même valeur    | Faible : grisâtre ; forte : couleur vive |
| Value, V        | Maximum des composantes RGB normalisées | Faible : sombre ; forte : valeur élevée  |

- En théorie, H parcourt 360°, S et V vont de 0 à 1. Dans le HSV standard OpenCV **8 bits**, H va de **0 à 179** et S,V de **0 à 255**.
- Le vert à 120° correspond donc environ à H=60. Si S=0, la couleur est achromatique et la teinte n'est pas significative ; si V=0, elle est noire.

- Pour comprendre la conversion, normaliser R,G,B entre 0 et 1, puis poser `M=max(R,G,B)`, `m=min(R,G,B)` et `Δ=M−m`. On obtient `V=M` et `S=Δ/M`, sauf si M=0 où S=0. Pour Δ≠0 :

| Canal maximal | Calcul de H en degrés       |
| ------------- | --------------------------- |
| R             | `60 × (((G−B)/Δ) modulo 6)` |
| G             | `60 × ((B−R)/Δ + 2)`        |
| B             | `60 × ((R−G)/Δ + 4)`        |

- Si Δ=0, H est fixé à 0 par convention. Pour un jaune RGB `(1,1,0)`, M=1, Δ=1 : H=60°, S=1, V=1, soit environ `(30,255,255)` en HSV OpenCV.

### Sélectionner une couleur

- Un **seuil** décide si une valeur respecte une condition. Un **masque** représente les pixels sélectionnés : blanc/non nul pour garder, noir pour rejeter.
- HSV facilite souvent une sélection par teinte, sans rendre le résultat indépendant de l'éclairage.

```python
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([35, 50, 50]), np.array([85, 255, 255]))
selected = cv2.bitwise_and(img, img, mask=mask)
```

- Cet exemple cherche une plage verte ; les bornes se règlent sur les images. Le rouge traverse les deux extrémités du cercle H : sa sélection demande souvent deux plages, réunies avec `bitwise_or`.
- `bitwise_not` inverse un masque ; AND, OR et XOR sont des opérations sur les bits, différentes d'un mélange arithmétique de couleurs.

<a id="axe-4"></a>
## 4. Lire, manipuler et afficher avec OpenCV

- **OpenCV** fournit les opérations de vision ; **NumPy** représente les tableaux et réalise les calculs ; **Matplotlib** affiche graphiques et images ; **Pillow** sert notamment au dessin et aux images RGB/RGBA.

Voici un premier programme complet, à exécuter avec une image accessible :

```python
import cv2
import numpy as np

img = cv2.imread("image.jpg")  # chemin relatif au dossier d'exécution
if img is None:
    raise FileNotFoundError("image.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
if not cv2.imwrite("gray.png", gray):
    raise OSError("Échec de sauvegarde")
```

- `imread` renvoie `None` si le chargement échoue. Son mode par défaut charge en BGR ; `IMREAD_GRAYSCALE` charge un canal ; `IMREAD_UNCHANGED` conserve notamment un éventuel alpha.
- `imshow` ouvre l'affichage, tandis que `waitKey` permet de gérer les événements : `0` attend une touche, une valeur positive demande une attente en millisecondes. `imwrite` signale la réussite par un booléen.

- Pour une image couleur, `img.shape = (H,W,C)` ; pour du gris, `(H,W)`. `dtype` décrit le type des valeurs, souvent `uint8` ; `size` compte les composantes et `nbytes` les octets.
- Dans un pixel BGR, `img[y,x,2]` est la composante rouge. Matplotlib et Pillow attendent du RGB : convertir avec `COLOR_BGR2RGB` avant cet affichage.

- **Attention au calcul en `uint8` :** ce type ne représente que 0…255. Certaines opérations NumPy peuvent déborder ; travailler en flottant puis borner avec `np.clip(...,0,255)` avant de revenir en `uint8`.
- `cv2.add` réalise une addition saturée. `other = img` partage le même tableau ; `other = img.copy()` crée une copie indépendante.

- Une vidéo est une suite d'images, les **frames**. `cv2.VideoCapture(0)` ouvre une caméra ; un chemin ouvre un fichier. La boucle lit `ok, frame = cap.read()`, traite la frame puis l'affiche.
- Elle s'arrête si `ok` est faux ou si l'utilisateur presse, par exemple, `q` avec `cv2.waitKey(30) & 0xFF == ord('q')`. Vérifier `cap.isOpened()` et terminer par `cap.release()` et la fermeture des fenêtres.
- À 25 images/s, une frame correspond à 40 ms, mais le traitement ajoute du temps : un délai d'affichage ne garantit pas la cadence.

<a id="axe-5"></a>
## 5. Dessin et interaction utilisateur

- Dessiner revient à modifier les pixels d'un tableau. On peut annoter une copie de l'image ou créer un canevas : `canvas = np.zeros((300,400,3), np.uint8)` produit un fond noir de 400 × 300.

| Fonction                     | Rôle et paramètres essentiels                          |
| ---------------------------- | ------------------------------------------------------ |
| `cv2.line`                   | Deux extrémités, couleur, épaisseur                    |
| `cv2.rectangle`              | Deux coins opposés                                     |
| `cv2.circle`                 | Centre et rayon                                        |
| `cv2.ellipse`                | Centre, demi-axes, orientation, angles de début et fin |
| `cv2.polylines` / `fillPoly` | Tracer / remplir un polygone                           |
| `cv2.putText`                | Texte, position de base, police, échelle               |

- Exemple : `cv2.circle(canvas,(100,80),30,(0,0,255),-1)` dessine un disque rouge. Les points sont `(x,y)`, la couleur est BGR et l'épaisseur `-1` demande un remplissage pour les formes compatibles.
- `LINE_AA` adoucit l'aspect des bords, tandis que `LINE_4` et `LINE_8` décrivent des tracés sur la grille. `fontScale` règle la taille du texte ; sa position se rapporte à la ligne de base.

- Une **callback** est une fonction appelée automatiquement quand un événement survient. `setMouseCallback` reçoit la fonction elle-même, sans `()`. Elle reçoit notamment le type d'événement et les coordonnées de la souris :

```python
def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print((x, y), img[y, x])

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", on_mouse)
# Afficher img dans cette fenêtre et gérer les événements avec waitKey.
```

- `LBUTTONDOWN`, `MOUSEMOVE` et `LBUTTONUP` indiquent appui, déplacement et relâchement ; `flags` permet de tester un bouton maintenu ou une touche modificatrice.
- Pour un cercle interactif : mémoriser le centre à l'appui, calculer `r = √((x−xc)²+(y−yc)²)` pendant le mouvement, valider au relâchement. Pour un polygone : ajouter un sommet par clic puis fermer le tracé.
- Pour un crop : mémoriser deux coins et les trier avant d'extraire la zone.

- Une prévisualisation doit repartir d'une copie du dessin déjà validé à chaque déplacement : sinon les anciens tracés s'accumulent. Une **trackbar** est un curseur entier : `createTrackbar` la crée et `getTrackbarPos` lit sa position.
- Elle sert à ajuster immédiatement un seuil, une taille de filtre ou une propriété de caméra. Un petit état mémorisé entre événements relie les actions de l'utilisateur.

<a id="axe-6"></a>
## 6. Transformer et combiner les images

### Géométrie : changer les positions

- Un **crop / ROI** extrait une région : `roi = img[y1:y2,x1:x2].copy()`. La borne finale est exclue : `[10:30]` sélectionne 20 positions.
- Trier les deux coins, les borner à l'image et vérifier que la région n'est pas vide. Un crop conserve les pixels ; un **resize** change leur nombre et doit estimer de nouvelles valeurs.

- L'**interpolation** estime ces valeurs à partir des pixels voisins. Le plus proche voisin (`INTER_NEAREST`) conserve les classes d'un masque.
- Le bilinéaire (`INTER_LINEAR`) mélange les voisins proches ; le bicubique (`INTER_CUBIC`) utilise un voisinage plus large. Pour réduire une photographie, `INTER_AREA` est souvent adapté. Agrandir ne recrée pas les détails absents.
- Garder le même facteur en largeur et hauteur évite de déformer les proportions.

- Une transformation géométrique associe un point source à un point destination. Une **matrice** range ses coefficients ; sa multiplication par un vecteur calcule les nouvelles coordonnées.

| Transformation | Ce qu'elle fait                                                                             | Représentation / OpenCV                                                                            |
| -------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Translation    | Déplace de `(tx,ty)` : `x′=x+tx`, `y′=y+ty`                                                 | Matrice 2×3 ; `warpAffine`                                                                         |
| Rotation       | Tourne autour d'un centre                                                                   | `getRotationMatrix2D` puis `warpAffine`                                                            |
| Affine         | Combine notamment rotation, échelle, cisaillement et translation ; conserve le parallélisme | Matrice 2×3 ; `getAffineTransform` avec 3 paires non colinéaires                                   |
| Perspective    | Modélise notamment la vue inclinée d'un plan ; des parallèles peuvent converger             | Matrice 3×3 ; `getPerspectiveTransform` avec 4 paires en position générale, puis `warpPerspective` |

- `np.float32([[1,0,40],[0,1,20]])` est une translation de 40 pixels à droite et 20 vers le bas. Dans `getRotationMatrix2D`, un angle positif tourne visuellement dans le sens antihoraire.
- Pour redresser un document, associer ses quatre coins aux quatre coins d'un rectangle, dans le même ordre. La rectification perspective ne corrige pas la distorsion optique d'un objectif.

- **Convention essentielle :** `shape` donne `(H,W,...)`, mais `resize` et les fonctions de warp reçoivent la taille de sortie **`(W,H)`**.
- Si le canevas reste trop petit, une rotation ou une translation coupe l'image ; il faut agrandir la sortie et ajuster son positionnement.

### Photométrie : changer les valeurs

- La formule `g = clip(αf + β, 0, 255)` ajuste les intensités : β décale la luminosité et α multiplie les écarts de valeurs, donc agit sur le contraste avant saturation.
- Effectuer ce calcul en flottant. Des réglages trop forts écrêtent les blancs/noirs et perdent de l'information.

- Le **blending** combine deux images : `g = αf1 + (1−α)f2`, avec α entre 0 et 1. À α=0.5, deux pixels de valeurs 100 et 200 donnent 150. `cv2.addWeighted(img,0.7,img2,0.3,0)` réalise un tel mélange.
- Les images doivent avoir des dimensions, canaux et types compatibles ; un mélange n'aligne pas des objets décalés.

- Le TP4 rassemble ces opérations dans une **classe** : `__init__` initialise l'objet, `self.image` conserve son image et les méthodes réalisent les traitements.
- `if __name__ == '__main__':` exécute la démonstration lors du lancement direct du fichier, sans la lancer lors d'un import.

<a id="axe-7"></a>
## 7. Caractériser une image

- Comparer directement tous les pixels est coûteux et très sensible aux décalages. Une **caractéristique / feature** est une propriété mesurable : couleur, texture, coin.
- Un **descripteur / signature** rassemble des mesures dans un vecteur, c'est-à-dire une suite de nombres que l'on peut comparer.

- Une caractérisation est **globale** si elle résume l'image entière, **locale** si elle décrit un voisinage ou une région.
- Un histogramme global est compact mais perd la localisation ; des caractéristiques locales permettent de retrouver une partie visible d'un objet partiellement caché.
- Les caractéristiques **générales** décrivent couleur, texture ou forme ; les caractéristiques **spécifiques** dépendent d'une application, comme les visages.
- Le **bas niveau** décrit des propriétés des pixels ; le **haut niveau** exprime des objets ou concepts. Ces distinctions sont des axes de classement différents, pas des catégories exclusives.

### Histogrammes

- Un histogramme compte les valeurs des pixels. Pour une image 8 bits, on peut utiliser 256 cases, les **bins**.
- `h(k)` compte les pixels de niveau k ; la somme vaut le nombre N de pixels. Avec `[0,0,128,255]`, les bins 0, 128 et 255 contiennent 2, 1 et 1.

- La normalisation `p(k)=h(k)/N` donne ici 0.5, 0.25 et 0.25 ; la somme vaut 1. Elle facilite la comparaison d'images de tailles différentes.
- Réduire le nombre de bins regroupe des niveaux proches : signature plus courte, moins précise.
- Un histogramme concentré à gauche indique surtout des pixels sombres ; à droite, des pixels clairs ; une plage étroite indique une faible dynamique.

```python
hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).ravel()
probabilities = hist / gray.size
```

- `[0,256]` couvre les niveaux 0 à 255. Un histogramme **marginal** décrit séparément chaque canal ; un histogramme **joint** compte les combinaisons de composantes ; un histogramme **local** se limite à une région.
- Les histogrammes séparés perdent les relations entre canaux. Tout histogramme global perd la disposition spatiale : mélanger les positions des pixels conserve leurs comptes, même si l'image devient méconnaissable.

### Texture et géométrie locale

- La **texture** décrit l'organisation spatiale des motifs : lisse, granuleuse, régulière, fine ou grossière. Deux surfaces peuvent avoir le même histogramme mais des textures différentes.
- L'approche **statistique** mesure les relations entre voisins (co-occurrences, longueurs de plages, autocorrélation, modèles de Markov). Les approches fréquentielles, comme Fourier, décrivent répétitions et orientations ; d'autres transformées citées sont Karhunen–Loève, Walsh–Hadamard et Slant.
- L'approche **structurelle** décrit des primitives et leur organisation, par exemple des briques répétées. Le cours présente ces familles sans développer tous leurs calculs.

- Une approche par **régions** cherche des ensembles homogènes ; une approche par **contours** cherche leurs discontinuités. Une zone uniforme varie peu, une arête varie surtout dans une direction et un coin dans plusieurs.
- Les points d'intérêt sélectionnent des structures distinctives pour réduire le calcul et améliorer la comparaison ; leur qualité compte davantage que leur nombre.

<a id="axe-8"></a>
## 8. Bruit, noyaux et filtrage

### Pourquoi filtrer ?

- Le **bruit** est une variation parasite des mesures. Le bruit gaussien ajoute des perturbations suivant une loi normale, caractérisée par une moyenne μ et un écart-type σ ; sa variance est σ².
- Le bruit uniforme ajoute des valeurs tirées dans un intervalle avec une densité constante. Le bruit **sel-poivre** remplace certains pixels par du blanc ou du noir.
- Un débruitage cherche à réduire ces perturbations tout en conservant les structures utiles.

### Comprendre une convolution

- Un **noyau / kernel** est une petite matrice de poids déplacée sur l'image. Pour chaque position, on multiplie les valeurs du voisinage par les poids correspondants, puis on additionne.
- Le résultat remplace le pixel de sortie.

```text
Voisinage                Noyau moyenneur
10  10  10               1  1  1
10  90  10        1/9 × [1  1  1]
10  10  10               1  1  1
```

- Le centre devient `(8×10+90)/9 ≈ 18.9` : une valeur isolée a moins d'influence. Mais si le 90 représentait un vrai petit détail, celui-ci serait aussi atténué.
- C'est le compromis **réduction du bruit / conservation des détails**.

- La convolution s'écrit `J(x,y)=ΣuΣv K(u,v)I(x−u,y−v)` ; Σ signifie « additionner sur toutes les positions du noyau ». Avec une corrélation, on utilise le voisinage sans retourner le noyau : `filter2D` calcule cette corrélation.
- Pour un noyau symétrique centré, les deux résultats coïncident. Une somme de poids égale à 1 préserve une région constante ; une somme nulle donne zéro sur cette région, ce qui convient aux dérivées.
- Aux bords, des voisins manquent : leur prolongement ou remplissage influence la sortie.

### Choisir le filtre

| Filtre    | Raisonnement                                                                                   | Appel indicatif                     |
| --------- | ---------------------------------------------------------------------------------------------- | ----------------------------------- |
| Moyenneur | Tous les voisins ont le même poids : simple, mais mélange aussi les deux côtés des bords.      | `cv2.blur(gray,(5,5))`              |
| Gaussien  | Les voisins proches du centre pèsent davantage : lissage progressif, utile avant les dérivées. | `cv2.GaussianBlur(gray,(5,5),1.2)`  |
| Médian    | Trie les valeurs et choisit celle du milieu : résiste aux valeurs extrêmes du sel-poivre.      | `cv2.medianBlur(gray,5)`            |
| Bilatéral | Mélange surtout les pixels proches en position **et** en intensité : préserve mieux les bords. | `cv2.bilateralFilter(gray,9,75,75)` |

- La médiane de `[10,10,10,10,255]` est 10, contre une moyenne de 59 : cela explique son intérêt contre les points blancs isolés.
- **Médian et bilatéral sont non linéaires** : ils ne se réduisent pas à une convolution avec des poids fixes.

- Le gaussien utilise des poids proportionnels à `exp(−(x²+y²)/(2σ²))`. Augmenter σ étale les poids et renforce généralement le lissage ; à fenêtre fixe et très grand σ, ils deviennent presque uniformes.
- Un plus grand noyau étend le voisinage et augmente le coût.
- Pour les appels présentés, les tailles du gaussien et du médian sont impaires ; ce n'est pas une règle universelle, le moyenneur accepte aussi des tailles paires.
- Dans le bilatéral, `sigmaColor` règle la tolérance aux différences d'intensité, `sigmaSpace` la portée spatiale et `d` le diamètre considéré.

### Comparer honnêtement

- Conserver une image propre, créer une entrée bruitée, appliquer chaque filtre à **cette même entrée**, puis comparer chaque sortie à l'image propre. La **MSE / EQM** est `moyenne((référence−résultat)²)`, calculée en flottant.
- Pour `[10,20]` et `[12,18]`, elle vaut `(4+4)/2=4`. Une valeur nulle indique une égalité exacte.

- Comparer la sortie au bruité mesure seulement le changement : ne rien faire donnerait zéro !
- Une faible MSE par rapport au propre est utile mais ne garantit pas la meilleure détection ni le meilleur aspect visuel. Inspecter aussi les bords et petits détails.
- Pour simuler 5 % de sel-poivre, sélectionner environ 2.5 % de pixels noirs et 2.5 % de blancs ; pour un bruit additif, convertir en flottant avant l'addition puis borner entre 0 et 255.

<a id="axe-9"></a>
## 9. Gradients, Laplacien et contours

### La dérivée mesure une variation

- Sur une ligne de pixels `[20,20,20,200,200]`, la grande variation se situe entre les deux régions. Une **dérivée** mesure ce changement ; une différence entre voisins en est une approximation numérique.
- En deux dimensions, `Ix` mesure les variations suivant x et `Iy` suivant y.

- Le **gradient** est le vecteur `∇I=(Ix,Iy)`. Sa magnitude `G=√(Ix²+Iy²)` mesure la force du changement et son orientation `θ=atan2(Iy,Ix)` sa direction. Avec Ix=3 et Iy=4, G=5.
- Il pointe vers les intensités croissantes et est normalement perpendiculaire au bord local. Une arête verticale change lorsqu'on se déplace horizontalement : **Sobel x révèle donc surtout les bords verticaux**.

Les noyaux de Sobel combinent une différence directionnelle avec un lissage transversal :

```text
Sobel x             Sobel y (y vers le bas)
-1  0  1            -1 -2 -1
-2  0  2             0  0  0
-1  0  1             1  2  1
```

```python
gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
magnitude = cv2.magnitude(gx, gy)
orientation = np.arctan2(gy, gx)
view = cv2.convertScaleAbs(magnitude)
```

- `(1,0)` et `(0,1)` sont les **ordres de dérivation**, pas les forces du filtre. Il faut conserver des valeurs signées : une transition claire→sombre a un signe opposé à sombre→claire.
- `convertScaleAbs` prend la valeur absolue, applique une échelle et convertit en 8 bits avec saturation ; c'est une vue d'affichage, pas une normalisation automatique. Calculer magnitude et orientation avant de perdre les signes.

### Laplacien et accentuation

- La dérivée seconde mesure comment la variation change. Le **Laplacien** est `ΔI=Ixx+Iyy`. Un noyau usuel a −4 au centre, +1 sur ses quatre voisins et 0 aux coins.
- Sur une zone constante, il donne zéro. Il est sensible aux détails rapides et au bruit : on lisse donc souvent avant de l'utiliser.

- Un bord peut correspondre à un maximum local du gradient ou à un **passage par zéro** du Laplacien après lissage adapté.
- Avec le signe de noyau précédent, `I−λΔI`, λ positif, accentue les variations : c'est le **sharpening**. Inverser le noyau oblige à adapter ce signe.
- La matrice hessienne (axe 11), son déterminant et le Laplacien sont trois objets différents.

### Canny : produire des bords fins et cohérents

1. **Lissage gaussien :** atténuer le bruit avant les dérivées.
2. **Gradient :** mesurer la force et la direction des variations.
3. **Non-maximum suppression, NMS :** ne conserver que les sommets de force dans la direction du gradient ; les bords s'affinent.
4. **Double seuil :** classer les réponses en fortes, faibles ou rejetées.
5. **Hystérésis :** conserver les faibles reliées à des fortes, éventuellement par une chaîne de réponses faibles. Un bord réel peut être peu contrasté sur une partie de son trajet.

- Des seuils trop bas conservent des parasites ; trop hauts, ils perdent des bords utiles. `L2gradient=True` utilise la norme euclidienne ; le défaut utilise `|Ix|+|Iy|`.

```python
smooth = cv2.GaussianBlur(gray, (5, 5), 1.2)
edges = cv2.Canny(smooth, 50, 150, L2gradient=True)
contours, hierarchy = cv2.findContours(
    edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
```

- Dans cette chaîne OpenCV, le flou est appliqué explicitement ; Canny recalcule le gradient sur l'image lissée. On ne lui donne pas la magnitude convertie pour affichage.
- **Canny produit une carte de pixels de bord ; `findContours` extrait des courbes d'une image binaire.** `RETR_EXTERNAL` conserve les contours externes et `CHAIN_APPROX_SIMPLE` compresse les segments.
- Un objet peut produire plusieurs courbes ou un contour incomplet : leur nombre n'est pas automatiquement le nombre d'objets.

<a id="axe-10"></a>
## 10. Détecter des points d'intérêt : Harris, Shi–Tomasi, FAST

### Pourquoi les coins sont utiles

- Imaginons une petite fenêtre déplacée sur l'image. Dans une zone uniforme, son contenu change peu dans toutes les directions : sa position est ambiguë.
- Sur un bord droit, un déplacement le long du bord change peu le contenu. Sur un coin, le contenu change dans toutes les directions : on peut mieux le localiser.
- Un **point d'intérêt** doit être distinctif et suffisamment stable pour être retrouvé.

### Harris : mesurer le changement dans chaque direction

- Pour un petit déplacement `(u,v)`, Harris calcule l'erreur `E(u,v)=Σw[I(x+u,y+v)−I(x,y)]²`. La fenêtre pondérée w privilégie certains voisins. Le carré évite l'annulation des différences positives et négatives.

- Pour un petit déplacement, l'approximation de Taylor donne `I(x+u,y+v)≈I(x,y)+Ix·u+Iy·v`. En remplaçant dans E, les termes se regroupent dans une matrice :

```text
M = [ Σw Ix²    Σw IxIy ]       E(u,v) ≈ [u v] M [u v]ᵀ
    [ Σw IxIy   Σw Iy²  ]
```

- Les diagonales résument les variations suivant x et y ; les termes croisés leur relation.
- Les **valeurs propres** λ1,λ2 décrivent ici les forces de changement dans les deux directions principales du voisinage, qui ne sont pas forcément les axes x,y.
- On n'a pas besoin de les calculer à la main pour comprendre leur rôle :

| Valeurs propres             | Interprétation                                    |
| --------------------------- | ------------------------------------------------- |
| Deux petites                | Fenêtre presque uniforme                          |
| Une grande, une petite      | Arête ; déplacement ambigu le long du bord        |
| Deux grandes et comparables | Coin ; changement fort dans toutes les directions |

- Harris résume cela par `R = det(M) − k·trace(M)² = λ1λ2 − k(λ1+λ2)²`. Pour une matrice `[[a,b],[b,c]]`, le déterminant est `ac−b²` et la trace `a+c`.
- Le produit favorise deux directions fortes ; la pénalité empêche une seule très grande valeur de suffire. Avec k=0.04 : `(λ1,λ2)=(100,1)` donne R≈−308, tandis que `(100,100)` donne R=8400.
- On sélectionne donc de **grandes réponses positives**, puis leurs maxima locaux.

- `cornerHarris` renvoie une carte de scores, pas une liste de points. `blockSize` règle le voisinage d'intégration, `ksize` le noyau Sobel et `k` la pénalité, souvent 0.04–0.06.
- À matrice M fixée, augmenter k diminue R ; un seuil relatif recalculé complique l'effet observé sur le nombre de points.
- Une simple dilatation agrandit les marques ; une NMS compare aux voisins pour sélectionner des maxima. Harris n'est pas intrinsèquement invariant à l'échelle.

- **Extension couleur du support :** sommer les contributions des canaux avant le score, par exemple `Mxx=Sσ(Rx²+Vx²+Bx²)` et `Mxy=Sσ(RxRy+VxVy+BxBy)`, avec Myy analogue. Ici V signifie **vert**, pas Value HSV ; Sσ est un lissage gaussien.
- Cela exploite les transitions colorées.

- Le descripteur proposé est `v=(R,||∇R||²,V,||∇V||²,B,||∇B||²,∇R×∇V,∇R×∇B)`. Il combine couleur, force des variations et relation entre directions. Dans cette notation 2D, le produit croisé se lit comme le scalaire `ax·by−ay·bx`.
- Ces huit composantes décrivent le voisinage ; elles ne sont pas calculées automatiquement par `cornerHarris`.

### Shi–Tomasi et FAST

- **Shi–Tomasi** utilise la même information locale mais choisit le score `min(λ1,λ2)` : il exige directement que même la direction la moins variable varie suffisamment. Ces coins sont adaptés au suivi.
- `goodFeaturesToTrack(gray,maxCorners=100,qualityLevel=0.01,minDistance=10)` limite le nombre, impose un score minimal relatif au meilleur et espace les points. Sa sortie a la forme `(N,1,2)`, ou vaut `None` si rien n'est trouvé.

- **FAST** évite cette analyse matricielle : il compare le centre p aux pixels d'un cercle de 16 positions, de rayon 3.
- Un coin satisfait une suite de n pixels consécutifs tous plus clairs que `Ip+t` ou tous plus sombres que `Ip−t`. FAST-12 utilise n=12 ; les variantes diffèrent.
- Le test rapide historique commence par quatre positions espacées (1,5,9,13). Un seuil t plus grand exige davantage de contraste ; la NMS réduit les points voisins redondants.
- FAST seul ne fournit ni descripteur ni invariance d'échelle : sa rapidité sert notamment de base à ORB.

<a id="axe-11"></a>
## 11. Échelle, orientation et descripteurs : SIFT, SURF, ORB

- Un coin observé de près occupe plus de pixels que le même coin vu de loin. Une fenêtre de taille fixe n'en décrit donc pas la même portion.
- L'**échelle** indique la taille du voisinage pertinent. Pour comparer malgré une rotation, on décrit aussi ce voisinage par rapport à une **orientation locale**, plutôt qu'aux seuls axes de l'image.

- **Détecter** choisit où observer ; **décrire** résume le voisinage ; **matcher** associe deux descriptions. Un `KeyPoint` contient notamment position `pt`, taille `size`, orientation `angle`, score `response` et niveau `octave`, selon la méthode.
- Ces informations ne constituent pas à elles seules le descripteur.

### SIFT : observer à plusieurs échelles

1. Construire `L(x,y,σ)=Gσ*I`, une collection d'images de plus en plus lissées. Des groupes de niveaux forment des **octaves** ; en passant à l'octave suivante, on sous-échantillonne l'image. Les petits détails disparaissent progressivement.
2. Soustraire deux niveaux voisins : **DoG**, `D=L(x,y,kσ)−L(x,y,σ)`, avec k>1. Ces différences révèlent des structures à une certaine taille et approchent un Laplacien de gaussienne normalisé en échelle.
3. Chercher les extrema dans l'espace **et** l'échelle : comparer à **26 voisins**, soit 8 dans le niveau courant, 9 au-dessus et 9 au-dessous.
4. Affiner la position et rejeter les candidats peu contrastés ou mal localisés sur des arêtes.
5. Attribuer une orientation dominante à partir des gradients locaux.

- Pour le descripteur, aligner le voisinage selon cette orientation et adapter sa taille à l'échelle. Le diviser en **4×4 cellules**, chacune contenant un histogramme de **8 orientations** de gradient : `4×4×8 = 128 composantes`.
- Les contributions sont pondérées et le vecteur normalisé, ce qui réduit la sensibilité à certaines variations d'éclairage. La figure 2×2 du support est une illustration simplifiée.

```python
sift = cv2.SIFT_create()
keypoints, descriptors = sift.detectAndCompute(gray, None)
# descriptors : une ligne de 128 nombres par point, ou None.
```

- SIFT est conçu pour les changements d'échelle et de rotation. Sa robustesse à l'éclairage et à la perspective reste limitée : aucune signature ne résiste à une disparition complète du motif.

### SURF : accélérer les mesures multi-échelles

- SURF détecte à partir de la **Hessienne**, matrice des dérivées secondes `[[Lxx,Lxy],[Lxy,Lyy]]`. Son déterminant favorise certaines structures variant dans plusieurs directions. Les dérivées sont approchées par des **box filters**, combinaisons de rectangles.
- Une **image intégrale** mémorise les sommes cumulées ; une somme rectangulaire s'obtient avec quatre accès, ce qui accélère ces filtres.

- La réponse approchée est `DxxDyy−(0.9Dxy)²` ; on cherche ses maxima en position et en échelle.
- La Hessienne est une matrice, son déterminant un scalaire ; le Laplacien correspond à la trace de la Hessienne, pas à son déterminant.

- SURF oriente une région de taille liée à l'échelle, puis la divise en 4×4 sous-régions. Chacune fournit `(Σdx,Σdy,Σ|dx|,Σ|dy|)` à partir de réponses Haar : **16×4 = 64 composantes**, ou 128 en mode étendu.
- Les sommes signées donnent une direction globale ; les valeurs absolues évitent que des variations opposées s'annulent. `hessianThreshold` plus élevé sélectionne moins de points ; `upright=True` désactive l'orientation.
- Le TP utilise une compilation compatible contrib/nonfree : l'installation contrib seule peut ne pas suffire.

### ORB et comparaison

- ORB combine **FAST**, une pyramide d'échelles, une orientation et **Rotated BRIEF**. BRIEF compare des paires d'intensités : chaque résultat donne un bit. Les paires sont orientées selon le point pour mieux supporter les rotations.
- Le descripteur par défaut a **256 bits = 32 octets**, et non 32 nombres flottants.

| Méthode | Descripteur usuel         | Distance | Choix pratique                                         |
| ------- | ------------------------- | -------- | ------------------------------------------------------ |
| SIFT    | 128 nombres flottants     | L2       | Description riche, calcul plus coûteux qu'ORB          |
| SURF    | 64 nombres flottants      | L2       | Approximations rapides, configuration spécifique du TP |
| ORB     | 32 octets, bits compactés | Hamming  | Rapidité et faible stockage ; compromis de robustesse  |

- Harris, Shi–Tomasi et FAST seuls sont des détecteurs ; ils demandent un descripteur supplémentaire pour cette forme de matching. La robustesse réelle dépend des images, des paramètres et de la transformation.

<a id="axe-12"></a>
## 12. Associer des caractéristiques : feature matching

- Deux points sont candidats à une correspondance lorsque leurs descripteurs se ressemblent. La distance **L2** est `√Σ(ai−bi)²` : entre `(1,2)` et `(4,6)`, elle vaut 5.
- La distance de **Hamming** compte les bits différents : entre `1011` et `1001`, elle vaut 1. Elle convient à ORB car un bit représente un test, pas une grandeur continue.
- ORB configuré avec `WTA_K=3/4` utilise `Hamming2` plutôt que Hamming ordinaire.

- **BFMatcher / brute force** compare chaque descripteur source aux candidats cibles. Un résultat `DMatch` contient `queryIdx` (indice source), `trainIdx` (indice cible) et `distance`.
- Une petite distance signifie une description proche, sans garantir le même point physique : fenêtres de bâtiment et autres motifs répétés créent des ambiguïtés.

Deux filtrages courants :

- **Cross-check :** A choisit B et B choisit A comme meilleur voisin. Cette réciprocité réduit certaines associations incohérentes.
- **Lowe ratio test :** garder le meilleur candidat seulement si `d1 < r×d2`, où d2 est la distance au deuxième meilleur.
- **Exemple avec r=0.7 :** les distances 20 et 50 passent ; 20 et 22 échouent.
- **Interprétation :** le second cas est ambigu malgré une bonne distance absolue.
- **Réglage :** diminuer r rend le test plus strict.

Pour des descripteurs SIFT `d1,d2` valides, avec au moins deux candidats cibles :

```python
matcher = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
pairs = matcher.knnMatch(d1, d2, k=2)
good = [p[0] for p in pairs
        if len(p) == 2 and p[0].distance < 0.7 * p[1].distance]
```

- L'alternative cross-check utilise `crossCheck=True` avec `match`, pas directement avec `knnMatch(k=2)`. Le filtrage par descripteurs précède la validation géométrique : tracer de belles lignes avec `drawMatches` ne prouve pas que les correspondances sont correctes.

<a id="axe-13"></a>
## 13. Homographie et RANSAC

### Une transformation commune aux correspondances

- Une **homographie** relie deux vues d'un plan, par exemple une affiche photographiée de face puis en biais. Elle s'écrit `s[x′,y′,1]ᵀ = H[x,y,1]ᵀ` avec H de taille 3×3.
- Le symbole ᵀ transforme une ligne en colonne ; la troisième coordonnée permet d'exprimer translations et perspective dans une seule multiplication.

```text
H = [ h11 h12 h13 ]    x′ = (h11 x + h12 y + h13)/(h31 x + h32 y + h33)
    [ h21 h22 h23 ]    y′ = (h21 x + h22 y + h23)/(h31 x + h32 y + h33)
    [ h31 h32 h33 ]
```

- Le facteur s disparaît lors de la division.
- Multiplier tous les coefficients de H par une même constante non nulle ne change donc pas les coordonnées finales : **9 coefficients mais 8 degrés de liberté**.
- Chaque paire de points fournit deux contraintes, ce qui exige au moins **4 paires en position générale** ; dans la configuration minimale, aucun triplet ne doit être colinéaire. En pratique, on en cherche davantage.

- Une seule homographie convient à une scène plane ou, idéalement, à une rotation de caméra autour de son centre optique.
- Si une caméra se translate devant des objets à des profondeurs différentes, ceux-ci se décalent différemment : c'est la **parallaxe**, qui limite ce modèle.

### RANSAC : estimer malgré les erreurs

- Une estimation utilisant toutes les mauvaises correspondances peut être déformée. **RANSAC**, Random Sample Consensus, cherche plutôt un modèle soutenu par un groupe cohérent :

1. Tirer un petit ensemble de correspondances, quatre pour une homographie.
2. Estimer H à partir de cet ensemble.
3. Projeter les autres points sources avec H et mesurer leur distance aux positions cibles observées : l'**erreur de reprojection**, en pixels.
4. Compter comme **inliers** les points sous un seuil ; les autres sont des **outliers** pour ce modèle.
5. Répéter et retenir un consensus favorable, puis réestimer avec les inliers.

- Le hasard sert à trouver un échantillon suffisamment propre. Un seuil trop petit rejette des mesures correctes mais imprécises ; trop grand, il accepte des erreurs.
- Un inlier est compatible avec le modèle, pas une preuve absolue de correspondance correcte.

- Dans OpenCV, `H, mask = cv2.findHomography(src,dst,cv2.RANSAC,3.0)` estime la transformation **source→destination**. `mask` signale les inliers ; `perspectiveTransform` projette des points et `warpPerspective` une image.
- Avant toute projection, vérifier le nombre de matches, H non `None`, les inliers et leur répartition.
- Quatre points regroupés dans un coin de l'objet ne donnent pas la même confiance que de nombreux points répartis sur toute sa surface.

- Pour localiser un objet : extraire SIFT dans l'objet et la scène → matcher → ratio test → construire les coordonnées avec `queryIdx/trainIdx` → RANSAC → projeter les quatre coins de l'image objet.
- Une mauvaise géométrie, des motifs répétés ou trop peu de matches fiables peuvent faire échouer la chaîne.

<a id="axe-14"></a>
## 14. Évaluer une méthode

- Une méthode doit être évaluée selon la tâche. **TP** désigne une correspondance correcte acceptée, **FP** une incorrecte acceptée et **FN** une vraie correspondance manquée.

| Mesure                | Calcul / signification                                                                                                      |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Précision             | `TP/(TP+FP)` : parmi les matches proposés, quelle part est correcte ?                                                       |
| Rappel / recall       | `TP/(TP+FN)` : parmi les vraies correspondances à trouver, quelle part a été retrouvée ?                                    |
| Répétabilité          | Retrouver les mêmes structures après transformation, dans la zone commune et avec une tolérance géométrique.                |
| Contenu d'information | Descripteurs suffisamment divers pour distinguer les points ; l'entropie `−Σp log(p)` mesure une diversité après partition. |
| Complémentarité       | Plusieurs détecteurs apportent des structures différentes et utiles plutôt que les mêmes points redondants.                 |
| Coût                  | Temps de calcul, mémoire, nombre et répartition des points.                                                                 |

- Exemple : 80 matches proposés, dont 60 corrects, pour 100 attendus. La précision vaut **60/80=75 %** ; le rappel **60/100=60 %**.
- Rejeter beaucoup de matches peut augmenter la précision mais perdre des vrais et diminuer le rappel. Il faut pouvoir établir quelles correspondances sont réellement correctes pour calculer ces taux.

- Détecter 100 points avant et après rotation ne prouve aucune répétabilité : il faut vérifier qu'ils correspondent aux mêmes structures.
- Comparer les méthodes sur les mêmes images, transformations et conditions ; observer aussi la géométrie finale et les limites. Un nombre de points élevé ne remplace pas une bonne localisation ni un descripteur distinctif.

<a id="axe-15"></a>
## 15. Comprendre les applications complètes

### Filtrage interactif

- La chaîne est **BGR → gris → filtre → gradient pour inspection → Canny → contours superposés**. Les curseurs modifient le filtre, son voisinage et les seuils.
- L'affichage du gradient aide à comprendre les changements ; Canny reçoit l'image filtrée.
- Pour comparer Gaussian, Median et Bilateral, conserver la même image et des conditions comparables, puis juger à la fois le bruit résiduel et les structures détectées.

### Pièces : détecter, mesurer, classer

- Après gris, lissage et Canny, une **fermeture morphologique** peut reconnecter de petites coupures. Sur un premier plan blanc et avec un élément structurant, l'**érosion** rétrécit les régions blanches, la **dilatation** les agrandit.
- L'**ouverture** (érosion puis dilatation) retire de petites régions ; la **fermeture** (dilatation puis érosion) comble de petits trous ou intervalles, avec un risque de fusionner des voisins.

- Le script vérifie les contours candidats : aire A, périmètre P et **circularité `4πA/P²`**, égale à 1 pour un cercle idéal continu.
- Une ellipse ajustée (`fitEllipse`, au moins cinq points) donne une autre vérification : ses axes doivent être proches. **HoughCircles** cherche aussi des cercles par un mécanisme de vote dans l'espace des paramètres centre/rayon.
- Sur le gris lissé, `param1` règle le seuil haut du Canny interne, `param2` le seuil de vote, `minDist` espace les centres, `dp` règle le rapport de résolution image/accumulateur et les bornes de rayon limitent la recherche.
- Réduire le seuil de vote augmente généralement les candidats et les faux positifs.

- Mesurer en pixels ne suffit pas pour connaître une dimension réelle. Avec une référence de 24 mm mesurant 120 pixels, l'échelle est `s=120/24=5 px/mm`.
- Une autre pièce de rayon 50 pixels a un diamètre de `2×50/5=20 mm`. On compare aux diamètres connus de l'exercice, puis additionne les valeurs en centimes entiers.
- Cette calibration suppose une échelle comparable, notamment le même plan de mesure ; perspective, reflets, pièces collées et diamètres voisins limitent la fiabilité.

### Panorama : placer plusieurs images dans un même repère

- La chaîne est **recouvrement → SIFT → matching filtré → RANSAC → homographies → canevas commun → projection → mélange → recadrage**.
- Les vues doivent être reliées par des recouvrements : une vue intermédiaire peut faire le lien entre deux autres.

- Une image de référence fixe le repère. Si A se projette dans B puis B dans la référence, `H(A→ref)=H(B→ref)·H(A→B)` : la matrice de droite agit d'abord.
- Projeter les coins de toutes les images donne les limites du canevas ; une translation rend les coordonnées positives.

- Dans les zones communes, le mélange pondéré `P(x)=Σwi(x)Ii(x)/Σwi(x)` donne moins de poids aux bords pour adoucir les raccords. Cela ne corrige pas un mauvais alignement.
- Le recadrage repose sur la couverture géométrique : un vrai pixel noir reste valide. Parallaxe, objets mobiles et expositions différentes peuvent créer des doubles contours ou raccords visibles.

- Le projet fourni stabilise l'ordre des images par leur contenu et fixe l'aléatoire de RANSAC pour vérifier une sortie identique après permutation, dans le même environnement.
- Cela organise le calcul ; ce tri ne représente pas l'ordre gauche-droite de la scène.

### Visages : localisation, identité, landmarks

- **Détecter** un visage localise sa boîte ; **reconnaître** compare une signature à une galerie. La bibliothèque `face_recognition` utilise du **RGB** et renvoie les boîtes `(top,right,bottom,left)` ; le crop correspondant est `rgb[top:bottom,left:right]`.

- Construire la galerie consiste à extraire les **encodings**, vecteurs de 128 composantes, et à conserver les noms associés.
- Pour chaque visage inconnu, calculer son encoding, mesurer les distances aux références, prendre le plus proche et appliquer un seuil : au-delà, attribuer **Unknown**.
- Il ne s'agit pas d'entraîner soi-même le modèle du TP, mais d'utiliser ses signatures. Un encoding facial de 128 valeurs n'a pas la même signification qu'un SIFT de 128 valeurs.

- `face_distance` fournit une distance euclidienne, pas un pourcentage de confiance. `compare_faces` compare à une tolérance (0.6 par défaut dans l'API utilisée par les supports) ; diminuer cette tolérance rend l'acceptation plus stricte.
- Une référence doit contenir un visage exploitable : vérifier la liste d'encodings avant `[0]`.
- Prendre le premier booléen vrai peut dépendre de l'ordre de la galerie ; le minimum des distances avec rejet explicite est plus clair.

- Les **landmarks** localisent yeux, sourcils, nez, lèvres et menton. Le maquillage dessine des polygones ou lignes sur ces coordonnées avec Pillow.
- En RGBA, l'alpha va de 0 (transparent) à 255 (opaque) ; pour un fond opaque, `C=a·Cdessin+(1−a)·Cfond`, avec `a=alpha/255`.
- Créer l'image Pillow une seule fois, dessiner tous les visages puis sauvegarder ; sinon les dessins précédents peuvent être perdus. Convertir RGB→BGR pour un affichage OpenCV.

### Les autres capacités citées dans C2

- Ces sujets servent de panorama ; les supports fournis ne développent pas tous leurs algorithmes. Voici leur rôle pour pouvoir les situer :

| Famille            | Sens des termes cités                                                                                                                                                                                                                                                                                                                       |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Segmentation       | Otsu choisit un seuil global à partir de l'histogramme ; le seuillage adaptatif varie localement ; les composantes connexes regroupent les pixels adjacents ; GrabCut sépare premier plan et fond avec une initialisation.                                                                                                                  |
| Détection et suivi | Une cascade Haar/Viola–Jones rejette progressivement les régions peu susceptibles de contenir un visage. Le flux optique estime le déplacement apparent des pixels ; Lucas–Kanade l'estime localement. MeanShift/CamShift suivent une distribution, souvent de couleur ; CamShift adapte aussi la fenêtre.                                  |
| Géométrie          | Hough recherche des formes par vote ; une enveloppe convexe entoure un ensemble de points ; Delaunay relie des points en triangles, Voronoï partitionne l'espace selon le point le plus proche ; la triangulation 3D estime la profondeur à partir de plusieurs vues.                                                                       |
| Apprentissage      | K-means regroupe des observations ; SVM sépare des classes avec une marge ; les arbres posent une suite de décisions, les forêts en combinent plusieurs ; boosting/AdaBoost combine des modèles faibles ; les réseaux neuronaux apprennent des représentations. Un estimateur statistique évalue une quantité inconnue à partir de données. |
| Lecture et effets  | OCR lit le texte ; QR/codes-barres décodent des symboles ; YOLO/SSD détectent des objets avec des réseaux ; inpainting reconstruit une zone manquante ; colorisation, transfert de style et échange de visages modifient l'apparence.                                                                                                       |

<a id="verification"></a>
## Avant de passer au QCM

Tu dois pouvoir justifier ces choix sans réciter uniquement leurs noms :

- **Médian contre sel-poivre :** les valeurs extrêmes ne déplacent pas autant la valeur centrale triée.
- **Lissage avant dérivation :** les différences amplifient aussi les fluctuations du bruit.
- **Coin plutôt que bord pour le suivi :** sa position est déterminable dans plusieurs directions.
- **Échelle et orientation dans SIFT :** décrire un voisinage comparable malgré distance et rotation.
- **Ratio puis RANSAC :** réduire d'abord l'ambiguïté des descriptions, puis vérifier une géométrie commune.
- **Calibration avant mesure en millimètres :** une longueur en pixels dépend des conditions de prise de vue.
- **Seuil avant attribution d'une identité :** la référence la plus proche peut encore être une mauvaise correspondance.

- Dans le code, vérifier chargements, régions non vides, types et canaux ; tester les sorties potentiellement `None` ; conserver une image de calcul séparée de l'image annotée.
- Les erreurs de certains exemples des supports sont corrigées ici : Sobel est une dérivée, σ est un écart-type, Harris sélectionne de forts maxima positifs, et l'estimation/projection d'une homographie exige de vrais contrôles.
- Les seuils d'exemple ne sont jamais des garanties universelles.

<a id="sources"></a>
## Sources et correspondance avec le programme

- Les pages sont comptées depuis le début du PDF, pas selon sa pagination imprimée. Les références permettent d'approfondir ; la lecture des notions développées ci-dessus ne dépend pas de leur ouverture.
- Aucun énoncé TP5/TP6 n'est fourni. Les fichiers de compilation d'OpenCV ne font pas partie du contenu pédagogique.

| Support                                                                                                                                               | Parties utiles                                                                                                                                                                    | Axes       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| [C1 — Introduction à la vision](</D:/GitHub/Study/S9/Computer-Vision/Cours/Computer Vision- Chapitre 1- Introduction à la vision par ordinateur.pdf>) | pp. 3–6 : vision ; 7–22 : images ; 23–32 : applications ; 33–41 : difficultés                                                                                                     | 1–3        |
| [C2 — Introduction à OpenCV](</D:/GitHub/Study/S9/Computer-Vision/Cours/Computer Vision- Chapitre 2- Introduction à OpenCV.pdf>)                      | pp. 3–5 : outils ; 6–11 : capacités et panorama                                                                                                                                   | 1, 4, 15   |
| [Modèles de caractérisation](</D:/GitHub/Study/S9/Computer-Vision/Cours/Modéles de caractérisation des images.pdf>)                                   | §§1.1–1.2, pp. 2–7 : caractéristiques ; §1.3.1, pp. 7–12 : Harris ; §1.3.2, pp. 13–14 : FAST ; §1.3.3, pp. 14–16 : SURF ; §1.3.4, pp. 16–19 : SIFT ; §1.4, pp. 19–20 : évaluation | 7–14       |
| [TP1](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-01/TP 1.pdf>)                                                                                      | pp. 2–6 : installation, images, gris, vidéo et webcam                                                                                                                             | 3–4        |
| [TP2](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-02/TP 2.pdf>)                                                                                      | §1, pp. 2–8 : pixels, BGR et HSV ; §2, pp. 8–10 : dessin                                                                                                                          | 2–3, 5     |
| [TP3](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-03/TP 3.pdf>)                                                                                      | §§1–4, pp. 2–7 : souris ; §5, pp. 7–8 : trackbars                                                                                                                                 | 5          |
| [TP4](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-04/TP 4.pdf>)                                                                                      | §1, pp. 3–6 : classe et transformations ; §2, pp. 6–8 : fusion ; §3, pp. 8–9 : warp                                                                                               | 6, 13      |
| [TP7 — Filtres](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-07/TP 07 - Les Filtres à convolution.pdf>)                                               | §§1–4, pp. 2–11 : filtres/bruit ; §§5–7, pp. 12–18 : dérivées/Canny ; §8, pp. 18–19 : mini-projet                                                                                 | 8–9, 14–15 |
| [TP8 — Points d'intérêt](</D:/GitHub/Study/S9/Computer-Vision/Labs/TP-08/TP 8 Les points d'intêrets.pdf>)                                             | §§1–4, pp. 2–11 : coins ; §§5–7, pp. 11–17 : SIFT/ORB/SURF ; §8, pp. 17–19 : matching ; §9, pp. 20–24 : homographie/RANSAC                                                        | 7, 10–14   |

**Applications de l'axe 15 :**

- **Filtrage interactif :** [filtrage.py](/D:/GitHub/Study/S9/Computer-Vision/Labs/Work/filtrage.py).
- **Pièces :** [coins.py](/D:/GitHub/Study/S9/Computer-Vision/Labs/Work/coins.py).
- **Panorama :** [stitching.py](/D:/GitHub/Study/S9/Computer-Vision/Labs/Work/stitching.py) et [projet panorama](/D:/GitHub/Study/S9/Computer-Vision/Labs/TP-08/src/project/main.py).
- **Visages :** [détection](</D:/GitHub/Study/S9/Computer-Vision/TPs/face_detection (1)/face_detection.py>) et [reconnaissance](</D:/GitHub/Study/S9/Computer-Vision/TPs/face recognition equipeMA (2)/code_lab - 7.py>).
- **Landmarks et dessin :** [maquillage](</D:/GitHub/Study/S9/Computer-Vision/TPs/code_lab_makup (1)/code_lab_makup.py>).

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
