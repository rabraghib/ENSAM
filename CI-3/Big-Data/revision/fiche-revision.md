# Technologies Big Data · Fiche de révision

**Épreuve annoncée** — questions à choix multiples et exercices MapReduce. Cette fiche couvre les travaux dirigés (TD) et les travaux pratiques (TP) 01 à 05.

## 1. Reconnaître le problème

- **Big Data et science des données**
  - Le **Big Data** concerne la collecte, le stockage et le traitement à une échelle qui dépasse les moyens habituels.
  - La **science des données** cherche à extraire des connaissances ou à prédire, même sur un petit échantillon.

### Les cinq dimensions du Big Data

| Dimension | Indice dans un énoncé                  | Réponse possible                        |
| --------- | -------------------------------------- | --------------------------------------- |
| Volume    | Plusieurs téraoctets de journaux       | Répartir les fichiers et les calculs    |
| Vélocité  | Alertes attendues en quelques secondes | Traiter le flux par micro-lots          |
| Variété   | Tables, messages JSON, vidéos          | Adapter le schéma à la lecture          |
| Véracité  | Capteurs défaillants, doublons         | Valider, nettoyer et mesurer les rejets |
| Valeur    | Décision à améliorer                   | Mesurer par exemple les fraudes évitées |

- Un seul V qui change fortement peut justifier une nouvelle architecture.
- **Niveaux de structuration des données**
  - Structuré = colonnes typées fixes.
  - Semi-structuré = clés ou balises variables, comme JavaScript Object Notation (JSON).
  - Non structuré = son, image ou texte libre.
- **Conventions de taille**
  - En décimal, chaque palier multiplie par 1 000 entre ko, Mo, Go, To, Po, Eo, Zo et Yo.
  - Les exercices Hadoop emploient souvent 1 Go = 1 024 Mo.
- **Stratégies de mise à l’échelle**
  - **Scale-up** = renforcer une machine, avec un plafond matériel.
  - **Scale-out** = ajouter des nœuds, avec des coûts de réseau, de coordination et de reprise.
- **Stockage selon la charge**
  - Un système de gestion de base de données relationnelle convient aux transactions et aux mises à jour fines.
  - Un système de fichiers distribué privilégie le débit sur de grands fichiers.

## 2. Hadoop et HDFS · TP 01

### Composants de Hadoop

- Origines — Nutch, Google File System (GFS) et MapReduce.
- Hadoop Common fournit les bibliothèques partagées.
- Hadoop Distributed File System (HDFS) stocke les fichiers.
- Yet Another Resource Negotiator (YARN) répartit les ressources.
- MapReduce organise les calculs distribués.

- **Modes d’exécution de Hadoop**
  - **Local** — un processus et le système de fichiers local.
  - **Pseudo-distribué** — plusieurs démons sur une machine.
  - **Distribué** — plusieurs machines.
- **Taille des fichiers et performances**
  - HDFS favorise les écritures séquentielles puis les lectures répétées.
  - Les petits fichiers multiplient les métadonnées en mémoire et les ouvertures.
- Un stockage objet comme Amazon Simple Storage Service (S3) permet de conserver les données indépendamment de la durée de vie du cluster.

### Qui transporte quoi ?

| Composant                     | Responsabilité                                                                                   |
| ----------------------------- | ------------------------------------------------------------------------------------------------ |
| NameNode                      | Arborescence, droits, association fichiers-blocs et localisation des répliques                   |
| DataNode                      | Stockage des blocs, lecture, écriture, signaux de vie et rapports de blocs                       |
| Secondary NameNode            | Fusion périodique de l’image des métadonnées (FsImage) et du journal des modifications (EditLog) |
| NameNode en attente (standby) | Reprend le service en haute disponibilité grâce au journal partagé et au mécanisme de bascule    |

1. **Lecture** — le client demande les emplacements au NameNode, puis lit directement une réplique proche sur un DataNode et peut en essayer une autre en cas d’échec.
2. **Écriture** — le NameNode choisit les cibles, le client envoie les paquets au premier DataNode, les suivants les relaient et les accusés reviennent en sens inverse.
3. **Reprise** — le NameNode recharge l’image, rejoue les modifications et reçoit les rapports de blocs.
   - Le mode sûr (_safe mode_) limite temporairement les écritures.

