# Fiche de Référence Python

## Écriture et Exécution de Code

| **Action**                  | **Commande**            |
| --------------------------- | ----------------------- |
| **Extension de Fichier**    | `.py`                   |
| **Exécuter un Script**      | `python nom_fichier.py` |
| **Démarrer l'Interpréteur** | `python`                |
| **Quitter l'Interpréteur**  | `quit()`                |

## Variables et Types de Données

| **Type**     | **Exemple**                       |
| ------------ | --------------------------------- |
| **Entier**   | `x = 5`                           |
| **Flottant** | `x = 3.14`                        |
| **Chaîne**   | `x = "bonjour"`                   |
| **Complexe** | `x = 3 + 7j` (`x = complex(3,7)`) |
| **Booléen**  | `x = True`                        |

## Opérations sur les Variables

| **Opération**            | **Syntaxe**   |
| ------------------------ | ------------- |
| **Affectation**          | `x = 5`       |
| **Affectation Multiple** | `x, y = 5, 9` |
| **Échange**              | `x, y = y, x` |
| **Type de Variable**     | `type(x)`     |

## Commentaires

| **Type**         | **Syntaxe**                     |
| ---------------- | ------------------------------- |
| **Une Ligne**    | `# Ceci est un commentaire`     |
| **Multi-lignes** | `"""Ceci est un commentaire"""` |

## Syntaxe de Base

| **Action**                   | **Syntaxe**                 |
| ---------------------------- | --------------------------- |
| **Afficher**                 | `print("Bonjour le monde")` |
| **Indentation**              | `if True:\n\tprint("Oui")`  |
| **Conversion de Type**       | `int("123")`, `str(123)`    |
| **Concaténation de Chaînes** | `"Bonjour" + "Monde"`       |
| **Répétition de Chaînes**    | `"Bonjour" * 3`             |

## Opérateurs

| **Type**                 | **Syntaxe**      | **Exemple** |
| ------------------------ | ---------------- | ----------- |
| **Addition**             | `+`              | `x + y`     |
| **Soustraction**         | `-`              | `x - y`     |
| **Multiplication**       | `*`              | `x * y`     |
| **Division**             | `/`              | `x / y`     |
| **Division Entière**     | `//`             | `x // y`    |
| **Modulo**               | `%`              | `x % y`     |
| **Puissance**            | `**`             | `x ** y`    |
| **Affectation Composée** | `+=, -=, *=, /=` | `x += 1`    |

## Entrée/Sortie

| **Action** | **Commande**                   |
| ---------- | ------------------------------ |
| **Entrée** | `input("Entrez une valeur: ")` |
| **Sortie** | `print("Valeur:", variable)`   |

## Fonctions Utiles

| **Fonction** | **Description**                 | **Exemple**       |
| ------------ | ------------------------------- | ----------------- |
| `type()`     | Retourne le type de la variable | `type(x)`         |
| `str()`      | Convertit en chaîne             | `str(123)`        |
| `int()`      | Convertit en entier             | `int("123")`      |
| `float()`    | Convertit en flottant           | `float("123.45")` |
| `min()`      | Retourne la valeur minimale     | `min(1, 2, 3)`    |
| `max()`      | Retourne la valeur maximale     | `max(1, 2, 3)`    |

## Exemples de Code

### Arithmétique de Base

```python
x = 5
y = 2
print(x + y)   # 7
print(x - y)   # 3
print(x * y)   # 10
print(x / y)   # 2.5
print(x // y)  # 2
print(x % y)   # 1
print(x ** y)  # 25
```

### Échange de Variables

```python
x, y = 5, 9
x, y = y, x
print(x, y)  # 9, 5
```

### Opérations sur les Chaînes

```python
A = "Bonjour"
B = "Monde"
print(A + B)  # BonjourMonde
print(A * 3)  # BonjourBonjourBonjour
```

### Conversion de Type

```python
i = "456"
print(int(i))    # 456
print(float(i))  # 456.0
```

### Entrée et Sortie

```python
prix = input("Entrez le prix: ")
print("Prix entré:", prix)
prix = int(prix)
print("Prix après conversion:", prix * 2)
```

# Chapitre 2. Affichage

## Fonction `print()`

