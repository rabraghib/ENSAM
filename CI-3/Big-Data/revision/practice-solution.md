# MapReduce · Corrigé

[Retour au sujet](practice-statement.md)

## 1. Accès par page

```text
Map(_, url) → emit(url.split("?")[0], 1)
Combine(page, valeurs) → emit(page, somme(valeurs))
Reduce(page, valeurs) → emit(page, somme(valeurs))
```

Sans combiner, émissions (/menu,1), (/menu,1), (/aide,1), (/menu,1). Groupes /menu → [1,1,1] et /aide → [1]. Résultats 3 et 1. La somme locale ne change pas le total.

## 2. Station et année

```text
Map(_, ligne):
    pour chaque mesure valide x:
        emit((station, année, mesure), (x, x, x, 1))
Combine(clé, statistiques):
    emit(clé, (min(minima), max(maxima), somme(sommes), somme(effectifs)))
Reduce(clé, statistiques):
    fusionner comme dans Combine
    emit(clé, (minimum, somme / effectif, maximum))
```

- Nord 2026, température → (12,18,30,2) et (30,30,30,1). Moyenne = 60 / 3 = 20. Résultat (12,20,30).
- Nord 2026, pluie → (4,4,4,1) et (8,8,8,1). Résultat (4,6,8).
- Nord 2025 → température (6,6,6), pluie (2,2,2).

## 3. Jointure

```text
MapProduit(id, nom) → emit(id, ("P", nom))
MapVente(ticket, id, q) → emit(id, ("V", ticket, q))
Reduce(id, lignes):
    séparer les produits des ventes par étiquette
    pour chaque produit et chaque vente du groupe:
        emit(ticket, nom, quantité)
```

P1 → [P Thé, V 7 3, V 9 2]. P2 → [P Café]. P3 → [V 8 1]. Seul P1 a les deux types. Résultats (7,Thé,3) et (9,Thé,2).

## 4. Amis communs

```text
Map(u, amis):
    F = trier(valeurs distinctes de amis)
    pour chaque i < j:
        emit((F[i], F[j]), u)
Reduce(paire, amis) → emit(paire, nombre(amis))
```

A et D émettent la clé (B,C). B et C émettent (A,D). Les deux groupes comptent chacun deux amis communs.
