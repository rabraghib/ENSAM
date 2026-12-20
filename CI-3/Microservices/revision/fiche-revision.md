# Architecture microservices · Fiche de révision

- **Périmètre retenu** — C01, C02, travaux dirigés (TD) LivrEat et travaux pratiques (TP) 1 à 5 pour le questionnaire à choix multiples (QCM).

## 1. Choisir une architecture

- L’architecture décrit les composants, leurs responsabilités, leurs échanges, leur déploiement et leur dimensionnement.

| Modèle                                                              | Organisation                                                                             | Arbitrage                                                                                                                                                |
| ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Monolithe                                                           | Une unité de déploiement, éventuellement modulaire, appels locaux                        | Simple à tester et à livrer au départ. Une modification impose de redéployer l’ensemble.                                                                 |
| Architecture orientée services (SOA, Service-Oriented Architecture) | Services réutilisables derrière des contrats standardisés                                | Abstraction et remplacement facilités. Un bus d’intégration central qui concentre les règles peut recréer du couplage.                                   |
| Microservices                                                       | Capacités métier autonomes, données privées, contrats réseau, cycles de vie indépendants | Déploiement ciblé, technologies adaptées et isolation des pannes possibles au prix de la latence, des pannes partielles et de l’exploitation distribuée. |

### Responsabilités et dimensionnement

- **Responsabilité unique** — Une raison métier de changer peut réunir plusieurs opérations et toutes les couches techniques.
- **Équipe produit** — Une petite équipe pluridisciplinaire suit la capacité sur tout son cycle de vie.
- **Échelle verticale** — Augmenter les ressources d’une instance.
- **Échelle horizontale** — Multiplier les instances et répartir les requêtes.
- Un monolithe peut aussi être répliqué, mais chaque copie embarque toutes les fonctions.
- Pour un besoin simple et des frontières incertaines, commencer par un monolithe modulaire.
- Chez Netflix, la migration progressive visait notamment à dimensionner et livrer séparément streaming, paiement et recommandations.

## 2. Passer du besoin aux services

| Étape itérative | Travail et livrable                                                                                                                                                   |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Comprendre   | Lister acteurs, objectifs, contraintes de charge, confidentialité et disponibilité.                                                                                   |
| 2. Explorer     | En atelier d’Event Storming, construire une chronologie des faits métier et de leurs alternatives.                                                                    |
| 3. Délimiter    | Cartographier les contextes délimités (_bounded contexts_) selon le vocabulaire, les règles et les équipes.                                                           |
| 4. Définir      | Pour chaque service candidat, préciser responsabilité, données, interface de programmation (API, Application Programming Interface), événements publiés et consommés. |
| 5. Relier       | Choisir pour chaque échange une réponse immédiate ou une réaction différée et préciser le comportement en cas de panne.                                               |
| 6. Valider      | Tester un changement courant, vérifier la cohésion, la propriété des données, les tests et le déploiement autonome.                                                   |

### Légende du TD LivrEat et modélisation métier

- **Acteur** — Personne qui demande une action.
- **Commande** — Action demandée, formulée à l’infinitif.
- **Événement** — Fait accompli, formulé au passé.
- **Point à clarifier** — Règle ou information à préciser.
- **Exemple** — Acteur « client » → commande « valider le panier » → événement « commande validée ».
  - Les couleurs de cette légende sont libres.

### Concepts complémentaires de l’atelier

- **Agrégat** — Objets à modifier ensemble pour rester cohérents.
- **Politique** — Règle de réaction « quand… alors… ».
- **Système externe** — Prestataire hors du périmètre, par exemple la banque.

### Frontières et couplage

- **Sens du mot commande**
  - Dans Commande, une commande porte des lignes et un montant.
  - Dans Livraison, elle désigne surtout une référence et une destination.
- Traduire entre modèles et garder un seul propriétaire par donnée, avec base ou schéma isolé.
  - Les autres passent par un contrat ou maintiennent une copie alimentée par événements.
- **Investissement** — Développer le cœur différenciant, simplifier le support spécifique et réutiliser une solution pour le générique.
- Un contexte est une frontière de sens.
  - Sa mise en œuvre peut rester un module ou devenir un service.
- Conserver le plus grand ensemble cohérent.
  - Des services limités à la lecture et l’écriture de tables, des déploiements solidaires ou plus de trois appels synchrones en chaîne sont des signaux à examiner.
