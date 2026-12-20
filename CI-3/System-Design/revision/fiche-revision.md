# System Design · Fiche de révision

Programme de travail en l’absence de consignes plus précises — C01 à C04 et travaux pratiques (TP) 01 à 04.

## 1. Répartition de charge · TP 01

### Principe de la répartition

- Un répartiteur reçoit les requêtes sur une adresse unique et choisit un serveur disponible.
- **Règles de répartition**
  - **Round robin** — alterner les serveurs sans mesurer la charge.
  - **Moins de connexions** — choisir le serveur qui traite le moins de connexions actives.
  - **Affinité** — orienter le même client vers le même serveur pour préserver une session locale, au risque de déséquilibrer la charge.

### Protocole de comparaison

**Comparer 500 requêtes sur un serveur puis sur trois.**

1. Construire le service Spring Web avec `./mvnw clean package -DskipTests`.
2. Dans trois terminaux PowerShell, adapter la lettre et le port de la commande ci-dessous pour A/8081, B/8082 et C/8083.
3. Vérifier `GET /health` sur chaque port, puis `GET /products/1`.
4. Comparer la même charge en direct sur A puis via Nginx sur 8080.

```powershell
$env:INSTANCE_ID="A"
java -jar target/lab01-0.0.1-SNAPSHOT.jar --server.port=8081
javac LoadTestClient.java
java LoadTestClient http://localhost:8081/products/1 500 20
docker run --rm -p 8080:8080 -v "$PWD\nginx\nginx.conf:/etc/nginx/nginx.conf:ro" nginx
java LoadTestClient http://localhost:8080/products/1 500 20
```

#### Rôle des composants

- Exécuter le client dans un terminal libre et laisser les serveurs et Nginx tourner.
- `@RestController` expose `@GetMapping("/products/{id}")` avec `@PathVariable`.
- `Thread.sleep(50)` simule 50 ms de travail par appel et `servedByInstance` identifie le processus.
- `AtomicInteger.incrementAndGet()` évite les incréments perdus entre threads d’une instance et chaque processus conserve son propre compteur.
- `upstream productservicepool` regroupe les trois `server host.docker.internal:808X` pour joindre l’hôte depuis Docker.
- `listen 8080` reçoit les appels et `proxy_pass http://productservicepool` les transmet en rotation (round robin par défaut à poids égaux).

| Mesure          | Calcul ou interprétation                                                                  |
| --------------- | ----------------------------------------------------------------------------------------- |
| Concurrence     | 20 threads dans le pool fixe, 500 tentatives au total                                     |
| Débit du client | Tentatives / durée murale en secondes                                                     |
| Débit utile     | Réponses de statut 200 / durée murale                                                     |
| Latence moyenne | Somme des durées individuelles / tentatives, échecs inclus dans ce client                 |
| Fin du test     | `CountDownLatch` initialisé à 500, `countDown()` dans `finally`, `await()` avant le bilan |

### Interprétation des mesures

**Exemple calculé.** En 2 s, 500 tentatives dont 490 succès donnent 250 tentatives/s, 245 succès/s et 2 % d’échecs.

- À 20 appels simultanés de 50 ms, le client atteint au mieux environ 20 / 0,05 = 400 succès/s hors surcoûts.
- Si A absorbe déjà cette charge, ajouter B et C ne triple pas le débit, surtout sur une machine partagée.
- Pour tester la panne, lancer `2000 20` via 8080, arrêter B et suivre les échecs ainsi que les instances restantes.
- La détection passive apprend des erreurs de trafic, tandis que des sondes actives périodiques sur `/health` réduisent le délai de détection au prix de trafic supplémentaire.

## 2. GraphQL · C01 et TP 02

GraphQL est un langage de requêtes pour interfaces de programmation (API) et un moteur qui résout les champs demandés à partir des données existantes.

### Requêtes, types et résolution

- Développement chez Facebook en 2012, ouverture du projet en 2015.
- Une API REST (Representational State Transfer) expose typiquement plusieurs ressources avec des représentations prédéfinies.
- Avec GraphQL, le client sélectionne les champs utiles sur un point d’entrée commun et peut traverser les relations en une opération.
- Cela réduit les champs superflus (_overfetching_) et les allers-retours pour compléter la réponse (_underfetching_).
- Un appel réseau peut néanmoins déclencher plusieurs accès aux sources.