### Calculer les blocs et prévoir la panne

- Pour chaque fichier de taille S, compter **⌈S / B⌉ blocs** de taille maximale B.
  - Additionner après arrondi pour plusieurs fichiers.
- Pour un facteur r atteint, compter **r × nombre de blocs** copies et **r × S** octets utiles stockés, hors métadonnées.
  - Le dernier bloc ne réserve que les données écrites.
- **Taille de bloc et réplication**
  - Réglages usuels du cours — 128 Mo et r = 3.
  - Au TP, r = 2 sur deux DataNodes et le troisième est optionnel.
- Exemple avec 60 Mo et B = 8 Mo — 7 blocs pleins et 1 de 4 Mo, soit 16 copies et 120 Mo avec r = 2.
  - Un fichier de 26 octets requiert 52 octets utiles.
- **Pannes et restauration des répliques**
  - Après expiration des signaux de vie, un bloc avec une copie survivante reste lisible.
    - Un troisième nœud permet de recréer la seconde copie.
  - Ajouter ce nœud ne déplace pas automatiquement tous les anciens blocs.
    - Au retour du nœud perdu, HDFS peut retirer les copies excédentaires.
  - Sans copie accessible, le bloc est indisponible.
  - Sans NameNode actif, même des blocs intacts ne suffisent plus à ouvrir un fichier par son chemin.
- Délai HDFS du cours = 2 × intervalle de vérification + 10 × intervalle de signalement, soit 10 min 30 par défaut et environ 50 s au TP.
  - Un délai trop court augmente les fausses alertes.

### Commandes à savoir lire

```bash
docker compose up -d
docker compose ps
docker compose --profile ft up -d
docker exec -it namenode bash
# Dans le conteneur, avec BigFile.txt présent localement
hdfs dfs -mkdir -p /inputLarge
hdfs dfs -D dfs.blocksize=8388608 -put BigFile.txt /inputLarge/
hdfs dfs -ls -h /inputLarge
hdfs dfs -du -h /inputLarge
hdfs fsck /inputLarge -files -blocks -locations
hdfs dfsadmin -report
hdfs dfsadmin -safemode get
EXAMPLES=/opt/hadoop-3.2.1/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.2.1.jar
hadoop jar "$EXAMPLES" wordcount /inputLarge /outputLarge
hdfs dfs -cat '/outputLarge/part-r-*'
hdfs dfs -get /outputLarge ./resultats
yarn application -list -appStates ALL
yarn node -list -all
```

- **Commandes locales et HDFS**
  - `ls` inspecte le disque local du conteneur.
  - `hdfs dfs -ls` interroge HDFS. `-put` importe et `-get` exporte.
- Choisir un répertoire de sortie encore inexistant pour éviter l’écrasement. `_SUCCESS` signale la réussite et les fichiers `part-r-*` contiennent les résultats.
- Pour 2 millions de lignes de 5 mots, la somme de tous les comptes doit valoir 10 millions, même si le vocabulaire ne contient que 20 mots.
- Sur l’hôte, `docker compose down` conserve les volumes nommés.
  - L’option `-v` les supprime.

## 3. MapReduce · du découpage à la clé du TD

1. **Split** — un bloc est physique, un InputSplit est logique.
   - InputFormat définit les splits et RecordReader en tire des enregistrements.
2. **Map** — une tâche par split, zéro à plusieurs paires par enregistrement.
   - TextInputFormat fournit la position en octets du début de ligne et son texte.
3. **Shuffle & Sort** — le partitionneur dirige toutes les occurrences d’une clé vers le même reducer.
   - Le système transfère, trie et regroupe les valeurs par clé.
4. **Reduce** — traiter chaque groupe et écrire les résultats.
   - Un reducer peut traiter plusieurs clés.

- Le développeur fixe le nombre de tâches Reduce avec `job.setNumReduceTasks(R)`.

- Avec un split par bloc, 1 024 Mo divisibles par 128 Mo donnent 8 tâches Map, indépendamment du nombre de copies.
  - La localité privilégiée est le même nœud, puis le même rack, puis un autre rack.

### Choix de la clé et des valeurs