- **Monolithe distribué** — Des processus distincts partagent leurs tables ou changent toujours ensemble, cumulant couplage et coût du réseau.

### LivrEat · proposition de découpage du TD

| Propriétaire candidat | Données et décisions                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------ |
| Catalogue             | Restaurants, menus, prix courants, disponibilité et recherche                                    |
| Commande              | Panier d’un seul restaurant, lignes au prix retenu, état de commande                             |
| Paiement              | Autorisation, débit et remboursement auprès du prestataire externe                               |
| Préparation           | Acceptation ou refus du restaurant, préparation et disponibilité du repas                        |
| Livraison             | Course, affectation, position sensible du livreur et remise au client                            |
| Suivi et Avis         | Suivi projette états et positions avec accès restreint. Avis conserve les notes après livraison. |

### Scénario de commande et compensation

1. Commande validée → paiement autorisé → commande acceptée par le restaurant.
2. Proposer rapidement la course dès l’acceptation pour respecter la contrainte de délai, même si le scénario nominal place la recherche après préparation.
3. Repas prêt et course acceptée → retrait → livraison → débit → avis possible.
4. En cas de refus, annuler, avertir le client, libérer l’autorisation ou rembourser si le débit a déjà eu lieu.

- Entre 19 h et 21 h, la charge ×10 justifie de dimensionner Recherche et Suivi séparément si nécessaire.
- Une panne d’Avis doit laisser commande et livraison fonctionner.
- Les trois équipes peuvent chacune gérer plusieurs capacités.

## 3. Faire fonctionner le système distribué

| Problème                       | Mécanisme                                                                                                                                                                                                                      |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Trop d’adresses pour le client | Passerelle API pour routage, jeton, chiffrement, cache, agrégation et limitation du débit. Garder les remises et le parcours de commande dans les services.                                                                    |
| Instances éphémères            | Registre des instances disponibles. Côté client, l’appelant consulte le registre et choisit. Côté serveur, un nom stable masque le répartiteur.                                                                                |
| Plusieurs répliques            | Un proxy inversé comme Nginx ou Traefik expose le réseau interne et équilibre la charge.                                                                                                                                       |
| Identité et droits             | OpenID Connect (OIDC) sur OAuth 2.0 pour l’identité, vérification du jeton à l’entrée, autorisations locales dans chaque service. Le jeton JWT (JSON Web Token, JSON signifiant JavaScript Object Notation) peut être propagé. |
| Identité des services          | Transport Layer Security mutuel (mTLS) pour authentifier les deux extrémités.                                                                                                                                                  |
| Environnements différents      | Configuration externalisée par environnement, centralisable et versionnée. Secrets en coffre avec rotation et traçabilité.                                                                                                     |
| Isolation et déploiement       | Une machine virtuelle embarque son système invité. Un conteneur partage le noyau hôte, généralement plus léger et rapide à lancer.                                                                                             |
| Exploitation                   | Docker Compose décrit dépendances, réseau et ports. Vérifier que la base est prête. Kubernetes gère répliques, redémarrages et déploiements.                                                                                   |
| Livraison reproductible        | Intégration et livraison continues (CI/CD) par service, infrastructure décrite en code, tests unitaires, d’API et de bout en bout.                                                                                             |

### Modes de communication

- **Modes de communication**
  - **Synchrone** — L’appelant attend la réponse pour continuer.
    - Exemples du cours — REST (Representational State Transfer) et SOAP (Simple Object Access Protocol).
  - **Asynchrone** — Un courtier transmet les événements aux abonnés qui réagissent à leur rythme.
    - Les projections peuvent être temporairement en retard.
    - AMQP (Advanced Message Queuing Protocol) permet notamment la publication et l’abonnement.
- **Mises à jour en direct** — WebSocket est bidirectionnel, tandis que Server-Sent Events (SSE) diffuse du serveur vers le client.

## 4. Contrat web et Catalogue · TP 1

- **REST** (_Representational State Transfer_) est un style d’architecture défini par Roy Fielding en 2000.
- Sur HTTP (_Hypertext Transfer Protocol_), chaque requête contient son contexte, les ressources exposent une interface uniforme et des intermédiaires ou caches peuvent intervenir.