| Racine         | Usage                                           | Spring                                    |
| -------------- | ----------------------------------------------- | ----------------------------------------- |
| `Query`        | Lire un livre, ses avis et son stock            | `@QueryMapping`                           |
| `Mutation`     | Créer une vidéo et choisir les champs retournés | `@MutationMapping`                        |
| `Subscription` | Recevoir chaque changement publié               | `@SubscriptionMapping` avec `Flux<Video>` |

### Lire le contrat et prévoir la réponse

```graphql
type Book {
  uuid: ID!
  title: String
  Reviews: [Review]
  inventory: Inventory
}
type Review {
  id: ID
  txt: String
  stars: Int
}
type Inventory {
  qty: Int
}
type MyQuery {
  getBook(uuid: ID!): Book
  search(q: String): [Book]
}
schema {
  query: MyQuery
}
```

#### Requête de lecture

```graphql
query {
  getBook(uuid: "A123") {
    title
    Reviews {
      stars
    }
    inventory {
      qty
    }
  }
}
```

#### Validation, valeurs nulles et erreurs

- Le validateur vérifie noms, casse, arguments et types avant exécution.
- Le _resolver_ de `getBook` fournit le parent dont l’identifiant permet de charger avis et stock.
- La réponse sous `data.getBook` reproduit la sélection, avec `Reviews` sous forme de liste et sans `uuid` ni `txt`.
- Les scalaires `String`, `Int`, `Float`, `Boolean` et `ID` sont des feuilles, les objets réclament une sous-sélection.
- `enum` limite les valeurs possibles et `interface` définit des champs communs à plusieurs types.
- **Nullabilité des listes GraphQL**
  - `[Video!]!` impose une liste non nulle sans élément nul, éventuellement vide.
  - `[Video]` accepte une liste nulle ou des éléments nuls.
- `input` décrit les données d’entrée structurées et `type` les objets que le client peut sélectionner.

### Atelier vidéo

1. Relier `Video.creator` par `@ManyToOne` à `Creator.videos` avec `@OneToMany(mappedBy="creator")`.
2. Créer deux `JpaRepository` pour la persistance Java (JPA), alimenter H2 en mémoire (`jdbc:h2:mem:video-db`) et activer la console avec `spring.h2.console.enabled=true`.
3. Placer les fichiers `.graphqls` sous `src/main/resources/graphql/` et faire correspondre chaque champ racine à une méthode du `@Controller`.
4. Activer `spring.graphql.graphiql.enabled=true` et tester dans `http://localhost:8090/graphiql`.
5. Lier `creatorById(id:22)` à `@Argument Long id` et traiter l’absence avec `DataFetcherExceptionResolverAdapter.resolveToSingleError` pour produire une erreur GraphQL explicite.
6. Le TP écrit `id: Float` dans son schéma, alors que `ID` exprime mieux un identifiant dans un nouveau contrat.

#### Schéma du service vidéo

```graphql
query {
  videoList {
    id
    name
  }
}
mutation {
  saveVideo(video: { name: "RPC", creator: { name: "Sam" } }) {
    name
  }
}
subscription {
  notifyVideoChange {
    name
    creator {
      name
    }
  }
}
```

#### Résolution côté serveur

- `saveVideo` prend un `VideoRequest` contenant un `CreatorRequest` et `saveCreator` accepte directement un `CreatorRequest`.
- Les objets de transfert (DTO, _Data Transfer Objects_) et ModelMapper isolent les entrées et sorties des entités persistées.
- Pour l’abonnement, configurer `spring.graphql.websocket.path=/graphql` et utiliser WebFlux.
- Le générateur du TP modifie la vidéo 1 environ chaque seconde et émet la vidéo mise à jour.

## 3. Cache · C02

**Cas du lancement d’un film.** Des lectures massives ciblent le même titre, rarement modifié, dont une copie légèrement ancienne reste acceptable.

- Sans cache, le pool de connexions se remplit, les requêtes attendent, les délais expirent et les nouvelles tentatives aggravent la surcharge.
- Un cache garde temporairement un sous-ensemble réutilisable pour réduire latence, charge en base et coût de calcul.
- Éviter les résultats peu réutilisés, trop volumineux, très changeants ou exigeant une fraîcheur absolue.

### Où placer une copie ?