| **Caractéristique**                   | **Exemple**                                |
| ------------------------------------- | ------------------------------------------ |
| Affiche l'argument passé              | `print("Bonjour Tout le monde !")`         |
| Insère un retour à la ligne           | `print("Après 1")`                         |
| Sans retour à la ligne (param. `end`) | `print("Bonjour Tout le monde !", end="")` |
| Affichage de plusieurs arguments      | `print("Hello", "world!")`                 |
| Affichage continu sur même ligne      | `print("Hello", end=" "); print("world!")` |

### Afficher le contenu d’une variable

```python
var = 3
print(var)  # Affiche : 3
```

### Afficher plusieurs variables

```python
x = 22
nom = "Ahmed"
print(nom, "a", x, "ans")  # Affiche : Ahmed a 22 ans
```

### Afficher sans séparateurs

```python
print(nom, "a", x, "ans", sep=" ")  # Affiche : Ahmed a 22 ans
print(nom, "a", x, "ans")           # Affiche : Ahmed a 22 ans
print(nom, "a", x, "ans", sep="*")  # Affiche : Ahmed*a*22*ans
```

## Écriture formatée

### `f-string` (depuis Python 3.6)

| **Caractéristique**                 | **Exemple**                                                   |
| ----------------------------------- | ------------------------------------------------------------- |
| Utilisation des `{}` pour variables | `print(f"Le prix HT est : {prixHT}")`                         |
| Variable utilisée plusieurs fois    | `var = "to"; print(f"{var} et {var} font {var}{var}")`        |
| Afficher valeurs numériques/chaînes | `print(f"Afficher l'entier {10} et le float {2.340876:.2f}")` |

#### Exemple

```python
prixHT = 200
prixTTC = 1.2 * prixHT
print(f"Le prix HT est : {prixHT}, et le prix TTC est : {prixTTC}")
```

### Spécification de format

```python
prixHT = 100
prixTTC = 1.2 * prixHT
print(f"Le prix HT est : {prixHT}, et le prix TTC est : {prixTTC:.2f}")
```

### Méthode `.format()`

```python
prixHT = 100
prixTTC = 1.2 * prixHT
ch = "Le prix HT est : {}, et le prix TTC est : {}"
print(ch.format(prixHT, prixTTC))
```

### Alignement et largeur

| **Alignement** | **Syntaxe**             |
| -------------- | ----------------------- |
| À droite       | `print(f"@{10:>6d}@")`  |
| À gauche       | `print(f"@{10:<6d}@")`  |
| Centré         | `print(f"@{10:^6d}@")`  |
| Remplissage    | `print(f"@{10:*^6d}@")` |
| Avec zéros     | `print(f"@{99:0>6d}@")` |

### Accolades dans `f-string`

```python
print(f"Afficher accolade Ouvrante : {{")
print(f"Afficher accolade Fermante : }}")
print(f"Afficher les deux accolades : {{ du texte ici }}")
```

### Expressions dans `f-string`

```python
print(f"Le résultat de 5 * 5 vaut {5 * 5}")
print(f"Le minimum est {min(1, -2, 4)}")
```

# Chapitre 3 : Concepts Python Essentiels

## Modules

- **Module** : Un fichier Python contenant des fonctions et des définitions réutilisables dans d'autres programmes. Aussi appelé bibliothèque.
- **Importer des Modules** :
  ```python
  import nom_du_module
  ```
  Exemple :
  ```python
  import random
  for i in range(3):
      print(random.randint(0, 10))
  ```

## Modules Courants

- **math** : Fonctions et constantes mathématiques de base (sin, cos, exp, pi).
- **random** : Génération de nombres aléatoires.
- **time** : Fonctions pour la manipulation du temps.
- **re** : Expressions régulières.
- **urllib** : Récupération de données sur Internet.
- **Tkinter** : Création d'interfaces graphiques.
- **os** : Interaction avec le système d'exploitation.

## Module : `random`

- **Permutation Aléatoire d'une Liste** :
  ```python
  import random
  x = [1, 2, 3, 4]
  random.shuffle(x)
  print(x)
  ```
- **Choix Aléatoire** :
  ```python
  bases = ["T", "C", "G", "A"]
  print(random.choice(bases))
  print(random.choices(bases, k=5))
  ```
- **Génération de Nombres Pseudo-aléatoires** :
  ```python
  random.seed(13)
  print(random.randint(0, 100))
  ```

## Fonctions

- **Définition de Fonction** :
  ```python
  def nom_fonction(paramètres):
      # corps de la fonction
      return valeur
  ```