- **Structure d’un échange HTTP**
  - Une requête contient méthode, identifiant de ressource (URI, Uniform Resource Identifier), en-têtes et corps éventuel.
  - La réponse indique statut, en-têtes et corps éventuel.
- **Ressource et représentation**
  - L’URI identifie la ressource.
  - Le document JSON (_JavaScript Object Notation_) en est une représentation.
- Préférer des noms pluriels, par exemple `/api/v1/restaurants/1/dishes/2`, et des filtres comme `?city=Rabat`.
- **Négociation des formats HTTP**
  - `Accept` décrit le format souhaité en réponse.
  - `Content-Type` décrit le corps envoyé.
  - Format de réponse impossible → 406, type reçu non pris en charge → 415.

### Propriétés des méthodes HTTP

| Méthode | Effet demandé              | Sûre | Idempotente par définition | Succès du TP            |
| ------- | -------------------------- | ---- | -------------------------- | ----------------------- |
| GET     | Lire                       | Oui  | Oui                        | 200                     |
| POST    | Créer dans une collection  | Non  | Non                        | 201 et en-tête Location |
| PUT     | Remplacer à une URI connue | Non  | Oui                        | 200                     |
| PATCH   | Modifier partiellement     | Non  | Non garantie               | Selon contrat           |
| DELETE  | Supprimer                  | Non  | Oui                        | 204 sans corps          |

- **Propriétés des méthodes HTTP**
  - **Sûre** signifie qu’aucune modification métier n’est demandée.
  - **Idempotente** signifie que répéter la même demande conserve l’effet attendu, même si un second DELETE répond 404.
- Pour rejouer un POST dont la réponse a été perdue, réutiliser la même `Idempotency-Key` et retrouver la commande déjà créée côté serveur.
- **Statuts** — 2xx succès, 3xx redirection ou réutilisation du cache (301, 304), 4xx erreur côté client (400 saisie, 404 absence, 409 conflit), 5xx erreur serveur (500 interne, 503 indisponibilité).
- **Problem Details** (RFC 9457) — `application/problem+json`, champs usuels `type`, `title`, `status`, `detail`, `instance` et extension `errors` par champ.
- Versionner une rupture par chemin, en-tête `API-Version` ou type de média.
  - Un ajout facultatif convient aux lecteurs tolérants, un renommage exige une migration.

### Spring Boot 4 · Java 21, Maven

- **Mécanismes Spring Boot**
  - Les starters regroupent des dépendances compatibles.
  - L’auto-configuration utilise les bibliothèques présentes et le serveur Tomcat embarqué permet `java -jar service.jar`.
- `webmvc` remplace le nom historique `web`, `validation` contrôle les entrées, `data-jpa` assure la persistance relationnelle, `actuator` expose la santé et `test` fournit les outils de test.
- Autres familles du cours — Quarkus et Micronaut pour un démarrage rapide, Vert.x pour le non-bloquant, Javalin pour la simplicité.
- Spring instancie les composants (_beans_) et injecte leurs dépendances par constructeur, ce qui permet de substituer un faux dépôt en test.

| Parcours                                       | Responsabilité                                                                                                                                                |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tomcat → DispatcherServlet                     | Recevoir puis choisir la méthode selon le verbe et le chemin                                                                                                  |
| `@RestController`                              | `@RequestMapping` fixe le préfixe, `@GetMapping` ou `@PostMapping` précise la route                                                                           |
| Entrées                                        | `@PathVariable` pour l’identifiant, `@RequestParam` pour le filtre, `@Valid @RequestBody` pour convertir et valider le corps                                  |
| Objet de transfert (DTO, Data Transfer Object) | Records de requête et de réponse distincts du modèle interne, conversion par `from`                                                                           |
| `@Service` → `@Repository`                     | Appliquer les règles puis accéder aux données. Dans le TP, `ConcurrentHashMap` et séquence `AtomicLong` en mémoire, perdues au redémarrage.                   |
| Retour                                         | Jackson sérialise la réponse. `ResponseEntity.created(uri)` prépare 201 et Location. `@RestControllerAdvice` et `@ExceptionHandler` centralisent les erreurs. |

### Tests du Catalogue

- **Test** — `curl -i http://localhost:8081/api/v1/restaurants/1/dishes` affiche aussi les en-têtes.