| Du plus rapide au plus lent | Latence indicative  | Propriété                             |
| --------------------------- | ------------------- | ------------------------------------- |
| Registres du processeur     | < 1 ns              | Très peu de valeurs                   |
| Caches L1, L2, L3           | ≈ 1, 3–10, 10–20 ns | L3 souvent partagé, L4 facultatif     |
| Mémoire vive (RAM)          | ≈ 100 ns            | Volatile comme les niveaux précédents |
| Disque flash (SSD)          | ≈ 100 µs            | Persistant, sans mouvement mécanique  |
| Disque magnétique (HDD)     | ≈ 10 ms             | Persistant, déplacement mécanique     |

#### Du navigateur à la base

- **Niveaux de cache**
  - Le navigateur réutilise localement une réponse.
  - Un réseau de diffusion de contenu (CDN, _Content Delivery Network_) sert les copies depuis un serveur périphérique proche et contacte l’origine en cas d’absence.
  - Une `HashMap` applicative est rapide mais isolée, dupliquée entre instances et perdue au redémarrage.
  - Redis offre une copie en mémoire partagée entre instances avec un accès réseau.
  - La base gère aussi son propre cache de pages qui évite des lectures disque.

### Dimensionner et maintenir la fraîcheur

- _Hit_ = valeur disponible, _miss_ = valeur à recharger.
- Taux de succès $h = H/(H+M)$ pour $H$ hits et $M$ misses.
- À une lecture en base par miss, charge en base $= D(1-h)$ pour une demande $D$ et taux minimal $h ≥ 1-C/D$ si la capacité vaut $C$.
- À 500 000 lectures/s pour 10 000 requêtes/s admissibles, il faut au moins 98 % de hits.
- Passer de 98 % à 99 % divise la charge résiduelle par deux, et 99,9 % laisse 500 requêtes/s.

#### Clés et expiration

- Une clé doit inclure chaque paramètre qui modifie le résultat, par exemple `products:category=shoes:sort=price:page=2`.
- La durée de vie (TTL, _Time To Live_) courte accroît les misses et une durée longue prolonge la possibilité de données périmées.
- Disperser les expirations avec une petite variation aléatoire (_jitter_) évite une vague simultanée de rechargements.
- Après une modification, supprimer la copie, la mettre à jour ou tolérer son ancienneté jusqu’à expiration selon le besoin métier.

#### Stratégies de lecture et d’écriture

| Stratégie                  | Chemin et compromis                                                                                                                 |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Cache-aside / lazy loading | L’application lit le cache puis, sur miss, lit la base et remplit le cache. En écriture, elle modifie la base puis invalide la clé. |
| Read-through               | Le cache charge lui-même la donnée manquante via un chargeur configuré.                                                             |
| Write-through              | L’écriture attend la mise à jour du cache et de la base. Les lectures suivantes sont rapides, l’écriture plus lente.                |
| Write-behind / write-back  | Le cache acquitte avant la persistance différée, ce qui permet de grouper les écritures avec un risque de perte en cas de panne.    |
| Write-around               | Écriture directe en base sans remplir le cache, utile si les valeurs sont rarement relues. Invalider toute ancienne copie.          |

- Read-through et write-through se combinent pour déléguer lectures et écritures au cache.
- Avec cache-aside, un repli sur la base pendant une panne reste possible si la base absorbe la charge.

### Quelle entrée supprimer ?

L’expiration suit le temps, l’invalidation suit un changement et l’éviction libère de la place sous pression mémoire.

| Politique                   | Victime                     | Limite ou usage                                                              |
| --------------------------- | --------------------------- | ---------------------------------------------------------------------------- |
| LRU · Least Recently Used   | Accès le plus ancien        | Bon départ pour la localité temporelle, sensible aux grands parcours uniques |
| LFU · Least Frequently Used | Plus petit compteur d’accès | Popularité stable, ancienne popularité parfois trompeuse                     |
| FIFO · First In, First Out  | Première entrée insérée     | Simple, les lectures ne changent rien                                        |
| MRU · Most Recently Used    | Dernière entrée consultée   | Certains parcours cycliques dépassant la capacité                            |
| Random                      | Entrée aléatoire            | Peu de suivi, peut évincer une clé populaire                                 |

**Trace à refaire.** Capacité 3, insérer A, B, C, lire A puis insérer D donne B comme victime LRU, A en FIFO et A en MRU.