### Exemple : Factorielle, Arrangement et Combinaison

- **Factorielle** :

  ```python
  def factorielle(n):
      resultat = 1
      for i in range(2, n + 1):
          resultat *= i
      return resultat

  print(factorielle(5))  # Résultat : 120
  ```

- **Arrangement (Permutation)** :

  ```python
  def arrangement(n, k):
      return factorielle(n) // factorielle(n - k)

  print(arrangement(5, 3))  # Résultat : 60
  ```

- **Combinaison** :

  ```python
  def combinaison(n, k):
      return factorielle(n) // (factorielle(k) * factorielle(n - k))

  print(combinaison(5, 3))  # Résultat : 10
  ```

## Passage de Paramètres

- **Par Valeur (immuable)** :

  ```python
  def incrementer(x, y):
      x += 1
      y *= 3
      return x, y

  x, y = 5, 4
  x, y = incrementer(x, y)
  print(x, y)  # Résultat : 6, 12
  ```

- **Par Référence (mutable)** :

  ```python
  def ajouter_un(liste):
      for i in range(len(liste)):
          liste[i] += 1

  ma_liste = [1, 2, 3]
  ajouter_un(ma_liste)
  print(ma_liste)  # Résultat : [2, 3, 4]
  ```

## Valeurs par Défaut des Paramètres

- **Fonction avec Paramètres par Défaut** :

  ```python
  def puissance(x, p=2):
      return x ** p

  print(puissance(3))    # Résultat : 9
  print(puissance(3, 3)) # Résultat : 27
  ```

## Variables : Locales vs Globales

- **Variables Locales** :

  ```python
  def carre(n):
      y2 = n ** 2
      return y2

  resultat = carre(3)
  # y2 n'est pas accessible ici
  ```

- **Variables Globales** :

  ```python
  w = 10

  def double(n):
      global w
      w = n * 2
      return w

  print(double(5))  # Résultat : 10
  print(w)          # Résultat : 10
  ```

## Récursivité

- **Factorielle en Utilisant la Récursivité** :

  ```python
  def factorielle(n):
      if n == 0:
          return 1
      return n * factorielle(n - 1)

  print(factorielle(5))  # Résultat : 120
  ```

- **Suite de Fibonacci en Utilisant la Récursivité** :

  ```python
  def fibonacci(n):
      if n == 0 ou n == 1:
          return n
      return fibonacci(n - 1) + fibonacci(n - 2)

  for i in range(7):
      print(fibonacci(i))  # Résultats : 0 1 1 2 3 5 8
  ```

## Méthodes de Chaînes de Caractères

- **Manipulations de Chaînes** :

  ```python
  s = "Bonjour, tout le monde!"
  print(s.upper())         # Résultat : "BONJOUR, TOUT LE MONDE!"
  print(s.lower())         # Résultat : "bonjour, tout le monde!"
  print(s.capitalize())    # Résultat : "Bonjour, tout le monde!"
  print(s.title())         # Résultat : "Bonjour, Tout Le Monde!"
  ```

- **Séparation et Jonction de Chaînes** :

  ```python
  items = "pomme,banane,orange"
  liste_items = items.split(",")
  print(liste_items)  # Résultat : ['pomme', 'banane', 'orange']

  joint = "-".join(liste_items)
  print(joint)  # Résultat : "pomme-banane-orange"
  ```

- **Recherche et Remplacement de Sous-chaînes** :

  ```python
  texte = "J'aime la programmation"
  position = texte.find("programmation")
  print(position)  # Résultat : 8

  nouveau_texte = texte.replace("aime", "adore")
  print(nouveau_texte)  # Résultat : "J'adore la programmation"
  ```

# Chapitre 4: Cheatsheet

## Opérateurs d'Appartenance

```python
L = [10, 20, 30]

print(10 in L)  # True
print(11 in L)  # False
print(31 not in L)  # True
```

## Chaînes de Caractères

```python
ch = "ABCD"

print('A' in ch)  # True
print('C' in ch)  # True
print('AB' in ch)  # True
print('E' in ch)  # False
print('T' not in ch)  # True
```

## Gamme de Nombres

```python
r = range(10, 20)

print(10 in r)  # True
print('10' in r)  # False
print(20 in r)  # False
print(21 not in r)  # True
```

