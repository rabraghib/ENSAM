## Matlab Cheatsheet: Initiation à Matlab

**Variables:**

- **Déclaration:** Pas nécessaire de déclarer les variables avant de les utiliser.
- **Affectation:** Utilisez `=` pour affecter une valeur à une variable.
- **Types:** Les variables peuvent stocker des entiers, des nombres réels, des chaînes de caractères, des matrices, etc.
- **Accéder à une variable:** Tapez le nom de la variable pour l'utiliser.

**Opérateurs:**

- **Arithmétiques:**
  - `+`, `-`, `.*`, `./`, `.^` (élément par élément)
  - `*`, `/` (matriciel)
  - `^` (puissance)
- **Comparaison:** `==`, `~=`, `<`, `>`, `<=`, `>=`
- **Logiques:** `&` (et), `|` (ou), `~` (non)

**Différence entre opération élément par élément et opération matricielle:**

- **Opération élément par élément:** Effectue l'opération mathématique sur **chaque élément** correspondant des matrices ou tableaux de même taille.
- **Opération matricielle:** Effectue l'opération mathématique sur les matrices entières en suivant les règles de l'algèbre linéaire.

**Fonctions d'arrondis:**

| Fonction   | Description                                        |
| ---------- | -------------------------------------------------- |
| `round(x)` | Entier le plus proche de x                         |
| `floor(x)` | Arrondi par défaut                                 |
| `ceil(x)`  | Arrondi par excès                                  |
| `fix(x)`   | Arrondi par défaut (positif) / par excès (négatif) |

**Normes:**

| Fonction         | Description                                  |
| ---------------- | -------------------------------------------- |
| `norm(v)`        | Norme euclidienne (‖. .. . ‖2 = √∑ 𝑥𝑖2) de v |
| `norm(v,2)`      | Norme euclidienne de v                       |
| `norm(v, 1)`     | Norme 1 de v                                 |
| `norm(v, Inf)`   | Norme infinie de v                           |
| `norm(v, 'fro')` | Norme de Frobenius de v                      |

**Commentaires:**

| Type                             | Syntaxe                          |
| -------------------------------- | -------------------------------- |
| Commentaire sur une ligne        | `%` suivi du commentaire         |
| Commentaire sur plusieurs lignes | `...` sur plusieurs lignes       |
| Bloc de commentaires             | `%{ ... }%` (scripts uniquement) |

**Autres:**

| Fonction              | Description                                             |
| --------------------- | ------------------------------------------------------- |
| `help`                | Affiche l'aide pour une commande                        |
| `who`                 | Affiche la liste des variables dans l'espace de travail |
| `whos`                | Affiche la liste des variables avec leurs propriétés    |
| `clear`               | Efface toutes les variables                             |
| `clear var1 var2 ...` | Efface les variables var1, var2, ...                    |
| `clc`                 | Efface la fenêtre de commande                           |
| `close all`           | Ferme toutes les figures                                |

**Remarques:**

- Ces notes ne sont qu'un résumé. Pour plus d'informations, consultez la documentation officielle de Matlab.
- Les constantes `i` et `j` représentent les nombres complexes imaginaires.
- Matlab reconnaît d'autres constantes, telles que `pi`, `eps`, `Inf`, `NaN`, `intmin`, `intmax`, `realmin`, et `realmax`.

## Matlab Cheatsheet: TP N° 2 - Vecteurs & Matrices

### Création de vecteurs et de matrices

- **Vecteur ligne:**
  - Séparateur: Espace ou virgule
  - Exemple: `vect1 = [2 3 4 2 5]`
- **Vecteur colonne:**
  - Séparateur: Point-virgule
  - Exemple: `vect4 = [2 ; 3 ; 4 ; 2 ; 5]`
- **Chaîne de caractères:**
  - Entre guillemets doubles: `'Texte'`
- **Matrice:**
  - Séparateur entre colonnes: Espace ou virgule
  - Séparateur entre lignes: Point-virgule
  - Exemple: `A = [1 2 3 ; 4 5 6 ; 7 8 9]`

### Vecteurs usuels

- `X1 = 0:2:10` : Vecteur de 0 à 10 avec pas de 2
- `X2 = 1:0.5:4` : Vecteur avec pas de 0.5
- `X3 = 10:-1:0` : Vecteur avec pas négatif
- `X4 = 1:10` : Vecteur avec pas par défaut (1)
- `x = [1 3 5]; y = [x 6 8 10]` : Concaténation horizontale
- `z = [x;1:3]` : Concaténation verticale
- `linspace(a,b,n)` : Vecteur équidistant de a à b avec n points
- `length(x)` : Longueur du vecteur x
- `size(x)` : Taille de la matrice x
- `numel(x)` : Nombre d'éléments de x

