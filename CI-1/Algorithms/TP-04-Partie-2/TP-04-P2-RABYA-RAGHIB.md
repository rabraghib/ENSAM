## Partie 02 : TP

### Exercice 1: Table de Hachage (TH) - gestion des collisions par chaînage.

1. Ecrire les fonctions permettant d'ajouter, rechercher ou supprimer un
   élément ( nombre entier ) dans une table de hachage de taille m en
   utilisant la gestion de collision par chainage et des structures de
   données de votre choix ( liste, dictionnaire, combinaison liste &
   dictionnaire, ... ). Prendre la FH H(c) = c[m]



```python
class TableDeHachage:
    def __init__(self, m):
        self.m = m
        self.T = [[] for _ in range(m)]

    def H(self, c):
        return c % self.m

    def insert(self, key, val):
        i = self.H(key)
        self.delete(key)
        self.T[i].append((key, val))

    def search(self, key):
        i = self.H(key)
        for k, v in self.T[i]:
            if k == key:
                return v
        return None

    def delete(self, key):
        i = self.H(key)
        for j in range(len(self.T[i])):
            k, v = self.T[i][j]
            if k == key:
                del self.T[i][j]
                return v
        return None

    def printHT(self):
        for i in range(self.m):
            print(i, end=": ")
            for k, v in self.T[i]:
                print(f"({k}, {v})", end=" ")
            print()
```

2. Prendre m = 100, 1000, 10000 puis 100000 et à chaque fois n = 2\*m.
   Générer aléatoirement n entiers puis insérer les dans la TH.



```python
import random

for m in [100, 1000, 10000, 100000]:
    n = 2 * m
    nums = [random.randint(0, 1000000) for _ in range(n)]

    print(f"\nTable de hachage de taille {m} pour {n} éléments:")
    HT = TableDeHachage(m)

    for num in nums:
        HT.insert(num, num)

    HT.printHT()
    print("-" * 50)
```

### Exercice 2: Table de hachage, gestion des collisions par adressage ouvert

On utilise une fonction h à 2 arguments h(c,i,a) : tel que i = nbr d'essais de
placement déjà effectués et le nombre a représente le pas.
Ajouter un élément de clé c à la table revient alors à regarder si la cellule
d'indice h(c,0,a) est vide. Si c'est le cas, on y met l'élément, sinon on
essaie la cellule d'indice h(c,1,a), puis h(c,2,a), ...

