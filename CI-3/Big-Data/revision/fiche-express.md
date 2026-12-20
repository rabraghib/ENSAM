# Technologies Big Data — Fiche express

**Examen** · Questions à choix multiples et exercices MapReduce.

## MapReduce — Écrire une solution sur papier

1. Définir une clé par résultat attendu.
2. **Map** — indiquer chaque paire émise pour une ligne.
3. **Shuffle** — réunir les valeurs de même clé.
4. **Reduce** — calculer le résultat sans supposer l’ordre des valeurs.

### Quatre exercices à reproduire

- **Accès web** — émettre `(chemin, 1)` puis sommer.
  - Supprimer les paramètres après `?` seulement pour regrouper les variantes.
- **Météo** — clé `(station, année)`.
  - Par mesure, conserver minimum, maximum, somme et nombre de valeurs valides.
  - Pour [10, 20] et [90], fusionner (30, 2) et (90, 1) → moyenne 40.
  - Un combiner local est facultatif et peut intervenir plusieurs fois.
- **Jointure interne** — clé client, valeur marquée client ou commande.
  - Rattacher chaque commande à sa fiche client.
  - Sans correspondance → aucune ligne.
- **Amis communs** — pour chaque personne U, produire chaque paire non ordonnée de ses amis avec U comme valeur.
  - Pour B → A, E et C → A, E, la paire (A, E) reçoit B et C → deux amis communs.

## Hadoop — Calculs et rôles

- **Hadoop Distributed File System (HDFS)** — le NameNode localise, les DataNodes servent les blocs.
  - Blocs = somme des arrondis supérieurs par fichier.
  - Pour 129 et 1 Mo, blocs de 128 Mo → 2 + 1 blocs.
  - Réplication 3 → 9 copies, 390 Mo utiles, 3 tâches Map si un split par bloc.
  - Le Secondary NameNode consolide les métadonnées, le standby peut prendre le relais.
- **Yet Another Resource Negotiator (YARN)** — gestion des ressources.
  - ResourceManager → arbitrage global.
  - NodeManager → conteneurs locaux.
  - ApplicationMaster → coordination d’une application.

## HBase — Accès ciblé

- Clé de ligne triée → famille déclarée → qualificatif flexible → version horodatée.
- `get` lit une ligne, `scan` parcourt une plage.
- Écriture → journal de reprise puis mémoire puis fichiers persistants.

## Spark — Lire un programme

- **Resilient Distributed Dataset (RDD)** — collection immuable partitionnée.
- **Opérations sur les RDD**
  - Transformations paresseuses → action → exécution.
  - `map` produit un élément par entrée, `flatMap` en produit zéro à plusieurs.
  - `reduceByKey` combine localement avant transfert, `groupByKey` transporte les valeurs.
  - Jointure avec 2 lignes à gauche et 3 à droite pour la même clé → 6 paires.
  - `collect` rapatrie tout sur le pilote.
- **Shuffle** — redistribution et frontière de stage.
  - 8 partitions en entrée puis réduction sur 3 partitions → 11 tâches sur deux stages complets.

## Spark SQL — Diagnostic du plan

- `ReadSchema` → colonnes réellement lues.
- `PartitionFilters` → répertoires écartés selon le partitionnement.
- `PushedFilters` → filtre transmis au lecteur, gain variable.
- `Exchange` → redistribution. `BroadcastHashJoin` → petite table diffusée.
- `cache()` marque un résultat réutilisable, une action complète remplit le cache.

## Kafka et Structured Streaming — Reprise et temps

- Ordre garanti dans une partition, position donnée par son offset.
- Valeur binaire → chaîne → objet structuré → temps d’événement.
- **Modes de sortie**
  - Append → nouvelles lignes définitives.
  - Update → groupes modifiés.
  - Complete → table de résultats entière.
- **Watermark** ≈ temps maximal observé − retard toléré.
  - 12 h 01 min 05 s moins 30 s → 12 h 00 min 35 s.
  - La fenêtre finissant à 12 h 00 min 30 s peut être finalisée.
- Le checkpoint conserve la progression et l’état pour reprendre le flux.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
