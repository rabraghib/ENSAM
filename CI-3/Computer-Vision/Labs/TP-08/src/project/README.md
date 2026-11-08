# Mini-projet TP-08 : image stitching invariant a l'ordre

Assembler deux images ou plus avec OpenCV, SIFT, RANSAC et fusion progressive
des zones de recouvrement. Les images peuvent etre donnees dans n'importe quel
ordre : le meme contenu produit exactement les memes pixels dans un meme
environnement OpenCV, meme si les fichiers sont renommes. Les doublons exacts
sont ignores.

## Lancement

Depuis la racine du depot, utiliser l'environnement des labs :

```powershell
.\Labs\.venv\Scripts\python.exe Labs/TP-08/src/project/main.py --show --verify-order
```

Sans argument, le programme assemble `img1.jpeg` et `img2.jpeg` de l'exercice 8.
`img3.jpeg`, un gros plan de l'ecran, n'a pas assez de correspondances fiables
avec ces deux vues et n'est donc pas dans l'exemple par defaut.

Avec vos propres images, dans un ordre quelconque :

```powershell
.\Labs\.venv\Scripts\python.exe Labs/TP-08/src/project/main.py droite.jpg gauche.jpg centre.jpg -o panorama.png --show --verify-order
```

Les chemins d'entree explicites sont relatifs au dossier courant. La sortie
par defaut est `output/panorama.png` dans ce projet. Un rapport
`panorama.png.json` contient les identifiants des images, leurs dimensions,
le nombre de points SIFT, les correspondances acceptees et la reference choisie.
L'indice d'une image dans le rapport est celui de la liste canonique `images`.
`--verify-order` recalcule le panorama en ordre inverse et melange, puis exige
une egalite pixel par pixel avant d'enregistrer le resultat.

`--max-size 1400` limite le plus grand cote de chaque image avant la detection
et l'assemblage. Augmenter cette valeur pour plus de details, au prix du temps
de calcul et de la memoire. La sortie peut depasser cette taille apres projection.
`--show` ouvre une fenetre ; appuyer sur une touche pour la fermer. Sans cette
option, le programme enregistre les fichiers sans ouvrir de fenetre.

Dependances : NumPy et OpenCV avec `cv2.SIFT_create`. SIFT est utilise ici,
sans necessiter SURF ni une compilation nonfree. L'environnement des labs
dispose deja des dependances. Dans un nouvel environnement uniquement :

```powershell
python -m pip install -r Labs/TP-08/src/project/requirements.txt
```

## Comment l'ordre devient invariant

1. Calculer une empreinte SHA-256 de la forme et des pixels BGR de chaque image,
   supprimer les doublons et trier selon cette empreinte. Ce tri stabilise les
   calculs ; il ne represente pas l'ordre spatial gauche-droite.
2. Detecter SIFT et comparer **toutes les paires**, avec un test de Lowe a 0.75
   dans les deux sens et des correspondances reciproques.
3. Estimer les homographies par RANSAC avec une graine fixe et un seuil de
   reprojection de 3 pixels a la resolution de travail. Conserver au moins
   12 inliers et une proportion d'inliers d'au moins 35 %.
4. Construire le graphe des recouvrements. Choisir une image centrale selon
   les distances dans le graphe, puis privilegier les liens avec le plus
   d'inliers pour composer les transformations vers cette reference.
   Deux images peuvent ainsi etre reliees par une vue intermediaire.
5. Projeter toutes les vues sur un canevas commun et additionner leurs couleurs
   avec des poids qui diminuent vers les bords. L'accumulation suit toujours
   le meme ordre canonique.
6. Rogner la bordure vide selon les masques geometriques. Les vrais pixels noirs
   de la scene restent valides ; des coins noirs peuvent subsister dans le
   rectangle englobant le panorama.

L'API reutilisable est `stitch_images(images, max_size=1400)` dans `main.py`.
Elle prend une liste de tableaux BGR `uint8` et retourne `(panorama, rapport)`.
Elle leve `StitchingError` pour des entrees invalides ou incompatibles.

## Verification

```powershell
.\Labs\.venv\Scripts\python.exe -m unittest discover -s Labs/TP-08/src/project -p "test_*.py" -v
```

Les tests verifient les six permutations de trois vues en chaine, l'alignement
avec une scene connue, les pixels noirs, les doublons, les images deconnectees,
les limites du canevas, l'horizon projectif, la lecture/ecriture complete par
la ligne de commande et les deux photos de l'exercice 8 dans les deux ordres.

## Conditions et limites

Les vues doivent former un graphe de recouvrement connecte et contenir assez
de texture commune. Le modele d'homographie convient aux scenes planes ou aux
prises de vue par rotation autour du centre optique. Les deplacements de la
camera, les objets proches et les objets mobiles peuvent creer des doubles
contours. Les photos de l'exercice 8 presentent ces limites de point de vue.
La fusion attenue les raccords, mais ne corrige pas la parallaxe ni les fortes
differences d'exposition. Ce projet ne fait pas d'ajustement global des cameras,
de projection cylindrique ou de fusion multibande.

Le nombre de comparaisons croit comme le carre du nombre de vues. Le canevas
est limite a 20 millions de pixels et moins de 32767 pixels par cote. Les
resultats ne sont pas promis identiques entre machines ou versions d'OpenCV.

Reference : [documentation OpenCV sur les homographies et la projection](https://docs.opencv.org/4.12.0/d9/dab/tutorial_homography.html).
