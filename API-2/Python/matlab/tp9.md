## Matlab Cheatsheet: TP N° 10 - Interfaces graphiques sur Matlab (GUI)

Voir le cours

## Matlab Cheatsheet: TP N° 10 - Traitement d'image

### 1. Correspondance Matrice-Image

**a. Créer une image à partir d'une matrice:**

- `image(A)` affiche la matrice `A` en tant qu'image.

**b. Générer une image aléatoire:**

- `image(randi(80,20))` génère une image aléatoire de 20x20 pixels avec des valeurs entre 0 et 80.
- Bouclez dans une boucle `for` avec `pause(1)` pour afficher une séquence d'images aléatoires.

**c. Afficher le code et la couleur correspondants:**

- Utilisez une boucle `for` et les fonctions `pause()` et `image()` pour afficher le code et la couleur correspondants.
- Exemple de code pour afficher les couleurs entre 1 et 100.

### 2. Lecture et affichage d'une image

- `A = imread('nom_image.jpg')` lit l'image nommée `nom_image.jpg` et la stocke dans la matrice `A`.
- `image(A)` affiche la matrice `A` en tant qu'image.
- `imshow(A)` ou `imagesc(A)` affiche l'image `A` avec une meilleure gestion des couleurs.

### 3. Image couleur et image en niveau de gris

- `B = rgb2gray(A)` convertit l'image couleur `A` en une image en niveau de gris `B`.
- Affichez l'image couleur et l'image en niveau de gris côte à côte en utilisant `subplot`.

### 4. Résolution d'une image

- Réduisez la résolution en conservant un pixel sur deux ou trois.
- Augmentez la résolution en conservant tous les pixels.
- Utilisez `subplot` pour afficher l'image originale et les images redimensionnées.

### 5. Rotation d'une image

- `rot90(A)` fait pivoter l'image `A` de 90 degrés.
- `rot90(A, 2)` fait pivoter l'image `A` de 180 degrés.
- `rot90(A, 3)` fait pivoter l'image `A` de 270 degrés.
- Utilisez des sous-parcelles pour afficher l'image originale et ses rotations.

### 6. Image miroir

- `B = A(end:-1:1,:,:)` crée une image miroir de `A` sur l'axe horizontal.
- `B = A(:, end:-1:1,:)` crée une image miroir de `A` sur l'axe vertical.
- Utilisez `subplot` pour afficher l'image originale et son miroir.

### 7. Contraste

- Augmentez ou diminuez le contraste en ajoutant ou en soustrayant une constante à l'image.
- Utilisez `subplot` pour afficher l'image originale et les images avec des contrastes modifiés.

## Matlab Cheatsheet: TP N° 11 - Traitement de Signal

### 1. Génération de signaux

- Utilisez `stem(t, x)` pour afficher un signal numérique `x` en fonction du temps `t`.
- `zeros(n, m)` crée une matrice de taille `n x m` remplie de zéros.
- `ones(n, m)` crée une matrice de taille `n x m` remplie de uns.
- `sin(f*t)` génère un signal sinusoïdal de fréquence `f`.
- `exp(-a*t)` génère un signal exponentiel décroissant avec une constante de temps `a`.

**Exemples:**

- Génération d'une impulsion unité: `t = -10:10; x = [zeros(1,10), 1, zeros(1,10)]; stem(t, x);`
- Génération d'un échelon unité: `t = -10:10; x = [zeros(1,10), ones(1,11)]; stem(t, x);`
- Génération d'un signal sinusoïdal: `t = -10:10; x = sin(0.35*t); stem(t, x);`
- Génération d'un signal exponentiel: `t = -10:10; u = [zeros(1,10), ones(1,11)]; x = exp(-0.2*t).*u; stem(t, x);`

### 2. Opérations sur les signaux

- `sigadd(x1, t1, x2, t2)` ajoute les signaux `x1` et `x2`.
- `sigsub(x1, t1, x2, t2)` soustrait le signal `x2` du signal `x1`.
- `sigmul(x1, t1, x2, t2)` multiplie les signaux `x1` et `x2`.
- `sigdiv(x1, t1, x2, t2)` divise le signal `x1` par le signal `x2`.

### 3. Décalage et retournement temporels