| Problème         | Émission du mapper                                                                                     | Travail du reducer                                                                                 |
| ---------------- | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| WordCount        | Pour chaque mot normalisé, `(mot, 1)`                                                                  | Sommer les 1                                                                                       |
| Accès web        | `(chemin, 1)` après extraction du premier champ                                                        | Sommer par page. Retirer la partie après `?` uniquement si les variantes doivent fusionner         |
| Météo            | `((station, année), (température, précipitation))`                                                     | Suivre séparément minimum, somme, maximum et effectif de chaque mesure puis diviser                |
| Jointure interne | `(clientID, ("C", nom, ville))` ou `(clientID, ("O", commandeID, montant))`                            | Repérer la fiche et émettre une ligne par commande correspondante, quel que soit l’ordre d’arrivée |
| Amis communs     | Pour chaque utilisateur U, émettre `((min(A,B), max(A,B)), U)` pour chaque paire distincte de ses amis | Compter les U distincts. Compléter par zéro les paires absentes si nécessaire                      |

### Pseudo-code des exercices du TD

**Accès par page** — les lignes commencent par le chemin demandé.

```text
map(ligne):
    page = premier_champ(ligne)
    émettre(page, 1)
reduce(page, comptes):
    émettre(page, somme(comptes))
```

**Météo** — regrouper par station et année.

```text
map(ligne):
    émettre((station, année), (température, précipitation))
reduce(clé, observations):
    pour chaque mesure dans [température, précipitation]:
        valeurs = observations valides de cette mesure
        si valeurs non vides:
            émettre((clé, mesure), (min(valeurs), somme(valeurs)/nombre(valeurs), max(valeurs)))
```

**Jointure** — un client C01 nommé Ahmed à Casablanca passe trois commandes.

```text
map_client(id, nom, ville): émettre(id, ("C", nom, ville))
map_commande(id, numéro, montant): émettre(id, ("O", numéro, montant))
reduce(id, valeurs):
    séparer la fiche C des commandes O
    si fiche C présente:
        pour chaque commande O:
            émettre(numéro, (nom, ville, montant))
```

- C01 produit trois lignes, dont `1001,Ahmed,Casablanca,250`.
- Un client C04 sans commande ne produit aucune ligne.

**Amis communs** — les listes d’amis de B, C et D contiennent toutes A et E.

```text
map(U, amis):
    pour chaque paire A < E parmi les amis distincts de U:
        émettre((A, E), U)
reduce(paire, témoins):
    émettre(paire, nombre_distinct(témoins))
```

- La paire (A, E) reçoit B, C et D → trois amis communs, même sans lien direct.
- Une liste de taille n entraîne n(n−1)/2 émissions.

### Combiner une agrégation

- Un **combiner** peut réduire localement les transferts si les résultats partiels se recombinent correctement, même après zéro ou plusieurs passages.
- Exemple de moyenne — pour [10, 20] et [90], fusionner (30, 2) et (90, 1) donne 120/3 = 40.
  - La moyenne des moyennes donnerait 52,5.

## 4. De Hadoop 1 à YARN

- **Organisation de MapReduce v1**
  - Dans MapReduce version 1 (MRv1), le JobTracker centralise ressources, planification et reprise.
  - Les TaskTrackers exécutent les tâches dans des emplacements Map ou Reduce rigides.
  - La centralisation limite le passage à l’échelle.

| Hadoop 2 et suivants   | Rôle et panne                                                                                                                                                        |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ResourceManager (RM)   | Global. ApplicationsManager accepte la soumission et organise le lancement du premier conteneur. Scheduler alloue les ressources. Un RM de secours permet la bascule |
| NodeManager (NM)       | Par machine. Lance et surveille les conteneurs, signale les ressources au RM                                                                                         |
| ApplicationMaster (AM) | Par application. Demande les conteneurs au RM, contacte les NM, suit et relance les tâches                                                                           |
| Conteneur YARN         | Allocation de mémoire et de cœurs virtuels pour un processus, distincte d’un conteneur Docker                                                                        |

- Cycle — client → RM → premier NM lance l’AM → AM négocie avec le RM → NM lancent les tâches → AM rend les ressources.
- NM perdu après 10 min par défaut, 30 s au TP.
  - Le RM retire le nœud et l’AM reprogramme les tâches perdues sur les données répliquées.