On considère la fonction de hachage :
h(c,i,a) = (h'(c)+ i\*a) mod(m) avec h'(c)= c mod(m) avec m = 11.


1. Proposer deux autres méthodes de sondage pour gérer les collisions:

   - Sondage quadratiques
   - Double hachage

2. Ecrire les fonctions permettant d'ajouter, rechercher ou supprimer un élément dans une table de hachage pour chaque manière de sondage.



```python
class TableDeHachageAddr:
    def __init__(self, m, h):
        self.m = m
        self.T = [None] * m
        self.h = h

    def insert(self, key, val):
        for i in range(self.m):
            index = self.h(key, i)
            if self.T[index] is None or self.T[index][0] == key:
                self.T[index] = (key, val)
                return
        raise Exception("HashTable is full")

    def search(self, key):
        for i in range(self.m):
            index = self.h(key, i)
            if self.T[index] is None:
                return None
            if self.T[index][0] == key:
                return self.T[index][1]
        return None

    def delete(self, key):
        for i in range(self.m):
            index = self.h(key, i)
            if self.T[index] is None:
                return None
            if self.T[index][0] == key:
                val = self.T[index][1]
                self.T[index] = None
                return val
        return None

    def printHT(self):
        for i in range(self.m):
            print(f"{i}: {self.T[i]}")
```


```python
# Sondage Linéaire


def create_HT_SL(m, a):
    def HPrime(c):
        return c % m

    def h(c, i):
        return (HPrime(c) + a * i) % m

    return TableDeHachageAddr(m, h)
```


```python
# Sondage Quadratique


def create_TH_SQ(m, a, b):
    def HPrime(c):
        return c % m

    def h(c, i):
        return (HPrime(c) + a * i + b * (i**2)) % m

    return TableDeHachageAddr(m, h)
```


```python
# Sondage Double Hachage


def create_TH_DH(m):
    def H1(c):
        return c % m

    def H2(c):
        return 1 + (c % (m - 1))

    def h(c, i):
        return (H1(c) + i * H2(c)) % m

    return TableDeHachageAddr(m, h)
```

3. Prendre m ~ 10, 100, 1000 puis 10000 (vous pouvez choisir m un nombre premier) et à chaque fois n = 0,7\*m. Générer aléatoirement n entier entre 0 et m-1 puis insérer les dans la TH en utilisant : sondage linéaire, quadratique et double hachage. Comparer et ploter les temps d’exécutions de chaque méthode.



```python
import random
import time
import matplotlib.pyplot as plt

m_vals = [11, 101, 997, 10007]  # primes

results = {
    "linear": [],
    "quadratic": [],
    "double_hashing": [],
}

for m in m_vals:
    n = int(0.7 * m)
    nums = [random.randint(0, m - 1) for _ in range(n)]

    # Sondage Linéaire
    start_time = time.time()
    HT = create_HT_SL(m, 1)
    for num in nums:
        HT.insert(num, num)
    results["linear"].append(time.time() - start_time)

    # Sondage Quadratique
    start_time = time.time()
    HT = create_TH_SQ(m, 1, 1)
    for num in nums:
        HT.insert(num, num)
    results["quadratic"].append(time.time() - start_time)

    # Double Hashachage
    start_time = time.time()
    HT = create_TH_DH(m)
    for num in nums:
        HT.insert(num, num)
    results["double_hashing"].append(time.time() - start_time)

plt.figure(figsize=(10, 6))
m_vals_str = [str(m) for m in m_vals]

for label, times in results.items():
    plt.plot(m_vals_str, times, label=label)

plt.title(
    "Comparaison des temps d'exécution pour différentes méthodes de sondage"
)
plt.xlabel("Size of Hash Table (m)")
plt.ylabel("Execution Time (seconds)")
plt.legend()
plt.grid()
plt.show()
```

### Exercice 3:

Implémenter le filtre de Bloom vu au cours, en prenant les paramètres (n, m, k) = (5.103, 25.103, 3). Les éléments traités seront des entiers générés aléatoirement et à vous de proposer les k Fonctions de Hachage.

Prendre k = 2, 3 et k = 4, puis comparer le pourcentage des faux positifs pour k=2,3 et 4.



```python
import random


class BloomFilter:
    def __init__(self, n, m, k):
        self.n = n
        self.m = m
        self.k = k
        self.filter = [0] * m
        self.hash_functions = [self.generate_H(k, m) for _ in range(k)]

    def generate_H(self, k, m):
        a, b = random.randint(1, m - 1), random.randint(1, m - 1)
        return lambda x, a=a, b=b: (a * x + b) % m

    def insert(self, x):
        for h in self.hash_functions:
            self.filter[h(x)] = 1

    def contains(self, x):
        return all(self.filter[h(x)] for h in self.hash_functions)


def test_false_positives(bloom_filter, T_tests):
    false_positives = 0
    for x in T_tests:
        if bloom_filter.contains(x):
            false_positives += 1
    return (false_positives / len(T_tests)) * 100


n = 10**3
m = 25 * (10**3)
k_values = [2, 3, 4]

T = set(random.randint(0, 10**6) for _ in range(n))
NoneT = set(random.randint(0, 10**6) for _ in range(n)) - T

results = {}

for k in k_values:
    # Pour avoir les meme fonctions de hackage
    random.seed(42)

    bloom_filter = BloomFilter(n, m, k)
    for x in T:
        bloom_filter.insert(x)

    results[k] = test_false_positives(bloom_filter, NoneT)

print("Comparaison des faux positifs:")
for k, false_pos in results.items():
    print(f"\nk={k}: {false_pos:.2f}%")
```

### Exercice 4: Implémentation d’un CMS

En utilisant les notations du cours, implémenter un CMS en choisissant les paramètres adéquats de sorte à montrer l’intérêt d’augmenter le nombre de fonctions de hachages pour améliorer la précision.



```python
import random


class CMS:
    def __init__(self, d, w):
        self.d = d
        self.w = w
        self.T = [[0] * w for _ in range(d)]
        self.hash_functions = [self.generate_H(d, w) for _ in range(d)]
        print("")

    def generate_H(self, d, w):
        a, b = random.randint(1, w - 1), random.randint(1, w - 1)
        return lambda x, a=a, b=b: (a * x + b) % w

    def insert(self, x):
        for i, h in enumerate(self.hash_functions):
            self.T[i][h(x)] += 1

    def ApproxCount(self, x):
        return min(self.T[i][h(x)] for i, h in enumerate(self.hash_functions))


def avg_error(cms, counts):
    errors = []
    for x, count_x in counts.items():
        errors.append(cms.ApproxCount(x) - count_x)
    return sum(errors) / len(errors)


w = 1000
d_vals = [1, 5]

T = [random.randint(0, 100000) for _ in range(1000)]
counts = {x: T.count(x) for x in set(T)}

results = {}

for d in d_vals:
    # Pour avoir les meme fonctions de hackage
    random.seed(42)
    cms = CMS(d, w)
    for x in T:
        cms.insert(x)

    results[d] = avg_error(cms, counts)

print("Comparaison des erreurs moyennes:")
for d, err in results.items():
    print(f" d={d}: {err:.2f}")
```