- Le TTL seul ne libère aucune place à temps si tout est encore valide.
- Un gros objet peu réutilisé peut évincer de nombreux petits objets utiles et polluer le cache.
- Comparer par route les hits, les évictions, les expirations, la mémoire, le trafic en base et la latence.

## 4. gRPC et Protocol Buffers · C03 et TP 03

Un appel de procédure distante (RPC, _Remote Procedure Call_) ressemble à un appel local côté code, mais traverse le réseau avec des délais, des erreurs et des annulations possibles.

### Transport, messages et modes de communication

- gRPC utilise ici le protocole HTTP/2 pour le transport et Protocol Buffers (Protobuf) pour la sérialisation binaire.
- Un contrat `.proto` commun permet par exemple à un client Python d’appeler un serveur Java.
- `message` décrit les champs typés, `service` regroupe les méthodes et `rpc` fixe le type de requête et de réponse.
- Dans `double amount = 2;`, 2 identifie le champ sur le fil et doit rester stable.
- `option java_package` choisit le paquet généré et `java_multiple_files = true` sépare les types de premier niveau.
- Pour envelopper une valeur simple, importer `google/protobuf/wrappers.proto` puis utiliser par exemple `google.protobuf.StringValue`.

| Méthode Bank         | Entrée → sortie                      | Modèle                                |
| -------------------- | ------------------------------------ | ------------------------------------- |
| `convert`            | `Request` → `Response`               | Unary, une réponse                    |
| `getCurrencyStream`  | `Request` → `stream Response`        | Server streaming, plusieurs cotations |
| `performStream`      | `stream Request` → `Response`        | Client streaming, bilan unique        |
| `fullCurrencyStream` | `stream Request` → `stream Response` | Bidirectionnel, flux indépendants     |

**Piège.** `repeated Video videos = 1;` regroupe plusieurs vidéos dans un message et seul `stream` dans la signature change le mode de communication.

### Du contrat à l’exécution

1. Compiler le contrat avec `protoc` et le plugin gRPC via Maven pour générer messages, base serveur et stub client.
2. Étendre `BankServiceGrpc.BankServiceImplBase`, redéfinir `convert` et lire `currencyFrom`, `amount` et `currencyTo`.
3. Construire la réponse avec `newBuilder()`, les setters et `build()` en appliquant le taux fixe du TP, `result = amount * 12.14`.
4. Envoyer la réponse avec `responseObserver.onNext(response)` puis terminer par `onCompleted()` ou signaler un échec par `onError(...)`.
5. Enregistrer le service avec `ServerBuilder.forPort(5555).addService(...).build()`, démarrer avec `start()` et garder le serveur actif avec `awaitTermination()`.
6. Côté client, créer un `ManagedChannel` vers `localhost:5555`, puis `BankServiceGrpc.newBlockingStub(channel)` et appeler `blockingStub.convert(request)`.
7. Le stub encode la requête, le serveur la décode et exécute la méthode, puis la réponse suit le trajet inverse.
8. Gérer les délais et annulations, puis fermer le canal avec `shutdown()` et libérer les ressources du serveur.

| Atelier                    | À savoir reconstruire                                                                                                                                                                                 |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bank                       | `Bank.proto` des deux côtés, `mvn compile` génère `Bank` et `BankServiceGrpc` dans `org.xproce.stubs`.                                                                                                |
| Customer                   | `mvn validate package` génère `CustomerServiceGrpc` et `CustomerServiceOuterClass`. Injecter `CustomerRepository` et `CustomerMapper` dans la classe `@GrpcService` et activer la configuration gRPC. |
| Customer · lecture         | `getAllCustomers` reçoit un message vide, transforme les entités via `fromCustomer`, puis `addAllCustomers` produit une réponse avec un champ `repeated`.                                             |
| Customer · autres méthodes | `getCustomerById` recherche puis convertit le résultat et `saveCustomer` convertit la requête en entité avant sauvegarde.                                                                             |
| Media                      | Le parent Maven regroupe `proto`, `mediaserver`, `mediaclient`. Les deux derniers dépendent de `proto` pour partager le contrat généré.                                                               |
| Media · parcours           | `POST /addVideo` → `VideoController` → `VideoServiceClient` → stub bloquant `uploadVideo` → serveur → `Video` Protobuf → mapper → `VideoDto`.                                                         |