- Si l’AM tombe, le RM peut en relancer un dans la limite configurée de deux tentatives au total dans le cours.
- TP 01 — 6 conteneurs Docker au départ, 8 avec le profil `ft`.
  - Par NM, 1 536 Mo / 512 Mo = 3 tâches Map au maximum avant réservation pour l’AM et limites en cœurs.
- **Ordonnanceurs YARN**
  - **First In, First Out (FIFO)** sert par ordre d’arrivée.
  - **Capacity** garantit des parts aux files avec emprunt possible.
  - **Fair** rééquilibre les ressources entre applications actives.
- **Supervision du cluster**
  - Interfaces du TP — NameNode 9870, ResourceManager 8088.
  - Une panne DataNode touche les blocs, une panne NodeManager touche l’exécution.

## 5. NoSQL et HBase · TP 02

### Modèles NoSQL (Not Only SQL, Structured Query Language)

- Clé-valeur → accès direct par identifiant.
- Document → objets imbriqués.
- Graphe → parcours de relations.
- Familles de colonnes → lignes larges et clairsemées.

### Organisation de HBase

- HBase permet des lectures et écritures ciblées sur HDFS.
  - Les lignes sont triées selon les octets de la **RowKey**.
- **Structure d’une cellule HBase**
  - Les familles sont déclarées à la création.
  - Les qualificatifs peuvent varier par ligne.
  - Une cellule se lit par ligne, famille, qualificatif et horodatage, avec la dernière version visible par défaut.
- **Composants HBase**
  - **HMaster** attribue et équilibre les régions, plages de clés contiguës.
  - **ZooKeeper** assure la coordination.
  - Les **RegionServers** servent les lectures et écritures.
- **Accès aux données**
  - Écriture — journal de reprise Write-Ahead Log (WAL) → MemStore en mémoire → vidage en HFiles sur HDFS.
  - À la lecture, tenir compte des données récentes en mémoire et des fichiers persistés.
- Le TP utilise un conteneur autonome avec stockage interne.
  - Interface HMaster sur 16010, service Thrift sur 9090.

- Dans `docker exec -it hbaseContainer hbase shell`, les dernières lignes illustrent les suppressions.

```ruby
create 'bibliotheque', 'auteur', 'livre'
list
describe 'bibliotheque'
put 'bibliotheque', 'jverne', 'livre:editeur', 'Hetzel'
put 'bibliotheque', 'vhugo', 'auteur:nom', 'Hugo'
get 'bibliotheque', 'jverne', 'livre:editeur'
scan 'bibliotheque'
alter 'bibliotheque', NAME => 'auteur', VERSIONS => 5
delete 'bibliotheque', 'vhugo', 'auteur:prenom'
deleteall 'bibliotheque', 'vhugo'
disable 'bibliotheque'
drop 'bibliotheque'
exit
```

- Pour importer le fichier de personnes du TP, ignorer l’en-tête et émettre deux `put` par ligne avec la même clé, un pour `info:nom` et un pour `info:ville`, après création de la famille `info`.

## 6. Spark Core · TP 03

- **Exécution des traitements Spark**
  - Spark enchaîne les opérations et permet de réutiliser les résultats en mémoire, ce qui aide les traitements itératifs.
  - Les lectures, redistributions et débordements sur disque restent possibles.
  - Spark peut utiliser HDFS et YARN.

- **Modules Spark**
  - Spark Core gère les tâches.
  - Spark SQL traite les tables.
  - Structured Streaming traite les flux.
  - MLlib fournit les outils d’apprentissage automatique.
  - GraphX traite les graphes.
- **Acteurs d’une application Spark**
  - Le **driver** exécute le programme principal et planifie le travail.
  - SparkSession donne accès au moteur et `spark.sparkContext` au contexte de calcul.
  - Le gestionnaire de cluster attribue les ressources.
  - Les **workers** hébergent les **executors** qui calculent et conservent les partitions.
- **Modes de lancement**
  - `spark-submit --master 'local[*]' /work/wordcount.py /work/texte.txt` utilise les cœurs locaux.
  - Avec `--master spark://spark-master:7077` en mode client, le driver reste au lancement et les executors lisent le chemin partagé.