### Matrices usuelles

- `ones(n)` : Matrice de 1 (taille nxn)
- `ones(n,m)` : Matrice de 1 (taille nxm)
- `zeros(n)` : Matrice de 0 (taille nxn)
- `zeros(n,m)` : Matrice de 0 (taille nxm)
- `eye(n)` : Matrice identité (taille nxn)
- `eye(n,m)` : Matrice identité (taille nxm)
- `rand(n)` : Matrice aléatoire entre 0 et 1 (taille nxn)
- `rand(n,m)` : Matrice aléatoire entre 0 et 1 (taille nxm)
- `randn(m,n)` : Matrice aléatoire suivant la loi normale (taille mxn)

### Indexation de vecteurs et de matrices

- `x(3)` : Accéder à l'élément 3 du vecteur x
- `x(4) = 17` : Modifier l'élément 4 du vecteur x
- `x(2:5)` : Sous-vecteur de 2 à 5
- `x(3:5)=[]` : Supprimer des éléments
- `dot(x,y)` : Produit scalaire (vecteurs lignes ou colonnes de même taille)
- `sum(x)` : Somme des éléments du vecteur x
- `prod(x)` : Produit des éléments du vecteur x
- `A(3,2)` : Accéder à l'élément de la ligne 3 et colonne 2 de la matrice A
- `A(5)` : Accéder à la ligne 5 de la matrice A
- `A(3,2) = 11` : Modifier l'élément de la ligne 3 et colonne 2 de la matrice A

### Fonctions et Opérations sur les matrices

- `M = ones(3,3); x= M(5,5)` : Accès invalide (erreur)
- `M(5,5) = 10` : Compléter la matrice par des 0
- `M = zeros(3); M(5,5) = 0` : Accès invalide (même après modification)
- `M = ones(3,5)*77` : Remplir la matrice avec 77
- `M=rand(3,4); M(:) = 77` : Vecteur ligne pour remplir la matrice
- `M = repmat(M,3,5)` : Répéter la matrice
- `M = 77; M = M(ones(3,5));` : Remplir la matrice avec 77
- `M = ones(5)*77;` : Remplir la matrice avec

## Matlab Cheatsheet: TP N° 3 - Représentation graphique

### Création de figures

- `figure` : Crée une nouvelle figure
- `close` : Ferme une figure
- `subplot(m,n,p)` : Crée une grille de m x n sous-figures et active la p-ième sous-figure

### Graphisme 2D

- `plot(x,y)` : Graphe en 2D avec des points reliés par des droites
- `semilogx(x,y)` : Graphe en 2D avec axe des x logarithmique
- `semilogy(x,y)` : Graphe en 2D avec axe des y logarithmique
- `loglog(x,y)` : Graphe en 2D avec axes logarithmiques
- `plotyy(x,y1,x,y2)` : Graphe avec deux axes y
- `hold on` : Superpose plusieurs graphes dans la même figure
- `hold off` : Désactive le mode superposition
- `title('Titre du graphe')` : Ajoute un titre au graphe
- `xlabel('Légende axe X')` : Ajoute une légende à l'axe X
- `ylabel('Légende axe Y')` : Ajoute une légende à l'axe Y
- `axis([xmin xmax ymin ymax])` : Définit les limites des axes
- `legend('Légende courbe 1', 'Légende courbe 2', ...)` : Ajoute une légende aux courbes
- `grid` : Ajoute une grille au graphe
- `text(x,y,'Texte')` : Ajoute un texte à la position (x,y)
- `set(p,'Color','red','LineWidth',2)` : Modifie la couleur et l'épaisseur d'une courbe

### Outils supplémentaires

- `fplot(@(x) f(x))` : Trace le graphe de la fonction f(x)
- `subplot(m,n,p)` : Crée une grille de m x n sous-figures et active la p-ième sous-figure

**Exemples d'utilisation**

```MATLAB
% Tracer la fonction sin(x)
x = -pi:0.1:pi;
y = sin(x);
plot(x,y);

% Tracer plusieurs courbes dans la même figure
x = -pi:0.1:pi;
y1 = sin(x);
y2 = cos(x);
plot(x,y1,x,y2);

% Tracer un graphe avec deux axes y
x = 0:0.1:10;
y1 = exp(x);
y2 = log(x);
plotyy(x,y1,x,y2);

% Crée une grille de 2 x 2 sous-figures et active la sous-figure 3
subplot(2,2,3);
plot(x,y1);
```

**Remarques**

- N'oubliez pas d'inclure les instructions `hold on` et `hold off` si vous souhaitez superposer plusieurs graphes.
- Vous pouvez utiliser des commandes avancées pour personnaliser l'apparence de vos graphes, telles que la modification des couleurs, des styles de ligne, des marqueurs, etc.
- Consultez la documentation de Matlab pour plus d'informations sur les fonctions de graphisme disponibles.