### Communication entre services Media

- **Rôles dans l’échange gRPC**
  - Côté serveur Media, `grpc.server.port=9090` et `@GrpcService` exposent le service à tester avec BloomRPC en important le contrat.
  - Côté client, `@GrpcClient("mediaserver")` correspond à `grpc.client.mediaserver.address=static://localhost:9090` et `grpc.client.mediaserver.negotiationType=plaintext` pour le test local en clair.
- `getCreator`, `getVideo` et `getCreatorVideos` complètent le service, ce dernier retournant un seul `VideoStream` contenant une liste.

## 5. Filtres de Bloom · C04

Le filtre de Burton Bloom (1970) teste l’appartenance avec peu de mémoire sans conserver les objets eux-mêmes.

1. Initialiser $m$ bits à zéro et choisir $k$ fonctions de hachage déterministes bien réparties.
2. Pour insérer $x$, mettre à 1 toutes les positions $h_i(x)$ comprises entre 0 et $m-1$.
3. Pour interroger $x$, recalculer les mêmes positions en temps $O(k)$ au pire.
4. Un seul zéro prouve l’absence dans l’ensemble inséré, tandis que tous les bits à 1 indiquent une présence possible.

**Exemple calculé.** A touche {1, 4} et B touche {4, 6}, donc C qui touche {1, 6} donne un faux positif et D qui touche {2, 4} est absent.

### Risques et usages

- Effacer le bit 4 pour retirer A ferait perdre B, d’où l’absence de suppression directe dans le filtre classique.
- La garantie sans faux négatifs suppose des insertions complètes, les mêmes hachages et aucune suppression incorrecte.
- Pour un pseudo, une clé de base ou une adresse web, écarter les absences certaines puis vérifier les candidats avec la source exacte.
- Dans Spark, construire le filtre sur les identifiants des clients VIP, le diffuser et préfiltrer les commandes avant redistribution (_shuffle_) puis jointure exacte.

### Dimensionnement

Pour $n$ identifiants distincts et une probabilité cible $p$ exprimée entre 0 et 1, sous hypothèse de hachages uniformes et indépendants,

$$
p_{\mathrm{FP}}\approx(1-e^{-kn/m})^k,\qquad
m=\left\lceil\frac{-n\ln p}{(\ln 2)^2}\right\rceil,\qquad
k\approx\frac{m}{n}\ln 2.
$$

#### Application numérique

- Arrondir $k$ à un entier positif et convertir les bits en octets en divisant par 8 avec arrondi supérieur pour un tableau compact.
- Pour 1 000 identifiants à 1 %, prendre 9 586 bits, soit 1 199 octets compacts, et 7 hachages.
- Augmenter $m$ réduit les collisions, augmenter $n$ à taille fixe sature le filtre et trop de hachages remplissent trop vite le tableau.
- Le `boolean[]` pédagogique ne garantit pas le stockage compact à un bit par case.
- Le TP combine deux hachages par `Math.floorMod(h1 + (long) i * h2, m)` avec `h2` non nul pour obtenir des indices valides même si le hachage est négatif.

### Variantes

| Besoin         | Mécanisme                                                                                                                      | Coût ou risque                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| Counting Bloom | Remplacer chaque bit par un compteur, incrémenter à l’ajout et décrémenter pour une occurrence réellement insérée              | Plus de mémoire, débordement ou retrait injustifié pouvant fausser les réponses                |
| Scalable Bloom | Ajouter à saturation un filtre plus grand avec un budget d’erreur plus strict, interroger les couches jusqu’au premier positif | Plusieurs consultations, absence seulement si toutes les couches répondent non                 |
| Cuckoo         | Stocker une empreinte courte dans l’un de deux compartiments candidats et rechercher dans les deux                             | Collision possible, insertion difficile à forte occupation, suppression d’une empreinte connue |

#### Taux d’erreur et limites