- Nom `@NotBlank`, prix `BigDecimal` avec `@NotNull @Positive`, disponibilité `Boolean @NotNull` qui accepte `false`.
- Prix négatif → 400.
- Restaurant inexistant ou plat d’un autre restaurant → 404.
- Restaurant existant sans plat → 200 avec liste vide.

## 5. Valider une commande · TP 2

`POST /api/v1/orders` sur Commande (8082) → un GET par ligne vers Catalogue (8081) via `RestClient`.

- **Construction et utilisation du client**
  - `@Configuration` et `@Bean` construisent le client.
  - `@Value` injecte l’adresse et les délais.
  - `get().uri(...).retrieve().body(...)` convertit la réponse dans un DTO local.
- Le client fournit `dishId` et `quantity`.
  - Retirer `unitPrice` de la requête et conserver le prix obtenu du Catalogue dans la ligne.
- **Total des plats** = somme des quantités × prix unitaires respectifs.
  - Deux tajines à 75 DH et un couscous à 95 DH donnent **245 DH**, même si le client tente d’imposer 1 DH.

| Résultat du Catalogue                                          | Traitement dans Commande                            | Réponse au client          |
| -------------------------------------------------------------- | --------------------------------------------------- | -------------------------- |
| 200 et disponible pour chaque ligne                            | Enregistrer au prix vérifié                         | 201                        |
| 404 → `HttpClientErrorException.NotFound`                      | `Optional.empty()` puis `InvalidOrderLineException` | 422                        |
| 200 avec `available=false`                                     | Même refus métier                                   | 422                        |
| Connexion refusée ou délai dépassé → `ResourceAccessException` | `CatalogueUnavailableException` avec cause          | 503 après échec des essais |
| 5xx → `HttpServerErrorException`                               | Même panne technique                                | 503                        |

### Délais et reprises transitoires

- Le délai de connexion (1 s) borne l’établissement du lien, celui de lecture (2 s) borne l’attente de la réponse.
- Spring Framework 7 — `@EnableResilientMethods` puis `@Retryable(includes=CatalogueUnavailableException.class, maxRetries=2, delay=200, multiplier=2, jitter=50)`.
- Trois lectures expirées coûtent environ **3 × 2 + 0,2 + 0,4 = 6,6 s** pour une ligne.
  - L’aléa de ±50 ms par pause désynchronise les clients.
- Le proxy intercepte l’appel depuis un autre bean.
  - Un appel interne direct ou une méthode privée échappe à cette interception.
- Réserver les reprises aux pannes transitoires et opérations rejouables.
  - Une panne durable multiplie le trafic et l’attente.

### Décider si une commande peut aboutir

```mermaid
flowchart TD
    A[Commande] --> B{Catalogue}
    B -->|Plat indisponible| C[422]
    B -->|Panne après reprises| D[503]
    B -->|Prix validé| E{Estimation de livraison}
    E -->|Réponse valide| F[201 avec estimation]
    E -->|Erreur ou circuit ouvert| G[201 sans estimation]
```

## 6. Publier et consommer avec Kafka · TP 3

- **Courtier** — Serveur qui conserve les messages.
- **Topic** — Flux nommé divisé en partitions ordonnées.
- **Offset** — Position d’un message à l’intérieur de sa partition.

### Parcours d’un événement

1. Lancer `docker compose up -d`.
   - Vérifier `docker compose ps`.
   - Courtier local sur 9092, topic `commandes.creees` à une partition.
2. Après enregistrement, publier `OrderCreatedEvent` avec `KafkaTemplate.send(topic, clé, event)`.
   - Une publication anticipée pourrait annoncer une commande jamais enregistrée.
3. Utiliser `orderId` converti en chaîne comme clé de partitionnement.
   - L’ordre est local à une partition.
   - `messageId` identifie l’événement pour la déduplication.
4. Sérialiser la clé avec `StringSerializer`, la valeur avec `JacksonJsonSerializer` sans en-tête de classe Java.
   - Le contrat porte sur les noms, types et sens des champs JSON.
5. `whenComplete` journalise partition et offset ou erreur et identifiant.
   - Enregistrer puis publier laisse un risque de panne entre les deux opérations.
6. `@KafkaListener` lit le topic avec un modèle local.
   - Notification, Fidélité et Livraison ont chacun leur groupe et leurs positions de lecture.

### Répartition et déduplication