- **Interfaces et ports du TP**
  - Interfaces — master 8080, workers 8081 et 8082, application active 4040.
  - Dans le TP 04, Jupyter héberge le driver et écoute sur 8888.

### Du code aux tâches

- Un **Resilient Distributed Dataset (RDD)** est une collection distribuée, immuable et partitionnée.
  - Sa filiation (_lineage_) décrit comment reconstruire une partition perdue.

1. **Création d’un RDD**
   - `sc.parallelize(liste, 8)` impose 8 partitions.
   - `sc.textFile(chemin, 8)` demande un minimum indicatif et produit un élément par ligne.
2. Les transformations paresseuses construisent un graphe orienté sans cycle (_Directed Acyclic Graph_, DAG).
   - Une erreur de lecture peut donc apparaître à la première action.
3. Une action déclenche un ou plusieurs jobs.
   - Un shuffle marque une frontière entre stages.

- Les transformations locales successives peuvent partager le même stage.

4. Un stage complet lance une tâche par partition à traiter.
   - Avec 10 partitions et 4 cœurs disponibles à un cœur par tâche, prévoir au moins 3 vagues.
5. Exemple sans réutilisation — 8 partitions en entrée, `map` puis `reduceByKey(..., 3)` avec shuffle puis `collect` donnent 8 + 3 tâches sur deux stages.
   - Une autre action peut réutiliser les sorties de shuffle.

| Opération                                        | Effet                                                                                               |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------- |
| `map(f)`, `flatMap(f)`, `filter(p)`              | Une sortie par élément, zéro à plusieurs sorties aplaties, conservation des éléments vérifiant p    |
| `union`, `distinct`, `intersection`, `cartesian` | Concaténation avec doublons, dédoublonnage, éléments communs distincts, toutes les paires           |
| `reduceByKey`                                    | Combine localement puis globalement par clé avec une opération associative et commutative           |
| `groupByKey`                                     | Rassemble toutes les valeurs. Coûteux en réseau et mémoire pour une simple somme                    |
| `join`, `mapValues`, `sortByKey(False)`          | Associe les valeurs de même clé, transforme les valeurs seules, trie les clés par ordre décroissant |
| `first`, `take(n)`, `takeOrdered(n, key=...)`    | Premier élément, échantillon de tête, n premiers selon un critère                                   |
| `count`, `reduce`, `collect`, `saveAsTextFile`   | Effectif, agrégat global, totalité vers le driver avec risque de saturation, écriture distribuée    |

```python
import re
mots = sc.textFile("/work/texte.txt").flatMap(
    lambda ligne: re.findall(r"\w+", ligne.lower()))
comptes = mots.map(lambda mot: (mot, 1)).reduceByKey(lambda a, b: a + b)
top = comptes.takeOrdered(3, key=lambda p: (-p[1], p[0]))

# Après retrait de l'en-tête et découpage des lignes du TP 03
ca = lignes.map(lambda x: (x[2], int(x[4]) * float(x[5]))).reduceByKey(lambda a, b: a + b)
ca.cache()
total = ca.values().sum()
par_region = ca.join(regions).take(5)  # regions contient (ville, région)
ca.unpersist()
```

- **Agrégations des ventes**
  - Quantité vendue par produit — clé produit et somme des quantités.
  - Chiffre d’affaires par client — clé client et somme des quantités × prix unitaires.
- `getNumPartitions()` donne le nombre de partitions, `glom().collect()` montre leur contenu sur petit volume, `toDebugString()` montre les dépendances.
- **Effets du partitionnement**
  - Trop peu de partitions laissent des cœurs inactifs.
  - Trop de petites tâches augmentent le coût de coordination.
  - Sur un petit fichier, le local peut gagner.
- **Mise en cache**
  - `cache()` marque le résultat à conserver.
  - Une action complète le matérialise.
  - Vérifier _Storage_ et libérer avec `unpersist()`.

## 7. Spark SQL et optimisation · TP 04

- **Représentations et optimisation**
  - Un DataFrame expose des colonnes typées à **Catalyst**.
  - Une requête SQL et son équivalent DataFrame peuvent produire le même plan physique.
  - Les fonctions Python arbitraires des RDD masquent cette structure.

