# MapReduce · Sujet blanc

Pour chaque exercice, écrire Map et Reduce, puis montrer les paires émises, les groupes après shuffle et le résultat. Le premier champ de chaque ligne est une donnée métier.

## 1. Accès par page

Entrées : /menu?lang=fr, /menu?lang=en, /aide, /menu.

Compter les accès par chemin, sans les paramètres. Proposer un combiner.

## 2. Station et année

Chaque ligne donne la station, l’année, la température et la pluie. Le tiret indique une mesure absente. Calculer minimum, moyenne et maximum par mesure. Ne pas inventer de zéro.

```text
Nord,2026,12,4
Nord,2026,18,-
Nord,2026,30,8
Nord,2025,6,2
```

Les deux premières lignes vont au premier Mapper et les deux dernières au second. Montrer comment fusionner leurs statistiques.

## 3. Jointure

Produits (id, nom) : (P1, Thé), (P2, Café). Ventes (ticket, id, quantité) : (7,P1,3), (8,P3,1), (9,P1,2).

Écrire la jointure interne qui donne ticket, nom et quantité. Les ventes peuvent arriver avant le produit.

## 4. Amis communs

Graphe non orienté : A a B et C pour amis, B a A et D, C a A et D, D a B et C.

Produire chaque paire non ordonnée qui a au moins un ami commun et le nombre correspondant.

[Corrigé](practice-solution.md)