## Matlab Cheatsheet: TP N° 4 - Outils de développement

### Scripts

- Un script est un fichier texte avec l'extension `.m` qui contient des instructions Matlab.
- Il permet de stocker des séquences d'instructions pour les réutiliser ultérieurement.
- On l'exécute en tapant son nom dans la fenêtre de commande.
- Les scripts sont utiles pour modifier des instructions facilement et pour les partager.

### Création d'un script

1. Ouvrir l'éditeur de script Matlab.
2. Ecrire les instructions Matlab.
3. Enregistrer le fichier avec l'extension `.m`.

### Exécution d'un script

1. Se positionner dans le dossier du script.
2. Taper le nom du script dans la fenêtre de commande.

### Fonctions

- Une fonction est un script qui commence par le mot-clé `function`.
- Elle permet de définir un bloc d'instructions réutilisable.
- On l'appelle en utilisant son nom suivi de parenthèses contenant les arguments.

### Exemple de fonction

```MATLAB
function sommeDeDeuxNombre(a,b)
  res = a+b;
end
sommeDeDeuxNombre(3,5) % Affiche 8
```

### Boucles

- **`for`:** Répète un bloc d'instructions un nombre de fois défini.
- **`while`:** Répète un bloc d'instructions tant qu'une condition est vraie.

### Exemples de boucles

```MATLAB
% Boucle for pour afficher les nombres de 1 à 10
for i = 1:10
  disp(i);
end

% Boucle while pour calculer le factoriel de 10
n = 10;
f = n;
while n > 1
  n = n-1;
  f = f*n;
end
disp(['n! = ' num2str(f)])
```

### Structures conditionnelles

- **`if`:** Exécute un bloc d'instructions si une condition est vraie.
- **`switch`:** Exécute un des plusieurs blocs d'instructions en fonction d'une valeur.

### Exemples de structures conditionnelles

```MATLAB
% Si x est inférieur à y, affiche "x est inférieur à y"
x = 3;
y = 5;
if x < y
  disp('x est inférieur à y');
end

% Switch pour afficher le jour de la semaine en fonction d'un nombre
jour = 3;
switch jour
  case 1
    disp('Lundi');
  case 2
    disp('Mardi');
  case 3
    disp('Mercredi');
  otherwise
    disp('Jour inconnu');
end
```

**Remarques**

- N'oubliez pas d'inclure les instructions `end` à la fin des blocs d'instructions.
- Vous pouvez utiliser des commandes avancées pour personnaliser le comportement des scripts, des fonctions, des boucles et des structures conditionnelles.
- Consultez la documentation de Matlab pour plus d'informations sur les outils de développement disponibles.

## Matlab Cheatsheet: TP N° 5 - Les fonctions

**Function Implementation and Usage**

- Functions are scripts (.m files) with input and output parameters.
- The syntax is: `function [output_args] = Untitled(input_args)`
- `output_args` can be omitted if there is only one output parameter.
- Comments are necessary for function documentation.

**Activity 1: Implement and Use a Function**

1. Create a function `produit(a,b)` that calculates the product of two numbers.
2. Save the function as `produit.m`.
3. Test the function: `e = produit(2,4)`.

**Activity 2: Local Variables**

- Local variables are only visible within the function they are declared in.
- Use `clear all` to clear workspace variables.
- Function arguments are passed by value, not by reference.
- Use `end` to terminate a function.

**Activity 3: Function Documentation**

- Add comments above the first function statement to document the function.
- Use `help produit` to view the function documentation.

**Activity 4: nargin, nargout, varargin, and varargout**

- `nargin` returns the number of input arguments.
- `nargout` returns the number of output arguments.
- `varargin` allows for a dynamic number of input arguments.
- `varargout` allows for a dynamic number of output arguments.

**Activity 5: Subfunctions**

- Subfunctions are defined within the same file as the main function.
- Subfunctions are only visible within the main function and other subfunctions.

**Example: diamCricfSurface.m**

```MATLAB
function [d c s] = diamCricfSurface(r)
d= diametreCercle(r);
c= criconferenceCercle(r);
s= surfaceCercle(r);
end

function d = diametreCercle(r)
d=r*2;
end

function c = criconferenceCercle(r)
c=r*2*pi;
end

function s = surfaceCercle(r)
s=r^2*pi;
end
```

**Execution:**

```MATLAB
[x y z] = diamCricfSurface(2)
x = 4
y = 12.5664
z = 12.5664
```

**Subfunctions are only visible within the file.**

```MATLAB
criconferenceCercle(4)
% Undefined function 'criconferenceCercle' for input arguments of type 'double'.
```