- **Groupes de consommateurs**
  - **Groupes distincts** — Chaque groupe lit le flux.
    - Un groupe arrêté rattrape les messages conservés depuis son dernier offset validé.
    - Un nouveau groupe du TP lit depuis le début.
  - **Même groupe** — Les consommateurs se répartissent les partitions.
    - Avec une seule partition, un seul lecteur actif à la fois.
- **Au moins une fois** — Si le consommateur tombe après le crédit et avant la validation de l’offset, le même message peut revenir.
- **Fidélité** — `total.intValue()` donne les points entiers à raison de 1 point par DH.
  - Ignorer un `messageId` déjà traité.
  - En base, enregistrer cet identifiant unique et le crédit dans la même transaction.
- **Traitement des échecs**
  - Un ensemble en mémoire disparaît au redémarrage.
  - Isoler les messages durablement en échec dans une file dédiée pour analyse.
- Pour relire le flux, utiliser `docker exec -it kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server localhost:9092 --topic commandes.creees --from-beginning`.

## 7. Livraison en Python · TP 4

- Python 3.10+ — `python -m venv .venv`, activer l’environnement, `pip install -r requirements.txt`, puis `uvicorn app.main:app --port 8083 --reload`.
- `GET /health` vérifie le service et `/docs` expose la documentation interactive.
- **Validation des entrées**
  - Pydantic et `CamelModel` relient `delivery_address` à `deliveryAddress` et `item_count` à `itemCount`.
  - Imposer `Field(min_length=5)` et `Field(ge=1)`.
  - Les champs supplémentaires sont ignorés dans le TP.

### Estimation synchrone facultative

`POST /api/v1/estimations` → 200 avec `estimatedMinutes` et `deliveryFee` validés par `response_model`.

- **Durée** = 10 + 2 × somme des quantités + trajet en minutes.
- **Trajet** selon la fin de l’adresse — Rabat 15, Salé 20, Casablanca 35, autre ville 25.
- **Frais** selon le trajet seul — 10 DH jusqu’à 20 minutes incluses, sinon 15 DH.
- Exemple du contrat — 3 articles à Rabat → 10 + 6 + 15 = **31 min et 10 DH**.
- **Erreurs de validation**
  - FastAPI répond 422 pour une entrée invalide.
  - Si Commande construit mal l’appel, diagnostiquer l’intégration sans imputer automatiquement la faute au client final.
- **Délais et repli**
  - Connexion 500 ms, lecture 1 s.
  - Sur `RestClientException`, journaliser et renvoyer `Optional.empty()`.
  - Commande répond **201** avec deux champs d’estimation nuls.

### Planification asynchrone

- Activer `KAFKA_ENABLED` et le groupe `livraison-group`.
  - Lire avec `model_validate_json`, signaler un message illisible et poursuivre.
- Rendre `delivery_address: str | None = None` compatible avec l’historique sans adresse, trajet par défaut de 25 min.
- **Planification et consultation**
  - Ignorer les doublons, planifier, puis marquer le message traité.
  - `GET /api/v1/livraisons/{order_id}` renvoie la course ou 404 si elle manque encore.

## 8. Qualité, administration et diagnostic · TP 5

### Contrats et configuration

- Springdoc génère `/v3/api-docs` et `/swagger-ui.html`.
  - Décrire l’opération avec `@Operation` et ses réponses 201, 400, 422 et 503 avec `@ApiResponse`.
- Une documentation générée suit le code, y compris une rupture.
  - Définir OpenAPI avant le code aide deux équipes à travailler en parallèle.
- **Contrat consommateur** — Commande écrit `contrats/estimation-v1.json`, vérifie ses records en Java et Livraison rejoue la requête avec `python -m pytest` en comparant statut et corps exact.
- **Évolution du contrat**
  - Renommer `estimatedMinutes` en `etaMinutes` casse le contrat.
  - Introduire le nouveau format en parallèle, migrer les consommateurs puis retirer l’ancien.
  - Même un ajout peut faire échouer un test d’égalité stricte.
- Intercepter `RequestValidationError` dans FastAPI pour uniformiser le corps Problem Details tout en conservant 422.
- **Paramétrage des services**
  - Dans `application.properties`, `livreat.livraison.base-url=${LIVRAISON_URL:http://localhost:8083}` utilise la valeur locale par défaut.
  - Même principe pour `CATALOGUE_URL` et `KAFKA_BOOTSTRAP_SERVERS`.