## Longueur des Objets

```python
print("longueur L:", len(L))  # 3
print("longueur ch:", len(ch))  # 4
print("longueur r:", len(r))  # 10
```

## Tuples

```python
mytuple = ("Apple", "orange", "Kiwi")

print(mytuple)  # ('Apple', 'orange', 'Kiwi')
print(type(mytuple))  # <class 'tuple'>

thistuple = tuple(("Apple", "Orange", "cherry"))
print(thistuple)  # ('Apple', 'Orange', 'cherry')

tuple1 = ("apple", "orange", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)

print(tuple1)  # ('apple', 'orange', 'cherry')
print(tuple2)  # (1, 5, 7, 9, 3)
print(tuple3)  # (True, False, False)

TupleAnim = ("abc", 27, True, 70, "male")
print(TupleAnim)  # ('abc', 27, True, 70, 'male')

print(len(mytuple))  # 3

print(mytuple[0])  # Apple
print(mytuple[-1])  # Kiwi

thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple, "de longueur :", len(thistuple))  # ('apple', 'banana', 'cherry', 'apple', 'cherry') de longueur : 5

my_tuple = ("Apple", "orange", "Kiwi")
# my_tuple[0] = "Pomme"  # TypeError: 'tuple' object does not support item assignment

x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

print(x)  # ('apple', 'kiwi', 'cherry')

L = list(mytuple)
L.append("Melon")
Mytuple = tuple(L)
print(Mytuple)  # ('Apple', 'orange', 'Kiwi', 'Melon')

print(tuple(sorted(Mytuple)))  # ('Apple', 'Kiwi', 'Melon', 'orange')

thistuple = ("apple",)
print(type(thistuple))  # <class 'tuple'>

thistuple = ("apple")
print(type(thistuple))  # <class 'str'>

thistuple = tuple("apple")
print(type(thistuple))  # <class 'tuple'>

othTuple = mytuple
cpTuple = mytuple.copy()
LT = list(mytuple)
CopTuple = tuple(LT)

print(mytuple)  # ('Apple', 'orange', 'Kiwi')
print(othTuple)  # ('Apple', 'orange', 'Kiwi')
print(CopTuple)  # ('Apple', 'orange', 'Kiwi')

UT = ("TestT",)
print(UT, type(UT), "lg :", len(UT))  # ('TestT',) <class 'tuple'> lg : 1

DT = tuple(("TestTe",))
print(DT, type(DT), "lg :", len(DT))  # ('TestTe',) <class 'tuple'> lg : 1

thistuple = ("apple", "orange", "cherry")
for elemT in thistuple:
    print(elemT)
```

## Sets

```python
thisSet = {"apple", "banana", "cherry", "apple"}
print(thisSet, "type :", type(thisSet), "de longueur :", len(thisSet))  # {'banana', 'cherry', 'apple'} type : <class 'set'> de longueur : 3

UnSet = {"apple", False, "banana", "cherry", True, 0, 1, 2}
print(UnSet, "de longueur :", len(UnSet))  # {False, 1, 2, 'apple', 'banana', 'cherry'} de longueur : 6

SetConv = set(["apple", False, "banana", "cherry", True, 0, 1, 2])
print(SetConv)  # {False, 1, 2, 'apple', 'banana', 'cherry'}

IniSet = set(("appLe", "banNana", "cherry"))
print(IniSet)  # {'cherry', 'banNana', 'appLe'}

thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)  # {'banana', 'cherry', 'apple', 'orange'}

thisset.remove("banana")
print(thisset)  # {'cherry', 'apple'}

thisset = {"apple", "banana", "cherry"}
for elemS in thisset:
    print(elemS)

UNset = {"apple"}
print(UNset, type(UNset))  # {'apple'} <class 'set'>
```

## Dictionnaires :

- Entité de correspondance (mapping), non séquentiels
- Permet d’associer une valeur à une clé : (clé, val)
  - Appelés tableaux associatifs

#### Créer un dictionnaire python :

```python
L = [5, 4, 22]
print(L[1])
a = {}
print(type(a))
b = dict()
print(type(b))
```

#### Opérations sur dictionnaires :

- Aj / Supp / Rempl / vérifier existence (clé, val)
- Trouver une Val / clé

#### Ajouter des valeurs :