- Pour des couches indépendantes, $p_{\rm total}=1-\prod_i(1-p_i)$, soit 2,98 % pour 1 % et 2 %.
- Cuckoo calcule le second compartiment par `i2 = i1 XOR hash(empreinte)` où XOR désigne le ou exclusif.
- Si les deux sont pleins, déplacer une empreinte vers son autre compartiment jusqu’à trouver une place ou atteindre la limite de déplacements.
- Dans C04 p. 40, `5E` remplace `77` dans le compartiment 0 et `77` rejoint `0 XOR 3 = 3` sans connaître la clé initiale.
- **Point à vérifier avec l’enseignant.** C04 p. 38 affiche une approximation Cuckoo $8nf/m$ qui peut dépasser 1 et croît avec la longueur de l’empreinte, donc ne pas l’utiliser telle quelle comme probabilité.

## 6. Déduplication de données d’apprentissage · TP 04

**Décision métier.** Accepter la première apparition de chaque `record_id` normalisé et écarter uniquement les répétitions confirmées.

- Définir une identité stable avant hachage et appliquer les mêmes règles de normalisation à l’insertion et à la recherche.
- Comparer `incoming.csv` et `expected-results.csv` ligne par ligne en conservant l’ordre, puisque deux lignes de même identifiant peuvent avoir des décisions différentes.
- `python generate_dataset.py --preset sample` crée huit lignes dont les 4ᵉ et 7ᵉ répètent `r002` et `r001`.
- `python generate_dataset.py --unique 90000 --duplicates 10000 --seed 42` reproduit la configuration complète dans `data/`.

| Test Bloom          | Lecture exacte `contains` | Suite                                                  |
| ------------------- | ------------------------- | ------------------------------------------------------ |
| Absent              | Évitée                    | Tenter l’insertion atomique                            |
| Possible et présent | Oui                       | Compter un doublon et rejeter                          |
| Possible et absent  | Oui                       | Compter un faux positif et tenter l’insertion atomique |

### Concurrence et reprise après panne

- `addIfAbsent(id)` arbitre en dernier ressort, car deux travailleurs peuvent observer simultanément une absence.
- Seul le gagnant ajoute l’identifiant au filtre et accepte la ligne.
- Rejeter tous les positifs supprimerait de vrais exemples nouveaux et pourrait biaiser l’apprentissage.
- Utiliser un stockage exact durable partagé et reconstruire le filtre depuis celui-ci au démarrage avec `rebuildFilterFromExactStore()`.
- Le `ConcurrentHashMap.newKeySet()` local ne persiste pas au redémarrage et le filtre pédagogique est prévu pour un seul thread.

### Lire les résultats et refaire les calculs

Exemple du TP avec 90 000 nouveaux identifiants, 10 000 répétitions, 862 700 positions, 7 hachages et 50 µs par lecture simulée.

| Indicateur                  | Stockage exact seul |      Avec Bloom |
| --------------------------- | ------------------: | --------------: |
| Acceptés / doublons         |     90 000 / 10 000 | 90 000 / 10 000 |
| Lectures exactes            |             100 000 |          10 157 |
| Lectures évitées            |                   0 |          89 843 |
| Durée indicative du support |            5 300 ms |          700 ms |

- En exécution séquentielle cohérente, lectures = doublons + faux positifs, donc 10 157 − 10 000 = 157 faux positifs.
- Taux observé pendant le remplissage = 157 / 90 000 ≈ 0,174 %, inférieur à la cible finale de 1 % car le filtre commence vide.
- Pour mesurer le taux de faux positifs (FPR, _False Positive Rate_) à charge fixe, préremplir, tester 10 000 identifiants certainement absents sans les insérer et diviser les positifs par 10 000.
- Le gain brut simulé sur les lectures vaut 89 843 × 50 µs ≈ 4,49 s avant coût du filtre.
- Avec des lectures gratuites, beaucoup de doublons ou une insertion atomique seule suffisante, le gain peut disparaître.

**Protocole MLOps** (_Machine Learning Operations_)

1. Comparer `processBaseline` et `process` sur le même flux avec des états neufs et vérifier les décisions avant les temps.
2. Partir de $(m,k,n)=(1000,3,100)$ et modifier séparément $m$ à 2 000, $k$ à 5 ou $n$ à 300.
3. Répéter en variant le délai de lecture et la proportion de doublons, puis relever durée, mémoire, FPR et lectures évitées.
4. Versionner données ou empreinte de contrôle, graine, ordre et paramètres, exporter les métriques en CSV ou JSON et éviter les données sensibles dans les journaux.
5. Automatiser tests et mesures en intégration continue, avec MLflow pour le suivi et Docker pour la reproductibilité si nécessaire.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