- Actuator — `/actuator/health/liveness` indique s’il faut redémarrer, `/actuator/health/readiness` si l’instance peut recevoir du trafic.
  - Une estimation facultative en panne peut laisser Commande UP.
- Restreindre les détails de santé et les routes d’administration comme `PUT /admin/latence/{ms}` en production.

### Disjoncteur Resilience4j autour de Livraison

| État      | Décision du TP                                                                                                     |
| --------- | ------------------------------------------------------------------------------------------------------------------ |
| CLOSED    | `executeSupplier` laisse passer et compte les échecs. Fenêtre de 4, minimum 4 appels, ouverture dès 50 % d’échecs. |
| OPEN      | Rejet immédiat par `CallNotPermittedException`, sans appel distant. Après 10 s, le prochain appel sert de test.    |
| HALF_OPEN | Un seul essai. Succès → fermé, échec → ouvert pour 10 s.                                                           |

### Exemple de fenêtre du disjoncteur

- Trois échecs initiaux → CLOSED, car le minimum de quatre appels manque.
- Succès, échec, succès, échec → 2/4 = 50 %, donc OPEN.
- Cinquième demande immédiate → estimation absente et commande créée sans appel à Livraison.

- Laisser remonter l’échec au disjoncteur avant de le convertir en estimation absente.
- Compter les replis sur erreur distante et sur rejet local.
- Réessayer systématiquement une estimation facultative lente ajouterait de la charge.

### Diagnostic en cinq gestes

1. **Quantifier** dans Grafana (3000) avec débit, erreurs, p95 et replis.
   - Le p95 est la durée sous laquelle se situent environ 95 % des requêtes.
   - La moyenne peut masquer une minorité lente.
2. **Localiser** dans Prometheus (9090), qui collecte toutes les 5 s `/actuator/prometheus` (Micrometer) et `/metrics` (FastAPI).
   - `up=0` indique un échec de collecte.
3. **Suivre** une trace dans Jaeger (16686).
   - Un _span_ mesure une opération.
   - Les spans d’une même requête partagent un identifiant de trace.
4. **Confirmer** dans les journaux structurés grâce à cet identifiant, puis distinguer expiration, connexion refusée et circuit ouvert.
5. **Corriger et vérifier** le retour des estimations, la fermeture du circuit et la baisse du taux de replis.

| Panne simulée        | Avant ouverture du circuit                  | Indice utile                                        |
| -------------------- | ------------------------------------------- | --------------------------------------------------- |
| Livraison à 900 ms   | 201 lent avec estimation                    | Long span, pas de repli attendu                     |
| Livraison à 1 500 ms | 201 après environ 1 s sans estimation       | Expirations puis réponses rapides en circuit ouvert |
| Livraison arrêtée    | 201 sans estimation, refus souvent immédiat | Collecte en échec et erreur de connexion            |

### Exemple de diagnostic de la panne à 900 ms

1. Grafana montre une hausse du p95 alors que les commandes réussissent.
2. Le circuit reste fermé et les estimations arrivent.
3. Jaeger attribue presque toute la latence à Livraison.
4. Vérifier dans les journaux de la même trace le succès avant le délai maximal de 1 s.
5. Réduire la latence et vérifier le p95, car une alerte limitée aux erreurs manquerait cette panne.

### Mesures et propagation des traces

- **Types de métriques**
  - **Compteur** — Incrémenter `livreat.orders.created` après sauvegarde, exposé en `livreat_orders_created_total`.
    - `livreat.estimation.fallback` compte les replis.
  - **Jauge** — `livreat.livraison.circuit.open` vaut 1 en état ouvert et 0 sinon.
  - **Histogramme** — Les classes de durée permettent d’estimer le p95.
- **Traçage distribué**
  - **OpenTelemetry** — Brancher `ObservationRegistry` sur le RestClient manuel et instrumenter FastAPI pour propager `traceparent`.
  - Sans propagation, les traces se séparent.
  - Export des traces sur `http://localhost:4318/v1/traces`.
  - Échantillonnage à 1,0 dans le TP contre 0,1 par défaut dans le cours pour limiter le coût.
- **Kafka** — Activer `spring.kafka.template.observation-enabled=true`, extraire le contexte des en-têtes et créer un span autour du traitement Python.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