- `x[n - N]` décale le signal `x[n]` de `N` échantillons dans le temps.
- `x[-n]` retourne le signal `x[n]` dans le temps.

**Exemples:**

- Décalage d'un échelon unité: `t = -10:10; delta = [zeros(1,10), ones(1,11)]; stem(t, delta); stem(t-2, delta); stem(t+2, delta);`
- Retournement temporel d'un signal exponentiel: `t = -10:10; u = [zeros(1,10), ones(1,11)]; x = exp(-0.2*t).*u; stem(t, x); stem(t, x(end:-1:1));`

### 4. Lecture et manipulation de signaux audio

- `load nom_fichier.mat; sound(y)` lit le fichier audio `nom_fichier.mat` et le lit.
- `sound(y, Fs)` lit le signal audio `y` au taux d'échantillonnage `Fs`.
- `nBits = 16; sound(y, Fs, nBits)` lit le signal audio `y` avec une profondeur de bit `nBits`.
- `y = 1:10; sound(y, 2*Fs)` convertit une matrice en un signal audio et le lit.
- `player = audioplayer(y, Fs); play(player)` lit un signal audio à l'aide d'un lecteur audio.
- `recObj = audiorecorder; recordblocking(recObj, 5); play(recObj);` enregistre et lit un échantillon de discours.

**Remarque:** N'oubliez pas de remplacer `nom_fichier.mat` par le nom réel du fichier audio que vous souhaitez utiliser.

### 5. Fonctions utiles

- `Fs` : Renvoie le taux d'échantillonnage du signal audio actuel.
- `getaudiodata(recObj)` : Extrait les données d'un enregistrement audio.
- `plot(myRecording)` : Trace un signal audio enregistré.

## Matlab Cheatsheet: TP N° 12 - Structures de Données

### Création de structures

- Utilisez `Donnees1.nom = 'valeur';` pour définir un champ nommé `nom` avec la valeur `valeur` dans la structure `Donnees1`.
- Utilisez `struct('nom','valeur',...)` pour créer une structure directement avec des champs et des valeurs.
- Exemple : `Donnees2 = struct('nom','Matlab','prenom','Mamad','fonction','Ingénieur','age',30);`

### Accéder aux valeurs

- Utilisez `Nom_structure.nom_champ` pour accéder à un champ nommé `nom_champ` dans la structure `Nom_structure`.
- Exemple : `Donnees(2,1).nom` renvoie la valeur du champ `nom` dans le premier élément de la deuxième rangée de la structure `Donnees(2,1)`.

### Accéder à des éléments particuliers

- Utilisez `Donnees(1,1).data = {[1 2 ; 3 4] 'raw'};` pour stocker des données hétérogènes dans un champ.
- Utilisez `Donnees(1,1).data{1}` pour accéder au premier élément du champ `data`.
- Utilisez `Donnees(1,1).data{1}(2,1)` pour accéder à un élément spécifique d'un tableau stocké dans un champ.

### Fonctions utiles

- `fieldnames(structure)` : Renvoie la liste des champs d'un niveau de la structure.
- `rmfield(structure, 'nom_champ')` : Supprime le champ `nom_champ` de la structure.
- `isfield(structure, 'nom_champ')` : Vérifie si le champ `nom_champ` existe dans la structure.

### Exercice 1 : Créer et modifier des structures

1. Créez une structure `patient(1)` avec les champs `name`, `billing` et `test`.
2. Ajoutez un patient `patient(2)` avec des champs similaires.
3. Utilisez la fonction `struct` pour créer les structures de manière alternative.

**Solution:**

```matlab
% Patient 1
patient(1).name = 'John Doe';
patient(1).billing = 127.00;
patient(1).test = [79, 75, 73; 180, 178, 177.5; 220, 210, 205];

% Patient 2
patient(2).name = 'Ann Lane';
patient(2).billing = 28.50;
patient(2).test = [68, 70, 68; 118, 118, 119; 172, 170, 169];

% Création alternative avec struct
patient3 = struct('name', {'John Doe', 'Ann Lane'}, ...
                  'billing', {127.00, 28.50}, ...
                  'test', {{[79, 75, 73], [180, 178, 177.5], [220, 210, 205]}, ...
                           {[68, 70, 68], [118, 118, 119], [172, 170, 169]}});
```