```python
from pyspark.sql import functions as F
# Exemple avec un schéma réduit pour un fichier à trois colonnes
tx = spark.read.csv(chemin, header=True, schema="tx_id LONG, pays STRING, montant DOUBLE")
tx.createOrReplaceTempView("tx")
res = spark.sql("SELECT pays, SUM(montant) AS ca FROM tx GROUP BY pays")
res.explain("formatted")
res.show()
```

- **Lecture CSV**
  - Un fichier CSV (_Comma-Separated Values_) exige de parcourir du texte.
  - `inferSchema=True` peut déclencher une lecture supplémentaire.
  - Un schéma explicite évite cette inférence et permet de prévoir un identifiant sur 64 bits.
- **Parquet** est typé, compressé et colonnaire.
  - Un filtre simple sur une colonne peut éviter des groupes de lignes grâce aux statistiques.
- **Mesurer** sur la même action et les mêmes données, contrôler le résultat, comparer octets lus, shuffle, nombre et durée des tâches, puis modifier un paramètre à la fois.

| Indice dans `explain`                      | Interprétation                                                                              |
| ------------------------------------------ | ------------------------------------------------------------------------------------------- |
| `ReadSchema`                               | Colonnes physiques nécessaires après élimination des colonnes inutiles                      |
| `PushedFilters`                            | Prédicats transmis au lecteur. Un filtre transmis ne garantit pas une baisse des octets lus |
| `PartitionFilters`                         | Répertoires écartés avant lecture selon les clés de partition                               |
| `Exchange hashpartitioning`                | Redistribution réseau pour rapprocher les mêmes clés                                        |
| `SortMergeJoin`                            | Sur deux grandes entrées, repartitionnement et tri si nécessaires puis fusion               |
| `BroadcastExchange` et `BroadcastHashJoin` | Petite table copiée sur chaque executor, grande table sondée localement                     |
| `BatchEvalPython`                          | Passage entre machine virtuelle Java et Python pour une fonction utilisateur classique      |
| `InMemoryTableScan`                        | Lecture d’un résultat déjà mis en cache                                                     |

- **Ajustement du nombre de partitions**
  - `repartition(n)` redistribue par shuffle.
  - `coalesce(n)` réduit généralement sans shuffle et peut limiter le parallélisme en amont.
- **Partitionnement à l’écriture**
  - `write.partitionBy("annee", "mois")` organise le disque.
  - Filtrer directement sur ces colonnes évite des répertoires.
  - Un identifiant presque unique créerait trop de petits fichiers.
- Si 4 tâches écrivent chacune dans 24 mois, jusqu’à 96 fichiers peuvent apparaître avec un fichier par tâche et par mois.
  - Le nombre de fichiers ne fixe pas à lui seul le nombre de tâches de lecture.
- **Réduction du volume traité**
  - Filtrer et projeter tôt.
  - Calculer le chiffre d’affaires par pays et mois sur les transactions valides après jointure avec les clients.
- `F.broadcast(clients)` convient si la table filtrée tient sur chaque executor.
  - `spark.sql.autoBroadcastJoinThreshold = -1` désactive le choix automatique standard.
- **Adaptive Query Execution (AQE)** utilise les statistiques réelles pour fusionner de petites partitions après shuffle, traiter certaines clés déséquilibrées ou changer de jointure.
  - Comparer le plan initial au plan final après action.
- **Optimisation des requêtes**
  - Une durée maximale très supérieure à la médiane suggère une clé dominante (_skew_).
  - Des tables organisées en compartiments compatibles (_bucketing_) peuvent éviter une redistribution lors de jointures répétées.
  - Préférer une fonction native à une _User-Defined Function_ (UDF) Python équivalente.
  - Mettre en cache le sous-ensemble filtré réutilisé et distinguer le coût de remplissage du coût de relecture.

## 8. Kafka et Structured Streaming · TP 05

- Producteur → topic Kafka `user-events` → lecture Spark → décodage → transformation → sortie console ou Parquet.

- **Adresses Kafka**
  - Adresse interne Docker du TP — `kafka:29092`.
  - Adresse locale sur la machine hôte — `localhost:9092`.
- **Publication et conservation**
  - Le producteur sérialise la clé `user_id` et la valeur JSON en octets.
  - Kafka conserve le journal pendant sa durée de rétention, même si Spark est arrêté.