```python
a = dict()
a["nom"] = "Benahmed"
a["prenom"] = "Amine"
print(a)

b = {"nom": "BenAhmed", "prenom": "Nabil", "poids": 70, "taille": 1.73}
print(b)
```

#### Doublons non autorisés :

```python
MyDict = {
  "brand": "Hyundai",
  "model": "Accent",
  "model": "Elantra",
  "year": 2024
}
print(MyDict) # La dernière utilisation écrase la première
```

#### Récupérer une valeur / clé : méthode get()

```python
name = b.get("nom")
print(name)
```

#### Si clé introuvable : valeur par défaut

```python
RechGen = b.get("age", f"Champ 'age' Intouvale !")
print(RechGen)
```

#### Vérifier la présence d'une clé :

```python
print("nom" in b)
```

#### Supprimer une entrée :

```python
a = {"nom": "BenAhmed", "prenom": "Nabil", "poids": 70, "taille": 1.73}
del a["nom"]
print(a)
```

#### Récupérer les clés :

```python
for UneCle in Fiche.keys():
    print(UneCle)
```

#### Récupérer les valeurs :

```python
for UneVal in fichE.values():
    print(UneVal)
```

#### Récupérer les clés et valeurs :

```python
for CleVal in FichE.items():
    print(CleVal)
```

#### Dictionnaire avec des tuples comme clés :

```python
b = {}
b[(3,2)] = 12
b[(4,5)] = 13
print(b)
print((3,2) in b)
```

#### Copier un dictionnaire :

```python
d = {"k1": "Bensadik", "k2": "Nabil"}
e = d.copy()
d["k1"] = "ZAID"
print(d)
print(e)
```

#### Fusionner des dictionnaires :

```python
a.update(b)
print(a)
```

## Tableaux :

- Python ne prend pas en charge les tableaux, mais les listes peuvent être utilisées à la place.
- Utiliser les bibliothèques array ou numpy pour travailler avec des tableaux.

#### Utiliser array :

```python
from array import array

t = array("i", [10, 20, 30, 40])
print(t)
```

#### Utiliser numpy :

```python
import numpy as np

tab = np.array([10, 12, 8])
print(tab)
```

#### Conversion implicite :

```python
timp = np.array([10, 12, 8, 11, 3.5, "100"])
print(timp)
```

#### Produit scalaire :

```python
a = np.array([1, 3, 4])
b = np.array([20, 10, 30])
print(np.dot(a, b))
print(a @ b)
```

#### Produit terme à terme :

```python
prod = a * b
print(prod)
```

## Matrices :

```python
tm = np.array([[10, 20, 70], [30, 40, 90]])
print(tm)
```

#### Afficher une matrice :

```python
for Lg in Mat:
    print(Lg)
```

#### Modifier les éléments :

```python
Mat = Mat + 1
print(Mat)
```

#### Comparer deux matrices :

```python
R = (X == Y)
print(R.all())
```

#### Produits matriciels :

```python
print(A @ B)
print(np.dot(A, B))
```

#### Transposée d'une matrice :

```python
TrMat = Mat.transpose()
print(TrMat)
```

#### Matrice complexe conjuguée :

```python
uConj = np.conj(u)
print(uConj)
```

#### Matrice transposée conjuguée :

```python
print(np.conj(u.T))
```

#### Déterminant :

```python
from numpy.linalg import det
print(round(det(mt)))
```

#### Inverse :

```python
from numpy.linalg import inv
print(inv(a))
```

#### Redimensionner une matrice :

```python
NouvMat = Mat.reshape(3, 2)
print(NouvMat)
```

## Fichiers :

- `open()` : nom du fichier et mode (r, a, w, x)
- `close()` : fermer le fichier après utilisation

#### Lire tout le fichier :

```python
f = open("etudiants.txt")
print(f.read())
f.close()
```

#### Lire ligne par ligne :

```python
f = open("etudiants.txt", "rt")
for x in f:
    print(x)
f.close()
```

#### Ajouter du texte :

```python
f = open("etudiants.txt", "a")
f.write("\nHind:23:F:5:Oujda")
f.close()
```

#### Écrire dans un fichier (écrase l'existant) :

```python
f = open("etudiants.txt", "w")
f.write("Fatal Error! I have deleted the content!")
f.close()
```

#### Créer un fichier (erreur si le fichier existe) :

```python
f = open("etudiants.txt", "x")
f.write("New content!")
f.close()
```