- **Partitionnement du topic**
  - Le TP utilise un broker et trois partitions, donc une réplication de 1 sans copie de secours.
  - Avec un partitionneur stable et un nombre de partitions fixe, une même clé rejoint la même partition.
- **Ordre et identification dans Kafka**
  - L’ordre est garanti dans une partition.
  - Le triplet (topic, partition, offset) identifie un enregistrement.
- **Parallélisme de lecture et redistribution**
  - Par défaut, trois partitions Kafka donnent trois partitions de lecture Spark.
  - `spark.sql.shuffle.partitions=2` règle la redistribution ultérieure.
- **Démarrage et reprise**
  - Pour une nouvelle requête, `latest` commence à la fin du journal et `earliest` au premier message encore disponible.
  - Une reprise utilise les offsets du checkpoint.

```python
from pyspark.sql import functions as F
raw = (spark.readStream.format("kafka")
       .option("kafka.bootstrap.servers", "kafka:29092")
       .option("subscribe", "user-events").option("startingOffsets", "latest").load())
schema = "user_id INT, action STRING, page STRING, event_time LONG"
events = (raw.select(F.from_json(F.col("value").cast("string"), schema).alias("e"))
          .select("e.*").withColumn("event_time", F.col("event_time").cast("timestamp")))
counts = (events.withWatermark("event_time", "30 seconds")
          .groupBy(F.window("event_time", "30 seconds"), "action").count())
query = (counts.writeStream.format("console").outputMode("update")
         .trigger(processingTime="5 seconds").start())
query.awaitTermination()
```

- Les champs Kafka `key` et `value` sont binaires.
  - Un message mal formé peut donner des champs nuls après décodage.
  - Contrôler les rejets avant agrégation.
- **Horloges du flux**
  - **Temps d’événement** = instant métier transmis en secondes Unix.
  - **Timestamp Kafka** = horodatage du message.
  - **Temps de traitement** = instant où Spark le traite.
- Le trigger fixe la cadence visée des micro-lots.
  - À 2 événements/s, environ 10 événements arrivent en 5 s en régime stable.
- **Traitements avec ou sans état**
  - Filtrer `action != 'view'` est sans état.
  - Compter par utilisateur et action garde un état de 5 × 4 = 20 groupes au maximum dans le TP si les quatre actions sont admises.

### Modes de sortie

| Mode     | Résultat à chaque déclenchement                                                              |
| -------- | -------------------------------------------------------------------------------------------- |
| Append   | Nouvelles lignes définitives. Impossible pour un compte global qui peut encore changer       |
| Update   | Lignes modifiées pendant le micro-lot                                                        |
| Complete | Table agrégée entière. Permet le tri global après agrégation et conserve les anciens groupes |

### Fenêtres et reprise

- Une fenêtre fixe de 30 s est semi-ouverte.
  - Un événement à 12 h 00 min 30 s appartient à la deuxième fenêtre de la minute.
- Une fenêtre glissante de 30 s avec un pas de 10 s associe chaque événement à 3 fenêtres.
- Pour un seul flux, **watermark ≈ maximum des temps d’événement vus − retard autorisé**.
  - Sa progression dépend des données reçues.
- Si le maximum atteint 12 h 01 min 05 s avec 30 s de tolérance, le seuil atteint environ 12 h 00 min 35 s.
  - La fenêtre finissant à 12 h 00 min 30 s peut être finalisée en append et son état libéré.
- **Limites du watermark**
  - Un événement plus ancien que le seuil peut être ignoré.
  - Un flux silencieux ne fait pas avancer le maximum par la seule horloge.
- Sortie durable du TP — `events.writeStream.format("parquet").option("path", sortie).option("checkpointLocation", dossier).outputMode("append").trigger(processingTime="10 seconds").start()`.
- Le checkpoint propre à la requête conserve progression, validations et état éventuel.
  - Au redémarrage, Spark rattrape les messages encore disponibles.
- Une source rejouable, le même checkpoint et les validations du sink fichier permettent une écriture exactement une fois par enregistrement source dans le scénario du TP.
  - Deux messages métier identiques à des offsets différents restent deux entrées.
- Relire les fichiers produits avec `spark.read.parquet(sortie)` pour une analyse batch.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
