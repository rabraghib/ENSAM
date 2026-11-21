# Guide approfondi des méthodes agiles

**ENSAM Casablanca · IAGI 3 · Scrum Guide 2020**

SmartCampus doit permettre aux étudiants de trouver une salle libre, de la réserver et de gérer leurs réservations. Que faut-il livrer en premier ? Comment savoir si deux semaines suffisent ? Que faire si deux étudiants choisissent le même créneau ? Le guide suit ce projet depuis le choix de l’approche jusqu’au backlog, aux Sprints, à la livraison et à l’exploration d’un modèle de prédiction. Chaque chapitre relie les notions du cours à une décision concrète.

Pour réviser une définition ou une formule en quelques secondes, utiliser la [fiche de révision](FICHE-DE-REVISION.md). Pour apprendre, lire les chapitres 1 à 8 dans l’ordre, puis refaire le cas des deux Sprints et les exercices.

| Chapitre                                                           | Ce que tu sauras faire                                                            |
| ------------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| [1. Fondements de l’agilité](#1-fondements-de-lagilité)            | Choisir une approche à partir de l’incertitude et du coût du feedback tardif.     |
| [2. Scrum en pratique](#2-scrum-en-pratique)                       | Conduire un Sprint, associer acteurs, événements et artefacts, traiter l’imprévu. |
| [3. Personnes et équipes](#3-personnes-et-équipes)                 | Favoriser l’autogestion, accompagner un conflit et faire circuler le feedback.    |
| [4. Du besoin au Product Backlog](#4-du-besoin-au-product-backlog) | Transformer une idée en stories, critères, estimations et ordre de réalisation.   |
| [5. Pilotage et amélioration](#5-pilotage-et-amélioration)         | Prévoir une release, lire des graphiques et conduire une rétrospective.           |
| [6. Lean et Kanban](#6-lean-et-kanban)                             | Rendre un flux mesurable, reconnaître un goulot et agir sur les délais.           |
| [7. Pratiques d’ingénierie](#7-pratiques-dingénierie)              | Vérifier un comportement de la story jusqu’à la production.                       |
| [8. Échelle, IA et outils](#8-échelle-ia-et-outils)                | Organiser plusieurs équipes et conduire une expérimentation ML.                   |
| [9. SmartCampus dans Jira](#9-smartcampus-dans-jira)               | Refaire les TP et expliquer chaque réglage à partir du travail de l’équipe.       |
| [10. Entraînement et évaluation](#10-entraînement-et-évaluation)   | Résoudre des cas et préparer le mini-projet.                                      |

## 1. Fondements de l’agilité

### Pourquoi la planification initiale a des limites

Un logiciel se copie à faible coût. L’essentiel du travail est de comprendre le problème, concevoir une solution et la faire évoluer. Le logiciel est **immatériel** (l’état réel se voit surtout à l’exécution), **changeant** (les besoins évoluent), **complexe** (les composants interagissent) et **créatif** (chaque produit exige des choix de conception). Une équipe peut terminer tous ses écrans et découvrir ensuite que la source officielle des disponibilités ne permet pas de savoir en temps réel si une salle est libre.

La **complexité essentielle** vient des règles du problème. Par exemple, certains amphithéâtres sont réservables uniquement par des enseignants et une maintenance peut suspendre une réservation. La **complexité accidentelle** vient des outils et de la mise en œuvre. Par exemple, préparer à la main trois environnements différents crée des écarts évitables. L’automatisation réduit le second problème. Il faut des conversations, des exemples et des essais avec le métier pour clarifier le premier. Détecter tard une règle mal comprise impose de modifier le code, les tests, les données et parfois la documentation déjà livrée.

### Choisir un cycle de développement

Le **SDLC** (*Software Development Life Cycle*) couvre besoins, conception, construction, vérification, déploiement et maintenance. Le modèle de cycle de vie indique quand traiter ces activités et quand obtenir du retour.

| Approche                    | Comment elle fonctionne                                                                                                                                                                                          | Quand elle convient                                                                                         |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **Cascade**                 | Chaque phase s’achève avant la suivante. Les livrables intermédiaires permettent les validations. L’utilisation du produit intégré arrive tard, avec un risque d’effet tunnel.                                   | Besoins stables, technologie connue, changements rares et livrables bien définis.                           |
| **Cycle en V**              | Définir les vérifications dès la conception. Par exemple, relier les besoins aux tests d’acceptation, l’architecture aux tests d’intégration et les composants aux tests unitaires.                              | Traçabilité et vérification formelle importantes, par exemple dans des systèmes critiques.                  |
| **Itératif et incrémental** | Un incrément ajoute une capacité utilisable. Une itération permet de revenir sur l’existant après un retour. Chaque boucle peut combiner les deux.                                                               | Besoins ou moyens techniques incertains, possibilités de livrer par petites tranches et d’observer l’usage. |
| **Hybride**                 | Conserver les preuves et jalons formels nécessaires, puis organiser des itérations au sein de ces contraintes. La spirale de Boehm illustre une progression par boucles orientées vers la réduction des risques. | Une partie du travail est encadrée, une autre exige de l’exploration.                                       |

**Exemple.** Livrer d’abord la recherche de salles, puis la réservation, ajoute deux incréments si chaque capacité est utilisable. Affiner ensuite les filtres après avoir observé les étudiants est itératif. Dans la planification adaptative du cours, l’équipe garde une capacité et une cadence relativement stables et ajuste le périmètre au fil de l’apprentissage. Cette stabilité aide à prévoir le coût et le délai. La qualité nécessaire pour livrer reste une contrainte.

### Diagnostiquer la complexité avant de décider

La **matrice de Stacey** examine le degré d’accord sur les exigences et la certitude sur la technologie. Les catégories de décision vues avec Stacey et **Cynefin** donnent des réponses pratiques.

- **Simple.** Pour publier chaque semaine un export déjà défini, appliquer une procédure puis vérifier son résultat.
- **Compliqué.** Pour migrer des données entre deux formats connus, faire analyser les correspondances et les cas limites par des spécialistes.
- **Complexe.** Pour savoir quels créneaux les étudiants veulent réserver, sonder avec une petite version, observer l’usage et adapter.
- **Chaotique.** Si une panne empêche toute réservation pendant les examens, agir d’abord pour rétablir un service acceptable, puis analyser l’incident.

Un processus **défini** s’appuie sur des étapes suffisamment prévisibles pour reproduire un résultat. L’**empirisme** s’appuie sur ce qui est observé. **Transparence** signifie que tout le monde voit le même état. **Inspection** signifie l’examiner à temps pour détecter un écart. **Adaptation** signifie modifier le produit ou la manière de travailler à partir de ce constat. Comme un thermostat, l’équipe observe la température réelle, la compare à la cible et ajuste. Sur SmartCampus, elle observe le taux de réservations en ligne, recherche ce qui empêche les usagers de terminer, puis change les règles ou l’interface.

### Lire le Manifeste dans les décisions du projet

Le **Manifeste agile de 2001**, signé par 17 praticiens, accorde une priorité aux éléments de gauche. Ceux de droite apportent aussi de la valeur.

| Priorité                     | Également utile           | Application sur SmartCampus                                                                                  |
| ---------------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Individus et interactions    | Processus et outils       | Discuter d’un conflit de réservation avec le service logistique et consigner sa décision dans Jira.          |
| Logiciel opérationnel        | Documentation exhaustive  | Faire essayer une réservation réelle et documenter le comportement nécessaire à l’usage et à la maintenance. |
| Collaboration avec le client | Négociation contractuelle | Revoir le périmètre avec les étudiants et le service logistique après une démonstration utilisable.          |
| Adaptation au changement     | Suivi d’un plan           | Réordonner la release si une nouvelle contrainte de sécurité rend la connexion prioritaire.                  |

| Principe                                                      | Traduction dans le travail quotidien                                                           |
| ------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| 1. Livrer tôt et régulièrement de la valeur                   | Mettre le parcours essentiel à disposition dès qu’il fonctionne.                               |
| 2. Accueillir les changements                                 | Intégrer une règle tardive au backlog et en examiner le coût et l’ordre.                       |
| 3. Livrer fréquemment                                         | Préférer des cycles courts et obtenir des retours utilisables.                                 |
| 4. Faire travailler métier et technique ensemble              | Faire clarifier le quota de réservation par la logistique pendant la conception.               |
| 5. Soutenir les personnes motivées                            | Donner à l’équipe accès aux utilisateurs, aux systèmes d’essai et aux décisions métier.        |
| 6. Favoriser la conversation directe                          | Résoudre une ambiguïté dans un échange rapide et conserver l’accord utile.                     |
| 7. Mesurer l’avancement par le logiciel opérationnel          | Vérifier qu’un étudiant peut réserver et retrouver la réservation.                             |
| 8. Tenir un rythme soutenable                                 | Planifier selon la disponibilité réelle de l’équipe.                                           |
| 9. Entretenir l’excellence technique                          | Automatiser la vérification des créneaux et simplifier le code à mesure qu’il évolue.          |
| 10. Cultiver la simplicité                                    | Reporter le tableau prédictif tant que la réservation de base reste incertaine.                |
| 11. Laisser émerger la conception des équipes auto-organisées | Donner aux personnes qui réalisent le produit la latitude de concevoir une solution cohérente. |
| 12. Réfléchir et s’adapter régulièrement                      | Essayer un changement pendant un Sprint et examiner son effet au suivant.                      |

**Valeur d’une livraison précoce.** Dans l’exercice du TD 1, les gains mensuels des quatre fonctionnalités sont 40, 25, 15 et 10 kMAD. Si tout sort au mois 12, chacune rapporte pendant six mois jusqu’au mois 18, soit `(40 + 25 + 15 + 10) × 6 = 540 kMAD`. Si elles sortent aux mois 3, 6, 9 et 12, leur gain cumulé devient `40 × 15 + 25 × 12 + 15 × 9 + 10 × 6 = 1 095 kMAD`. L’écart vient du temps passé en production. Le calcul suppose que chaque fonctionnalité produit son gain prévu dès sa sortie et que ses coûts propres de mise en service sont écartés. Réexaminer ces hypothèses si les fonctionnalités dépendent fortement les unes des autres.

**Panorama.** Scrum organise l’inspection et l’adaptation autour d’un produit. XP apporte des pratiques d’ingénierie telles que TDD et binôme. Lean regarde toute la chaîne de valeur. Kanban gère le flux. DSDM traite notamment des contraintes de temps et de MoSCoW. FDD structure le développement autour des fonctionnalités métier. Crystal adapte le processus à la taille et à la criticité. Plusieurs de ces approches peuvent coexister. L’« oignon agile » place les outils et les pratiques au-dessus des principes, des valeurs et de l’état d’esprit. Un Daily apporte de la valeur quand il mène à des adaptations. Le tenir chaque matin fournit seulement l’occasion de le faire.

Source du chapitre. [Pourquoi l’agilité](docs/E-Learning/01-chapitre-1-pourquoi-agilite.html)

## 2. Scrum en pratique

### La Scrum Team et ses décisions

Scrum est un cadre léger pour traiter un problème complexe par cycles courts. Il organise l’empirisme et s’appuie sur la pensée Lean pour favoriser l’essentiel. Une **Scrum Team** est autogérée, pluridisciplinaire et généralement composée de **dix personnes ou moins**, avec un Product Goal à la fois. Une même équipe réunit les compétences pour comprendre, construire, vérifier, livrer et faire évoluer le produit. Ses valeurs sont **courage, focus, ouverture, respect et engagement**. Par exemple, le courage aide à signaler une erreur de prévision, l’ouverture à partager la preuve et le focus à ramener le groupe à l’objectif.

| Responsabilité         | Ce qu’elle décide ou garantit                                                                                                                                                                | Exemple fil rouge                                                                                             |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| **Product Owner (PO)** | Maximise la valeur. Énonce le Product Goal et rend le Product Backlog visible, compris et ordonné. Le PO peut faire réaliser une partie de ces activités et garde la responsabilité.         | Prioriser la disponibilité et la réservation avant la prédiction d’affluence.                                 |
| **Developers**         | Estiment, sélectionnent et planifient le travail du Sprint, maintiennent la qualité en suivant la DoD et adaptent leur plan. Le terme englobe toutes les compétences qui créent l’Increment. | Estimer le travail nécessaire à une réservation fiable, puis choisir comment organiser les tests et la revue. |
| **Scrum Master (SM)**  | Aide à établir Scrum et améliore l’efficacité de l’équipe. Accompagne l’autogestion et fait lever les obstacles. Aide aussi le PO et l’organisation à soutenir le travail empirique.         | Aider à résoudre l’attente répétée d’un accès de test auprès de la DSI.                                       |

La Scrum Team porte collectivement la création d’un Increment utile à chaque Sprint. Si elle devient trop grande, plusieurs équipes peuvent se former autour du même produit en partageant Product Goal, Product Backlog, Product Owner et DoD. Scrum Guide 2020 parle de trois responsabilités dans une seule équipe. Il explicite les engagements des artefacts, le « pourquoi » du Planning et la liberté de format du Daily.

### Du Product Goal à la livraison

```mermaid
flowchart TD
    PG["Product Goal · état futur recherché"] --> PB["Product Backlog · travail ordonné"]
    PB --> PL["Sprint Planning · pourquoi, quoi, comment"]
    PL --> SB["Sprint Backlog · objectif, éléments, plan"]
    SB --> TR["Travail et Daily Scrum · inspecter et adapter le plan"]
    TR --> IN["Increment utilisable · conforme à la DoD"]
    IN --> LI["Livraison possible dès que l’Increment est utilisable"]
    IN --> RV["Sprint Review · retour sur le résultat et la suite"]
    RV --> PB
    RV --> RE["Sprint Retrospective · améliorer la façon de travailler"]
    RE --> PL
```

La lecture du diagramme suit un Sprint classique. Le travail et l’affinage peuvent se poursuivre en parallèle. Les retours reçus pendant le Sprint peuvent déjà influencer le Product Backlog. La Review précède la Retrospective, qui clôt le Sprint.

| Événement                | Ce qu’on inspecte ou décide                                                                                                                                                                                   | Participants et durée                                                                                                                                                       |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sprint**               | Contient les autres événements. Rend possible l’inspection fréquente et la création d’un Increment utilisable. Un nouveau Sprint suit immédiatement le précédent.                                             | Scrum Team, durée fixe d’un mois ou moins.                                                                                                                                  |
| **Sprint Planning**      | Pourquoi ce Sprint a de la valeur, quoi sélectionner et comment livrer. Le Sprint Goal est finalisé avant la fin. Les Developers construisent leur plan à partir des éléments sélectionnés et de la capacité. | Scrum Team, invités possibles. Maximum **8 h** pour un Sprint d’un mois.                                                                                                    |
| **Daily Scrum**          | Progression vers le Sprint Goal et plan des prochains jours. Les Developers choisissent leur format, par exemple parcourir le tableau à partir de « Terminé ».                                                | Developers, **15 min** chaque jour ouvré, même heure et même lieu. PO et SM y participent comme Developers s’ils travaillent activement sur les éléments du Sprint Backlog. |
| **Sprint Review**        | Résultat du Sprint, progrès vers le Product Goal et changements de contexte. Les participants collaborent sur ce qui vient ensuite et peuvent adapter le Product Backlog.                                     | Scrum Team et parties prenantes clés. Maximum **4 h** pour un Sprint d’un mois.                                                                                             |
| **Sprint Retrospective** | Personnes, interactions, processus, outils et DoD. Choisir les améliorations les plus utiles pour la qualité et l’efficacité.                                                                                 | Scrum Team. Maximum **3 h** pour un Sprint d’un mois.                                                                                                                       |

Pour deux semaines, le cours donne comme repères d’usage **4 h / 2 h / 1 h 30** pour Planning, Review et Retrospective. Le Daily reste à 15 minutes. Le **refinement** est une activité continue de clarification, découpage et estimation. Une équipe peut l’organiser par ateliers, réunions courtes ou conversations quand un sujet l’exige.

### Ce que chaque artefact permet de vérifier

| Artefact et engagement                   | Question à laquelle ils répondent                                                                                                                         | Exemple SmartCampus                                                                                                                                     |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Product Backlog → Product Goal**       | Quel état futur recherche-t-on et quel travail peut y contribuer ? La liste est ordonnée, évolutive et comprend aussi corrections, dette et explorations. | 80 % des réservations en ligne, sans intervention du service logistique, d’ici juin 2027.                                                               |
| **Sprint Backlog → Sprint Goal**         | Pourquoi ce Sprint compte-t-il, quels éléments sont sélectionnés et comment les Developers comptent-ils les réaliser ?                                    | Permettre à un étudiant de se connecter puis de réserver une salle libre. Le plan contient la connexion, la consultation et la création de réservation. |
| **Increment → Definition of Done (DoD)** | Quel résultat utilisable avons-nous et quel niveau de qualité permet de le considérer terminé ?                                                           | La réservation fonctionne avec l’authentification et les règles existantes, les tests et la revue de code sont validés.                                 |

Le **Product Goal** sert de cible à la planification. L’équipe l’atteint ou l’abandonne avant d’en poursuivre un autre. Le **Sprint Goal** tient en une formulation cohérente du résultat. « Terminer US1 à US6 » décrit du volume. « Un étudiant peut réserver une salle libre avec son compte ENSAM » permet de juger l’effet du Sprint et d’adapter le détail du travail.

La **DoD** est un standard de qualité partagé. Exemple d’équipe Java avec PR approuvée, tests JUnit qui passent, CI verte, analyse statique sans défaut bloquant, documentation à jour, critères d’acceptation vérifiés et déploiement en recette. Un exemple de seuil de couverture du cours est 80 % sur le code modifié. Une norme organisationnelle existante fixe un minimum. La DoD peut évoluer de **Now** (pratiques systématiques) vers **Next** (améliorations proches), puis **Future** (travail nécessitant un investissement). Les **critères d’acceptation** décrivent le comportement d’une story précise. Une **Definition of Ready**, facultative, aide à vérifier qu’un élément est assez compris et petit pour être sélectionné.

### Réagir à un incident pendant le Sprint

Supposons qu’au jour 4 la DSI signale un retard sur le serveur d’identité. Au Daily, les Developers montrent le blocage, conviennent d’un échange court après la réunion et mettent à jour le Sprint Backlog. Le Scrum Master aide à obtenir un accès ou une décision. Le PO et les Developers peuvent renégocier le périmètre, par exemple reporter un filtre secondaire tout en préservant l’objectif de réservation et la qualité. Si l’objectif devient obsolète, **seul le PO peut annuler le Sprint**.

Au jour 8, un Increment qui respecte la DoD et fonctionne avec ce qui existe déjà peut être livré. Plusieurs Increments peuvent être créés pendant le Sprint. À la Review, l’équipe fait essayer le parcours et discute des suites. Une story dont les tests échouent retourne au Product Backlog. L’équipe peut évoquer le blocage et ses conséquences lors de la discussion de suivi. Cette story compte zéro dans la vélocité et reste en dehors de l’Increment.

Source du chapitre. [Framework Scrum](docs/E-Learning/02-chapitre-2-framework-scrum.html)

## 3. Personnes et équipes

### Rendre l’autogestion possible

L’autogestion donne à l’équipe les décisions de réalisation. Le PO clarifie les priorités et l’objectif produit. Les Developers sélectionnent le travail du Sprint à partir de sa capacité et décident comment l’organiser. Le management établit les contraintes organisationnelles et donne accès aux moyens. Pour chaque domaine, un niveau de délégation explicite aide à savoir qui décide. Le modèle d’Appelo va de **dire → vendre → consulter → s’accorder → conseiller → s’enquérir → déléguer**. Par exemple, l’équipe peut décider de ses conventions de tests tout en consultant l’architecture pour un changement affectant d’autres produits.

Une **équipe feature** possède les compétences pour réaliser une fonctionnalité de bout en bout. Avec des **équipes composant**, une réservation peut attendre successivement l’équipe de l’interface, celle de l’API et celle des données. Observer le nombre de transferts et les attentes aide à choisir l’organisation. Les profils en **T** gardent une spécialité approfondie et peuvent prêter main-forte sur des activités voisines. Un testeur qui aide à spécifier les règles avec le PO réduit des allers-retours futurs.

### Intervenir selon le problème

Le **leadership au service** cherche à faire croître l’autonomie et la capacité du groupe. Le Scrum Master peut changer de posture dans le même Sprint.

| Posture                 | Intervention typique                                                                                        |
| ----------------------- | ----------------------------------------------------------------------------------------------------------- |
| **Leader au service**   | Obtenir du temps et un accès aux utilisateurs pour que l’équipe puisse décider avec des faits.              |
| **Facilitateur**        | Faire parler chaque personne pendant un débat sur les critères d’acceptation, puis faire formuler l’accord. |
| **Coach**               | Demander à l’équipe ce qui lui permettrait de relire une PR au bout d’une journée.                          |
| **Enseignant**          | Expliquer la différence entre Sprint Goal et Sprint Backlog à une nouvelle équipe.                          |
| **Mentor**              | Partager une expérience de découpage d’une story trop large.                                                |
| **Leveur d’obstacles**  | Aider à résoudre l’absence d’un environnement de test ou d’une décision.                                    |
| **Agent du changement** | Travailler à la suppression d’une file de validation systématique dans l’organisation.                      |
| **Manager du cadre**    | Aider à maintenir les conditions d’un événement productif et des règles de travail visibles.                |

La motivation intrinsèque du modèle de **Pink** se nourrit d’**autonomie** (avoir la main sur la réalisation), de **maîtrise** (développer ses compétences) et de **sens** (voir à qui le travail sert). À l’inverse, le coût de reprise de contexte augmente avec le multitâche. L’illustration de Weinberg estime une perte de 40 % avec trois projets simultanés. C’est un ordre de grandeur pédagogique. Pour diagnostiquer l’équipe, observer ses interruptions, ses files et le temps réellement écoulé.

### Donner un feedback et traiter un conflit

La **sécurité psychologique** permet de signaler une erreur, de poser une question ou de contredire un collègue sans craindre l’humiliation. Elle aide l’équipe à faire remonter tôt un problème. Les **accords de travail** en donnent une traduction observable, par exemple annoncer un blocage dès qu’il menace l’objectif, donner la priorité aux petites PR à relire ou demander un avis de pair avant un changement risqué. Les revoir en rétrospective.

1. Décrire la **situation** et le **comportement observable**. « Hier, le ticket est passé en revue alors que les critères de conflit n’étaient pas renseignés. »
2. Expliquer son **impact**. « Il a fallu demander au métier ce que nous devions tester et la PR a attendu un jour. »
3. Formuler une **demande**. « Peux-tu ajouter les critères à la story avant de demander une revue ? »

Tuckman décrit **formation, tension, normalisation, performance et dissolution**. En tension, aider le groupe à traiter les désaccords et à élaborer des règles communes. Lencioni relie **manque de confiance, peur du conflit, manque d’engagement, évitement de la responsabilité et inattention aux résultats collectifs**. Speed Leas décrit une escalade du **problème à résoudre** au **désaccord**, puis à la **compétition**, à la **croisade** et à la **guerre totale**. Les premiers désaccords peuvent être productifs. À partir de la compétition, faciliter un retour aux faits et envisager une médiation. Thomas-Kilmann donne cinq modes de réponse (compétition, collaboration, compromis, évitement, accommodation).

**Cas type.** Toutes les personnes rendent compte au manager pendant un Daily de 35 minutes. **Constat**. Le format détourne du Sprint Goal et dépasse la timebox de 15 minutes. **Règle**. Les Developers utilisent le Daily pour inspecter leur progression vers le Sprint Goal et ajuster leur plan. **Action**. Les Developers animent eux-mêmes le point, commencent par les cartes bloquées ou proches de « Terminé » et déplacent les discussions détaillées après le Daily.

Source du chapitre. [Personnes et équipes agiles](docs/E-Learning/03-chapitre-3-personnes-equipes-agiles.html)

## 4. Du besoin au Product Backlog

### Formuler la valeur à rechercher

La **vision** indique pour qui existe le produit, quel problème il résout et quel bénéfice il procure. Exemple d’*elevator pitch*. SmartCampus est un service de réservation pour les étudiants et le personnel de l’ENSAM qui perdent du temps à chercher des salles et des équipements. Il affiche les disponibilités et confirme les réservations au même endroit. Le **Product Goal** donne une cible à atteindre dans cette direction. Pour mesurer « 80 % des réservations en ligne », définir l’ensemble des réservations comptées, la période et la façon de rapprocher les données du service logistique. Le Product Goal guide la sélection des hypothèses à tester.

L’**expression des besoins** utilise l’observation, les entretiens et les ateliers avec les parties prenantes. Les **personas** représentent des profils d’usage différents. Un étudiant cherche un créneau libre pour son groupe. Un enseignant peut vouloir réserver chaque mardi. La logistique doit bloquer une salle en travaux. L’administration souhaite mesurer l’occupation. Entendre plusieurs besoins aide à trouver les règles qui se recoupent et les exceptions qui nécessitent une décision.

Une **release** est un lot de produit mis à disposition. Le **MVP** est la plus petite version qui permet de vérifier une hypothèse de valeur dans les conditions voulues. Transformer « les étudiants réserveront en ligne » en expérience. **Construire** un parcours sur quelques salles, **mesurer** l’utilisation et le besoin de revenir vers la logistique, **apprendre** à partir des abandons et des entretiens. Persévérer si le résultat soutient l’hypothèse, ou pivoter vers une autre solution si les observations l’exigent.

### Découper un parcours utilisable

Un **PBI** (*Product Backlog Item*) est tout élément du Product Backlog. Un **thème** rassemble des besoins liés. Un **epic** est généralement trop grand pour un Sprint et se découpe. Une **feature** regroupe des comportements cohérents. Une **story** décrit un besoin testable du point de vue d’un utilisateur. Une **tâche** peut décrire un travail technique ou autonome et une **sous-tâche** détaille le travail d’un élément parent. Un **spike** est une exploration à durée limitée, avec une question et un résultat attendus, par exemple « en un jour, vérifier si l’annuaire permet de connecter les étudiants de test ».

Le **Story Mapping** ordonne les activités de gauche à droite selon le parcours et les stories de haut en bas selon la priorité. Une tranche horizontale représente une release qui traverse les activités essentielles.

| Tranche            | Accéder                 | Trouver                | Réserver                              | Suivre                         |
| ------------------ | ----------------------- | ---------------------- | ------------------------------------- | ------------------------------ |
| **MVP**            | Se connecter avec ENSAM | Voir les salles libres | Réserver et traiter le conflit        | Consulter et annuler           |
| **Suite possible** | Compléter le profil     | Filtrer par équipement | Proposer des réservations récurrentes | Rappels et historique détaillé |

Pour réaliser le MVP, découper en **tranches verticales**. Une story « afficher les salles libres » inclut le minimum d’interface, de données et de logique pour que l’étudiant l’utilise. « Construire la table des salles » peut être une sous-tâche de réalisation. La story terminée est le point où le métier peut vérifier la valeur. **SPIDR** aide à réduire une story par étude (*Spike*), scénario (*Paths*), canal (*Interfaces*), sous-ensemble de données (*Data*) ou règle métier (*Rules*). On peut commencer par le Web et les salles de TP, couvrir la réservation simple et étendre ensuite aux quotas ou à d’autres équipements.

### Rédiger puis tester une story

**Formule.** « En tant qu’étudiant, je veux réserver une salle libre pour un créneau afin d’avoir un lieu de travail assuré. » Le rôle indique l’utilisateur, l’action indique la capacité et le bénéfice explique pourquoi la réaliser.

Les **3 C** sont **carte** (titre ou récit court), **conversation** (clarification du besoin) et **confirmation** (conditions vérifiables). Pour vérifier **INVEST**, se demander si la story est **indépendante** autant que possible, **négociable**, porteuse de **valeur**, **estimable**, **petite** (*Small*) et **testable**. « Mettre en place MySQL » décrit un moyen. « Voir les salles libres pour un créneau afin de trouver où travailler » donne un résultat observable. Une dépendance métier réelle, comme la connexion avant la réservation, doit rester visible.

Les critères d’acceptation se formulent en conditions métier. **Soit** décrit le contexte, **Quand** l’événement et **Alors** le résultat. Tester au moins le cas normal et un échec ou une limite importante.

```gherkin
# language: fr
Fonctionnalité: Réserver une salle

  Scénario: Le créneau est encore libre
    Soit un étudiant connecté et la salle TP-12 libre de 14 h à 15 h
    Quand l’étudiant confirme la réservation de TP-12 de 14 h à 15 h
    Alors la réservation apparaît dans la liste de ses réservations
    Et le créneau est indisponible pour les autres étudiants

  Scénario: Un autre étudiant a réservé le créneau
    Soit un créneau de TP-12 affiché libre qui vient d’être réservé
    Quand l’étudiant confirme la réservation de ce créneau
    Alors un message « Créneau indisponible » apparaît
    Et la réservation existante est conservée sans créer de doublon
```

Le **refinement** est un travail continu du PO et des Developers. Clarifier la question métier, ajouter le cas limite, vérifier les dépendances, réduire la taille si nécessaire, estimer puis ordonner. Un Product Backlog **DEEP** est **détaillé au niveau approprié, estimé, émergent et priorisé**. Le haut contient du travail suffisamment compris pour les prochains Sprints. On affine le reste à mesure qu’il devient pertinent.

### Estimer en relatif

Les **story points** combinent effort, complexité et incertitude. L’équipe choisit une référence. Si « voir les salles libres » vaut 3 points, elle se demande combien représente la connexion par rapport à cette story connue. Les cartes de Fibonacci modifiées (1, 2, 3, 5, 8, 13, 20…) rendent l’échelle moins fine pour les gros éléments incertains. Une taille élevée appelle souvent un découpage. Les points sont propres à une équipe et à ses références.

**Planning Poker.** Le PO décrit la connexion ENSAM. Les Developers votent en secret puis révèlent ensemble **3, 3, 8, 13**. Le 3 supposait un accès déjà disponible. Le 13 inclut la recherche du protocole et l’attente de la DSI. Après clarification, les votes **5, 5, 5, 8** conduisent à une estimation commune de **5**, avec une dépendance documentée. La moyenne initiale de 6,75 aurait masqué les deux hypothèses. La carte « ? » peut conduire à une clarification ou un spike.

Le **T-shirt sizing** (XS à XL) convient à une première approximation d’epics. L’**Affinity Estimation** regroupe les sujets de tailles proches. En **Magic Estimation**, l’équipe place et déplace en silence les éléments sur l’échelle, puis discute des cas qui bougent. Une approche **#NoEstimates** cherche des éléments suffisamment petits et comparables, puis prévoit à partir du débit observé.

### Prioriser et expliquer l’ordre

| Technique           | Question posée                                                              | Utilisation                                                                                                                                                                                                                                                |
| ------------------- | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MoSCoW**          | Qu’est-ce qui fait partie de cette release ?                                | **Must** indispensable, **Should** important avec contournement, **Could** souhaitable s’il reste de la capacité, **Won’t have this time** hors de cette release. DSDM donne un repère d’environ 60 % maximum de l’effort en Must pour garder de la marge. |
| **Valeur / effort** | Quels sujets livrent vite une valeur forte ?                                | Placer chaque élément sur deux axes, rechercher les gains rapides et décomposer les gros sujets.                                                                                                                                                           |
| **WSJF**            | Combien coûte l’attente par unité de taille ?                               | Estimer les composantes du coût du retard sur des échelles relatives comparables. Diviser leur somme par la taille et examiner les scores décroissants.                                                                                                    |
| **Kano**            | Comment la présence ou l’absence de la fonction affecte la satisfaction ?   | Classer les fonctions en besoins de base, facteurs de performance ou facteurs d’enchantement. Les attentes évoluent avec le temps.                                                                                                                         |
| **Buy a Feature**   | Quelles fonctions les parties prenantes choisissent avec un budget limité ? | Donner un prix relatif aux sujets et un budget fictif. Observer les arbitrages et négociations, puis discuter des raisons.                                                                                                                                 |

**Calcul WSJF.** `Coût du retard = valeur métier + criticité temporelle + réduction du risque ou opportunité`. `WSJF = coût du retard ÷ taille`.

| Candidat             | Valeur | Criticité | Risque ou opportunité | Taille |           WSJF |
| -------------------- | -----: | --------: | --------------------: | -----: | -------------: |
| Réservation en ligne |      8 |         8 |                     5 |      8 | 21 ÷ 8 = 2,625 |
| Confirmation e-mail  |      5 |         3 |                     2 |      2 |     10 ÷ 2 = 5 |

La confirmation a le score le plus haut. Elle dépend toutefois d’une réservation existante. Si aucune démonstration utile de la confirmation n’est possible sans réservation, le PO place la réservation avant l’e-mail et explique la dépendance. De même, deux stories Must peuvent avoir des rangs différents, et une story Should prête peut aider à atteindre l’objectif avant un Must encore bloqué. **MoSCoW qualifie le périmètre. Le rang exprime une séquence de réalisation.**

Source du chapitre. [Le Product Backlog](docs/E-Learning/04-chapitre-4-product-backlog.html)

## 5. Pilotage et amélioration

### Passer de la disponibilité à une prévision

La **capacité** décrit les jours-personnes que l’équipe peut consacrer au prochain Sprint. La **vélocité** décrit les points terminés dans un Sprint passé, selon la DoD. Pour ajuster une prévision, comparer la capacité future à la capacité dans laquelle la vélocité a été observée.

**Cas du TD 3.** Une équipe de cinq Developers termine habituellement 20 points avec 50 jours-personnes. Au prochain Sprint, il y a un jour férié sur dix, une absence supplémentaire de deux jours et une personne disponible à mi-temps sur les neuf jours restants. La capacité vaut `5 × 9 − 2 − 4,5 = 38,5 jours-personnes`. Le rendement empirique vaut `20 ÷ 50 = 0,4 point par jour-personne` pour cette équipe. La prévision ajustée vaut `38,5 × 0,4 = 15,4 points`, soit environ 15. Les Developers peuvent expliquer au PO pourquoi 22 points seraient risqués et choisir le minimum cohérent avec l’objectif. Si les observations passées incluaient déjà les réunions habituelles, leur coût est déjà reflété dans le rendement. Pour construire un planning en heures de travail effectif, il faut réserver ces heures séparément.

| Décision                                           | Formule et résultat                                                                                                                                                                                                                    |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Périmètre fixe. Combien de Sprints ?**           | Avec 120 points restants et des vélocités comparables entre 18 et 22, calculer `⌈120 ÷ 22⌉ = 6` et `⌈120 ÷ 18⌉ = 7`. Arrondir au Sprint supérieur. À deux semaines par Sprint, prévoir 12 à 14 semaines.                               |
| **Date fixe. Quel périmètre ?**                    | À six Sprints de l’échéance, `6 × 18 = 108` et `6 × 22 = 132` points. Préparer un périmètre cohérent autour du niveau prudent et identifier des options à ajouter.                                                                     |
| **Un seul Sprint d’historique. Comment décider ?** | Traiter son résultat comme un signal initial. Utiliser la capacité et le jugement des Developers, puis réviser avec plusieurs Sprints comparables. Le cours recommande au moins trois observations avant de s’appuyer sur la vélocité. |

Le **cône d’incertitude** illustre des estimations très larges au départ (le cours donne un ordre de grandeur d’un facteur quatre). La fourchette se révise quand l’équipe voit le travail terminé, les nouvelles contraintes et l’évolution du backlog. La **loi de Goodhart** explique pourquoi transformer la vélocité en cible de performance pousse à gonfler les points. Les repères d’estimation varient aussi entre équipes. Employer la vélocité pour décider et discuter d’un écart dans son contexte.

### Distinguer burndown, burnup et tableau

Le **tableau Scrum** donne une vue des éléments et des blocages. Le **burndown** montre le travail restant. Le **burnup** montre séparément le travail terminé cumulé et le périmètre total. Une même situation peut demander les trois vues.

| Observation                                          | Hypothèses et vérification                                                                                          | Décision possible                                                           |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Le burndown reste plat plusieurs jours               | Chercher des stories volumineuses, une file de revue ou des tests reportés. Inspecter les cartes et leurs blocages. | Réduire le travail simultané et faire terminer une tranche de bout en bout. |
| Le burndown remonte                                  | Vérifier les entrées et les réestimations. Comparer la courbe du périmètre dans le burnup.                          | Renégocier le périmètre avec le PO en protégeant le Sprint Goal.            |
| Le burndown tombe brusquement à la fin               | Examiner qui termine le travail et quand les tests sont faits.                                                      | Tester plus tôt et découper pour terminer régulièrement.                    |
| Le burnup « terminé » monte et la portée monte aussi | Le produit avance et de nouvelles exigences s’ajoutent.                                                             | Réexaminer la date et ce qui doit entrer dans la release.                   |

**Calcul du TD 3.** Le burndown commence à 40 points. Sept points entrent et huit restent à la fin. Avec ces seuls mouvements, les points terminés valent `40 + 7 − 8 = 39`. Contrôler le résultat en additionnant les points des éléments conformes à la DoD. Une story de 8 points terminée à 90 % contribue pour **0**. L’équipe inspecte sa cause, remet l’élément au Product Backlog et peut réestimer le travail restant selon sa pratique.

### Améliorer le système de travail

La **Review** aide à ajuster le produit et la prévision. La **Retrospective** aide à ajuster le système de travail. Exemple de rétrospective après une file de PR.

1. **Ouvrir.** Rappeler que chacun peut parler à partir de ce qu’il a observé.
2. **Collecter.** Reconstituer les dates de demande, de première revue et de fusion. Recueillir les ressentis et les incidents.
3. **Comprendre.** Demander pourquoi les PR attendent. L’équipe découvre que chaque personne démarre un nouveau ticket et que les PR sont grosses. Les **5 pourquoi** cherchent une cause sur laquelle agir. Un diagramme d’**Ishikawa** permet d’explorer plusieurs causes en parallèle.
4. **Décider.** Choisir une à trois actions **SMART** (spécifiques, mesurables, atteignables, réalistes et bornées dans le temps). Exemple « Pendant le prochain Sprint, examiner les revues ouvertes en premier à chaque Daily et relever le délai médian entre la demande et le premier retour. Salma apportera les mesures à la prochaine rétrospective. »
5. **Clore et suivre.** Donner un responsable et un emplacement visible aux actions, éventuellement dans le Sprint Backlog suivant, puis vérifier leur effet lors de la prochaine rétrospective.

Choisir un format d’atelier adapté. **Start / Stop / Continue** convient à une première rétrospective. **Starfish** ajoute ce qu’il faut faire davantage ou moins souvent. **Sailboat** représente l’objectif (île), les forces (vent), les freins (ancres) et les risques (rochers). **4L** recueille *Liked, Learned, Lacked, Longed for* et facilite une discussion sur l’apprentissage.

La **dette technique** désigne le coût futur de conception, de code, de tests, de documentation ou d’infrastructure qui ralentit aujourd’hui les changements. Le modèle de **Fowler** croise **délibérée / involontaire** et **prudente / imprudente**. Un raccourci connu accompagné d’un suivi peut être délibéré et prudent. Refaire trois semaines plus tard une conception que l’équipe comprend mieux peut révéler une dette involontaire et prudente. Inscrire la dette au backlog et prioriser les zones qui changent souvent, où ses intérêts sont payés à répétition. Stabiliser avec des tests, refactorer par petites étapes et ajuster la DoD pour prévenir les répétitions. Le **Zombie Scrum** se reconnaît lorsque les rituels tournent, alors que la valeur livrée, le retour utilisateur, l’amélioration et l’autogestion s’affaiblissent.

Source du chapitre. [Pilotage et amélioration continue](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

## 6. Lean et Kanban

### Voir le travail depuis la demande jusqu’à la livraison

Le **Lean** part de la valeur pour le client et de la chaîne de valeur que traverse une demande. Le système Toyota illustre le **juste-à-temps** (produire selon le besoin) et le **jidoka** (s’arrêter au défaut). Les cinq principes du Lean Thinking sont **définir la valeur, identifier la chaîne de valeur, fluidifier, tirer par la demande et rechercher la perfection**. Le **kaizen** est l’amélioration continue par petits pas.

Trois familles de problèmes se renforcent. **Muda** désigne le gaspillage, **mura** l’irrégularité et **muri** la surcharge. En logiciel, les sept gaspillages sont travail partiellement réalisé, fonctionnalités superflues, réapprentissage ou processus inutiles, transferts, attentes, changements de contexte et défauts. Les auteurs Poppendieck préconisent d’éliminer les gaspillages, intégrer la qualité, créer de la connaissance, différer les décisions jusqu’au dernier moment responsable, livrer vite, respecter les personnes et optimiser l’ensemble.

**Exemple.** Un ticket traverse analyse, réalisation, revue et test. Il demande 3,5 jours de travail actif et arrive au bout de 10 jours. Son efficience de flux vaut `3,5 ÷ 10 × 100 = 35 %`. Une cartographie sépare 3,5 jours actifs et 6,5 jours d’attente. Si la plus longue attente est avant les tests, commencer par vérifier pourquoi. Un deuxième développeur en amont peut finir ses tâches locales plus vite et produire davantage de travail en attente sans raccourcir le délai global.

### Passer du tableau à un système tiré

En **flux poussé**, l’amont envoie du travail même si l’aval est plein. En **flux tiré**, une étape aval prend une carte quand elle a une place. Une **limite de WIP** rend cette capacité explicite. Une étape pleine invite à aider en aval, traiter un blocage, clarifier une politique ou revoir la limite après observation. **Kanban** commence généralement avec le processus existant. Il privilégie les changements évolutifs et le leadership à tous niveaux.

La **Definition of Workflow (DoW)** explicite l’unité de travail, les points de début et de fin, les états, le contrôle du WIP, les politiques de passage et une attente de service (**SLE**). Exemple pour les demandes de support, du début « En cours » à « Terminé » après validation. La file « Prêt » reste visible avant le début.

```text
Demandes → Prêt → En cours [3] → Revue [2] → Test [2] → Terminé
                 début du cycle                       fin du cycle
```

Une carte bloquée reste dans son état et compte dans le WIP lorsqu’elle se trouve dans les bornes. La signaler permet de mesurer l’attente. Une colonne « revue prête » distincte de « revue en cours » peut révéler une file cachée. Les six pratiques sont **visualiser, limiter le WIP, gérer le flux, expliciter les politiques, mettre en œuvre des boucles de feedback et améliorer par expérimentation**.

Les **classes de service** définissent une politique selon le coût du retard. Une **urgence** peut passer devant le reste selon une exception explicite (une seule à la fois, par exemple). Une demande à **date fixe** doit être tirée assez tôt. Le **standard** suit généralement l’ordre convenu. L’**intangible** est traité quand la capacité le permet. Les **cadences** courantes sont le point quotidien sur le flux, le réapprovisionnement, la planification des livraisons, les revues de service et, selon le contexte, d’opérations, de risques et de stratégie. **STATIK** aide à concevoir le système en partant de sa finalité puis des insatisfactions, de la demande, de la capacité, du workflow, des classes et des politiques.

### Mesurer et interpréter

| Mesure                       | Début et fin ou unité                                            | Question à poser                                      |
| ---------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------- |
| **WIP** (*Work In Progress*) | Nombre d’éléments démarrés et encore ouverts.                    | Combien de sujets sont engagés en même temps ?        |
| **Débit** (*throughput*)     | Nombre terminé par jour, semaine ou autre période.               | Combien sortent réellement ?                          |
| **Âge**                      | Début du travail → maintenant, pour un élément ouvert.           | Quelle carte ouverte vieillit et mérite de l’aide ?   |
| **Temps de cycle**           | Début du travail → fin, pour un élément terminé.                 | Combien de temps a passé un élément dans le système ? |
| **Lead time**                | Demande ou engagement → livraison, selon la convention déclarée. | Combien attend l’utilisateur dans ces bornes ?        |

**Loi de Little.** En régime stable et avec des bornes identiques, `WIP moyen = débit moyen × temps de cycle moyen`. Avec 12 éléments en cours et quatre sorties par semaine, le temps de cycle moyen vaut `12 ÷ 4 = 3 semaines`. Pour viser 1,5 semaine à débit constant, le WIP moyen recherché vaut `4 × 1,5 = 6 éléments`. Réduire une limite est une expérience. Observer si le débit est effectivement maintenu et recalculer avec les moyennes.

**Lire un diagramme de flux cumulé (CFD).** Chaque courbe indique combien d’éléments ont franchi une étape. Les écarts verticaux donnent le nombre présent entre deux étapes. Prenons un exemple fictif.

| Semaine | Arrivés | Entrés en réalisation | Entrés en test | Terminés | En test = entrés en test − terminés |
| ------- | ------: | --------------------: | -------------: | -------: | ----------------------------------: |
| 1       |       8 |                     6 |              4 |        3 |                                   1 |
| 2       |      14 |                    11 |              8 |        5 |                                   3 |
| 3       |      20 |                    16 |             13 |        7 |                                   6 |

Dans la fenêtre S1–S3, la pente de « Terminés » vaut `(7 − 3) ÷ 2 = 2 éléments/semaine`. La bande de test passe de 1 à 6 et la file avant réalisation passe de 2 à 4. L’écart horizontal entre deux frontières donne un délai approximatif si la lecture est possible. Ici, les arrivées dépassent les sorties et les files croissent. Commencer par inspecter l’étape de test et la complexité des éléments. Ne pas traiter un WIP de fin de semaine comme une moyenne stable.

**Prévoir en probabilités.** Sur un diagramme de dispersion des temps de cycle, tracer chaque élément terminé par date et durée. Si le 85e percentile vaut sept jours, un **SLE** possible est « 85 % des éléments comparables terminés en sept jours ou moins ». Examiner l’âge des éléments ouverts devant ce repère. Pour une release entière, simuler par **Monte-Carlo**. Tirer une semaine au hasard dans l’historique comparable, ajouter son débit, répéter jusqu’au volume cible, puis recommencer des milliers de fois. À partir des durées obtenues, annoncer une probabilité associée à une date. Un changement majeur de flux ou d’équipe invite à revoir l’historique utilisé.

**Combiner avec Scrum.** Les événements et responsabilités de Scrum continuent d’exister. Le Planning peut s’aider du débit et du SLE. Le Daily examine l’âge et les blocages, la Review partage les prévisions, la Retrospective adapte les politiques et limites. Pour une activité de support aux demandes irrégulières, un flux Kanban peut se suffire à lui-même. **Scrumban** désigne des combinaisons pratiques de cadence et de flux tiré.

Source du chapitre. [Lean et Kanban](docs/E-Learning/06-chapitre-6-lean-kanban.html)

## 7. Pratiques d’ingénierie

### Relier la qualité technique à la cadence

Un Increment utilisable exige que quelqu’un puisse vérifier précisément ce qui a changé. Chaque livraison augmente le nombre de comportements à protéger. Les tests automatisés exécutés souvent rendent ces vérifications reproductibles. Une conception claire rend les changements moins coûteux. **XP** (*eXtreme Programming*) pousse ces pratiques dans le quotidien. Ses valeurs sont communication, simplicité, feedback, courage et respect. Le client aide à clarifier les résultats, le code appartient à l’équipe, le travail est intégré fréquemment et les personnes améliorent le code par petites étapes.

| Niveau ou intention      | Question posée                                            | Exemple pour la réservation                                                                                                                                                                         |
| ------------------------ | --------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Test unitaire**        | Une règle isolée produit-elle la bonne réponse ?          | Vérifier que 14 h–15 h et 14 h 30–15 h 30 se chevauchent. Unitaire, rapide et localisé, avec des outils comme JUnit 5, Mockito ou AssertJ.                                                          |
| **Test d’intégration**   | Les composants ou systèmes collaborent-ils correctement ? | Vérifier que le service et sa base conservent une seule réservation pour le même créneau. Pour un cas réaliste, utiliser une base de test et contrôler l’état final. Spring Test ou Testcontainers. |
| **Test de bout en bout** | Le parcours réel fonctionne-t-il depuis l’interface ?     | Un étudiant se connecte, trouve une salle, confirme, puis voit sa réservation. Selenium ou Playwright.                                                                                              |
| **Test d’acceptation**   | Le comportement satisfait-il le besoin métier ?           | Le scénario Gherkin du créneau déjà pris valide le message affiché et l’absence de doublon. Il peut s’exécuter au niveau intégration ou de bout en bout.                                            |

La **pyramide des tests** compte beaucoup de tests unitaires, moins d’intégration et quelques tests de bout en bout. Les tests à haut niveau coûtent généralement plus cher à maintenir et localisent moins précisément un échec. Le « cornet de glace » désigne une pyramide inversée. Les tests exploratoires manuels complètent la suite pour découvrir des cas imprévus.

### Pratiquer Red, Green, Refactor

Le **TDD** part d’un comportement souhaité et avance par petites modifications.

1. **Red.** Écrire un test et le voir échouer pour la raison attendue. Si aucune remise ne s’applique actuellement, un panier de 101 DH retourne 101 DH et fait échouer l’attente de 90,90 DH.
2. **Green.** Ajouter le minimum de code qui fait réussir le nouveau test, puis exécuter les autres. Tester aussi 100 DH, la frontière exacte, et 99 DH, sous le seuil.
3. **Refactor.** Améliorer les noms ou extraire la politique de remise en gardant les mêmes résultats. Relancer les tests. Un nouveau critère entraîne une nouvelle boucle.

Le tableau ci-dessous reprend les règles du panier. La revue avec le métier peut ensuite préciser la monnaie et les arrondis.

| Règle                         | Exemple attendu                                | Risque détecté                                 |
| ----------------------------- | ---------------------------------------------- | ---------------------------------------------- |
| Panier vide                   | 0 DH                                           | Valeur par défaut incohérente.                 |
| `Σ(prix × quantité)`          | 2 articles à 40 DH et 1 à 15 DH donnent 95 DH. | Oubli de la quantité ou d’une ligne.           |
| 10 % au-delà de 100 DH        | 99 → 99, 100 → 100, 101 → 90,90.               | Remise appliquée au seuil ou mauvais taux.     |
| Quantité strictement positive | Une quantité nulle ou négative est rejetée.    | Panier invalide ou montant diminué par erreur. |

Cet exemple sépare le calcul de sa vérification. Dans un projet Maven configuré pour JUnit Jupiter et les tests paramétrés, placer `Tarification.java` sous `src/main/java`.

```java
final class Tarification {
    static double totalApresRemise(double brut) {
        return brut > 100 ? brut * 0.90 : brut;
    }
}
```

Placer `RemiseTest.java` sous `src/test/java`, puis exécuter `mvn -B verify`.

```java
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

import static org.junit.jupiter.api.Assertions.assertEquals;

class RemiseTest {
    @ParameterizedTest
    @CsvSource({"99, 99", "100, 100", "101, 90.9"})
    void appliqueLaRemiseStrictementAuDelaDuSeuil(double brut, double attendu) {
        assertEquals(attendu, Tarification.totalApresRemise(brut), 0.001);
    }
}
```

Pour observer un cycle Red puis Green, remplacer temporairement `>` par `>=`, lancer les tests et repérer l’échec au seuil, puis rétablir `>`. Pour des montants monétaires réels, employer des centimes entiers ou `BigDecimal` avec une règle d’arrondi explicite. `@Test` déclare un test simple, `@BeforeEach` prépare chaque cas et `assertThrows` vérifie le rejet attendu. La couverture JaCoCo aide à repérer ce qui n’a pas été exécuté. La qualité du test dépend aussi des comportements et des assertions choisis.

### Passer de Gherkin à un comportement exécutable

En **BDD**, le PO, un Developer et une personne qui porte la perspective de test discutent d’exemples concrets. Cette pratique des « trois amis » peut révéler une règle manquante, par exemple ce qui arrive quand le créneau est réservé entre l’affichage et la confirmation. Gherkin consigne la décision. Cucumber relie chaque ligne du scénario à une définition d’étape annotée (`@Soit`, `@Quand`, `@Alors`). L’étape « la réservation existante est conservée » doit vérifier cette réservation dans l’état observé. Vérifier seulement un message à l’écran laisserait passer un doublon. Une fois exécutés régulièrement, les scénarios fournissent une spécification vivante.

**Refactoring.** Améliorer la structure sous la protection des tests. Extraire une méthode nommée quand une fonction réalise plusieurs opérations, extraire une classe quand plusieurs responsabilités sont mêlées, centraliser le code dupliqué, remplacer des constantes opaques par des noms et regrouper les longues listes de paramètres. Une règle de remise variable peut devenir une stratégie et déplacer les décisions de taux hors du panier. Les principes **SOLID** éclairent ces choix (responsabilité unique, ouvert/fermé, substitution de Liskov, ségrégation des interfaces, inversion des dépendances). Rejouer les tests à chaque petite étape.

### Collaborer, intégrer et livrer

En **binôme**, le pilote écrit et le navigateur relit, anticipe et propose des tests. Ils changent régulièrement de rôle, souvent toutes les 15–30 minutes. En *ping-pong TDD*, une personne écrit le test et l’autre le fait passer, puis écrit le suivant. En *mob programming*, l’équipe partage la tâche et fait tourner le pilote. Une **Pull Request (PR)** rend les changements disponibles pour une revue asynchrone. Lire l’intention, les critères, les tests nominaux et limites, la gestion des erreurs, les effets sur les données, la lisibilité et la documentation. Les accords du cours donnent comme repères une petite PR, une approbation, une revue sous 24 h et une CI verte.

Dans **GitHub Flow**, `main` est déployable et chaque petit changement passe par une branche courte. Dans un dépôt Maven existant, la séquence suivante prépare la branche, vérifie le changement et le pousse avant l’ouverture d’une PR.

```bash
git switch main
git pull --ff-only
git switch -c SCAMP-5-reserver-salle
# Modifier le code et ses tests.
mvn -B verify
git add src/
git commit -m "feat(reservation): permettre la reservation (SCAMP-5)"
git push -u origin SCAMP-5-reserver-salle
```

**Intégration continue (CI).** Fusionner fréquemment et soumettre les changements à un build et à des tests automatiques. Un workflow GitHub Actions déclenché sur PR et push vers `main` peut récupérer le code, préparer le JDK, exécuter `mvn -B verify` et publier un rapport si JaCoCo est configuré. Un échec bloque la fusion quand la protection de branche l’exige. L’équipe traite un build cassé en priorité.

**Livraison continue.** Après build, tests et contrôles, un artefact déployable est disponible. La mise en production résulte d’une décision humaine. **Déploiement continu.** Le pipeline déploie automatiquement chaque changement accepté. **DevOps** relie le développement et l’exploitation par l’automatisation, l’observabilité et le retour de production. Les repères **DORA** enseignés mesurent fréquence des déploiements, délai entre changement et production, proportion de déploiements en échec et délai de restauration. Si les régressions de réservation se multiplient après la livraison, inspecter ces mesures et les incidents avant de changer le pipeline.

Source du chapitre. [Pratiques d’ingénierie agiles](docs/E-Learning/07-chapitre-7-pratiques-ingenierie-agiles.html)

## 8. Échelle, IA et outils

### Organiser la livraison d’un produit à plusieurs équipes

Quatre équipes interviennent sur SmartCampus. Si elles possèdent respectivement interface, API, données et tests, chaque changement traverse quatre files. Avant de choisir un cadre d’échelle, compter les transferts, rapprocher les compétences par capacité métier, réduire le couplage technique et intégrer plus souvent. Des équipes travaillant sur le même produit partagent Product Goal, Product Backlog, PO et DoD. L’objectif est d’obtenir un résultat intégré sur lequel les utilisateurs peuvent donner un retour.

| Cadre           | Organisation présentée dans le cours                                                                                                                         | Question de choix                                                                                                         |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| **Nexus**       | 3 à 9 équipes Scrum, Nexus Integration Team, Nexus Sprint Backlog, Increment intégré.                                                                        | L’intégration et les dépendances entre équipes sont-elles le problème principal ?                                         |
| **LeSS**        | 2 à 8 équipes, LeSS Huge au-delà. Une structure produit commune, des équipes feature et un Sprint commun.                                                    | Peut-on réduire la coordination en réorganisant durablement les équipes autour du produit ?                               |
| **SAFe**        | Agile Release Trains de 50 à 125 personnes, cadence PI de 8 à 12 semaines, PI Planning d’environ deux jours, coordination de portefeuille selon le contexte. | Faut-il aligner plusieurs équipes, initiatives et niveaux de décision à cette échelle ?                                   |
| **Scrum@Scale** | Coordination récursive, Scrum of Scrums pour les équipes et MetaScrum pour les priorités.                                                                    | Les décisions et dépendances peuvent-elles être traitées dans une structure de coordination répétée à plusieurs niveaux ? |

Dans le cas de quatre équipes sur un même produit, Nexus ou LeSS correspondent à l’ordre de grandeur du cours. Argumenter à partir des dépendances réellement observées. Mesurer si la solution réduit les attentes et améliore la fréquence d’intégration.

### Rendre un Sprint de Machine Learning vérifiable

Un produit de **Machine Learning** comprend du code, des données et un modèle. On peut connaître la question métier avant de savoir si les données permettent d’y répondre. Prévoir un Sprint autour d’une **hypothèse d’apprentissage**. Pour E7, le PO cherche à savoir si les historiques de réservation améliorent la prévision d’affluence par rapport à une référence simple, comme la médiane du même créneau sur des semaines comparables.

1. **Comprendre le besoin.** Définir l’action qu’une prédiction aiderait à prendre, par exemple ouvrir une salle supplémentaire pendant un pic.
2. **Examiner les données.** Vérifier couverture, valeurs manquantes et périodes atypiques, puis établir comment partager les données de manière autorisée.
3. **Préparer et évaluer.** Définir une référence, choisir une mesure et garder une période de test pour comparer des résultats reproductibles. Le choix du seuil relève du besoin métier et des coûts d’erreur.
4. **Inspecter.** Présenter où le modèle fait mieux, où il échoue et quelle décision en découle. Une hypothèse réfutée peut rendre une décision possible. Un résultat répond à la DoD retenue pour le travail avant d’être intégré.

**CRISP-DM** suit des activités itératives de compréhension du métier et des données, préparation, modélisation, évaluation et déploiement. Scrum fournit une cadence d’inspection et de décision pendant laquelle une ou plusieurs activités peuvent être reprises. Une DoD ML peut exiger un jeu de test figé, une comparaison à la référence, des résultats reproductibles, une analyse des biais, une *model card*, des tests et une stratégie de supervision. Une *model card* documente usage prévu, données et limites d’usage.

**Exemple de métrique.** Pour un système d’alerte précoce sur des étudiants à risque, le **rappel** est `vrais positifs ÷ (vrais positifs + faux négatifs)`. Si le système détecte 36 étudiants sur 45 à risque dans le jeu de test, le rappel vaut `36 ÷ 45 = 80 %`. Examiner aussi les faux positifs et les écarts entre sous-populations avant d’exploiter les alertes. Le seuil de 0,80 est un exemple de cours et s’accompagne d’exigences d’équité, de confidentialité et d’explicabilité.

### Superviser le comportement en production

Le **MLOps** étend les pratiques de livraison aux données et modèles. Versionner le code, les données et les paramètres, automatiser entraînement et évaluation, publier un modèle dans un registre, déployer, surveiller et prévoir les conditions d’un réentraînement. DVC peut versionner les données, MLflow suivre les expériences et tenir un registre, Docker et Kubeflow aider à exécuter et orchestrer.

**Data drift** signifie que les entrées observées changent. Par exemple, un nouveau bâtiment modifie les distributions de réservations. **Concept drift** signifie que la relation entre entrées et résultat change. Le même calendrier peut provoquer une affluence différente après un changement d’habitudes. Une alerte de dérive conduit à vérifier la qualité des données et la performance, puis à inscrire la suite utile au Product Backlog. Un nouveau modèle passe les mêmes contrôles avant de remplacer celui en production.

### Choisir des outils et encadrer l’IA générative

Jira ou GitHub Projects rendent le backlog et le tableau visibles. Git et les PR versionnent et relisent le travail. GitHub Actions, GitLab CI ou Jenkins automatisent les vérifications. Confluence, un wiki ou le dépôt conservent les décisions. Choisir selon le besoin d’accès, de coordination et de liaison avec le code. Dans les TP, la liaison d’une PR et d’un ticket vient de la clé Jira présente dans la branche ou le commit si le dépôt est intégré.

L’**IA générative** peut proposer des cas limites, reformuler une story ou préparer une documentation. Par exemple, demander des cas de double réservation puis valider chacun avec le métier et les tests. Vérifier les inventions plausibles, la confidentialité, les licences, les dépendances et les régressions. Utiliser uniquement des données et outils autorisés. Le code et les textes générés restent soumis à la revue et à la DoD de l’équipe.

Les certifications citées dans le cours comprennent PSM et PSPO, CSM et CSPO, PMI-ACP, SAFe Agilist et ICP. Les Open Assessments illustrent le type de questions Scrum.

Source du chapitre. [Agilité à l’échelle, projets d’IA et outils](docs/E-Learning/08-chapitre-8-echelle-ia-outils.html)

## 9. SmartCampus dans Jira

### TP 1 · Site, accès et bac à sable

Les supports montrent Jira Cloud ainsi qu’une interface antérieure dans les TP eNotica. Les libellés **espace / projet**, **élément de travail / ticket** et **type d’élément / type de ticket** désignent les mêmes notions dans ce parcours. Les chemins ci-dessous suivent l’interface des supports. Réglages système, accès au site et accès à un espace sont trois décisions différentes.

1. **Site.** Créer le site Jira Cloud Free du TP, `iagi3-gXX.atlassian.net`. Vérifier l’offre dans Facturation, régler le titre et les préférences dans **Paramètres → Système**, puis la langue et le fuseau de chaque profil (français et `Africa/Casablanca`).
2. **Utilisateurs.** Dans **Paramètres → Gestion des utilisateurs**, inviter les membres et l’enseignant avec leur compte individuel. Le TP prévoit deux administrateurs Jira. Créer le groupe `scrum-team-gXX` et y ajouter l’équipe. Un groupe centralise les droits et simplifie les arrivées et départs.
3. **Espace de test.** Créer un Kanban géré par l’équipe, « Bac à sable » (`BAC`). Un espace **géré par l’équipe** peut configurer ses propres champs et workflow. Un espace **géré par l’entreprise** s’appuie sur des configurations administrées et partageables.
4. **Tickets.** Ajouter cinq tâches de démarrage (JDK, Git, README, CI, charte). Essayer l’assignation, les étiquettes, une échéance, une mention et un lien de blocage. Le lien représente une dépendance et le drapeau signale une attention immédiate.
5. **WIP et filtre.** Dans le menu de la colonne En cours, fixer une limite de 2. Vérifier que le troisième ticket déclenche le signal visuel dans l’interface du TP. Utiliser **Filtres → Rechercher des tickets → JQL** pour créer « Mon travail en cours ». Le dépassement donne le même signal que la file visible dans un système Kanban.

**Preuves à préparer.** Adresse du site, liste des comptes et rôles, groupe, tableau avec la limite visible, requête enregistrée et réponses aux questions du TP.

### TP 2 · Espace Scrum et backlog de référence

Créer « SmartCampus ENSAM » (`SCAMP`), espace **privé, géré par l’équipe**. Dans **Paramètres de l’espace → Accès**, donner au PO et au SM l’administration de l’espace, aux Developers le rôle de membre et à l’enseignant la lecture seule. Dans **Fonctionnalités**, activer backlog, Sprints, chronologie, estimation en points, et rapports ou versions si disponibles. Les responsabilités Scrum guident les décisions de travail. Les droits Jira permettent de configurer l’outil.

Vérifier dans **Types de ticket → Story → Modifier le workflow** la chaîne **À faire → En cours → Revue en cours → Terminé**, avec retour possible de Revue vers En cours. Associer Revue à la catégorie En cours. **Terminé** représente l’état des éléments conformes à la DoD. Ajouter **Priorité MoSCoW** comme liste fermée et **Critères d’acceptation** comme paragraphe. Vérifier les champs **Parent**, **Étiquettes** et **Story point estimate**. Une priorité standard *Highest* décrit l’urgence d’un ticket. Un *Must have* exprime le périmètre d’une release. Le **rang** détermine l’ordre du backlog.

Créer les thèmes sous forme d’étiquettes `theme-vie-etudiante`, `theme-pedagogie`, `theme-socle-pilotage`, puis les epics et leur chronologie. E4 dépend d’E2 pour les rappels de réservation. Associer au moins 15 stories aux epics et publier une DoD d’au moins six critères. Le tableau ci-dessous reprend le scénario de référence du cours. Les points et catégories sont renseignés au TP 3. Les votes et arbitrages d’une autre équipe peuvent conduire à d’autres valeurs.

| Epic et thème                           | ID   | Story résumée                                                         | MoSCoW | Points |
| --------------------------------------- | ---- | --------------------------------------------------------------------- | ------ | -----: |
| E1 Comptes et accès · Socle et pilotage | US1  | Se connecter avec le compte ENSAM.                                    | Must   |      5 |
| E1                                      | US2  | Se déconnecter et faire expirer la session après 30 min d’inactivité. | Should |      2 |
| E1                                      | US3  | Compléter son profil.                                                 | Could  |      3 |
| E2 Réservation · Vie étudiante          | US4  | Voir les salles libres pour un créneau.                               | Must   |      3 |
| E2                                      | US5  | Réserver une salle libre.                                             | Must   |      5 |
| E2                                      | US6  | Être averti si la salle est prise entre-temps.                        | Must   |      2 |
| E2                                      | US7  | Consulter et annuler ses réservations.                                | Must   |      3 |
| E2                                      | US8  | Filtrer les salles par capacité et équipement.                        | Should |      3 |
| E2                                      | US9  | Appliquer une limite de 4 h par jour et par étudiant.                 | Should |      2 |
| E3 Emploi du temps · Pédagogie          | US10 | Consulter son emploi du temps de la semaine.                          | Must   |      5 |
| E3                                      | US11 | Être averti d’un changement ou d’une annulation.                      | Should |      5 |
| E4 Notifications · Vie étudiante        | US12 | Recevoir un rappel 30 min avant le début.                             | Could  |      3 |
| E4                                      | US13 | Recevoir les annonces de l’administration.                            | Should |      3 |
| E5 Incidents · Vie étudiante            | US14 | Signaler un incident avec photo.                                      | Should |      5 |
| E5                                      | US15 | Suivre son signalement.                                               | Could  |      3 |
| E6 Pilotage · Socle et pilotage         | US16 | Visualiser l’occupation des salles.                                   | Could  |      8 |
| E6                                      | US17 | Bloquer une salle pour maintenance.                                   | Should |      2 |
| E7 Affluence · Socle et pilotage        | US18 | Prédire l’affluence par créneau.                                      | Won’t  |     13 |
| **Total du backlog de référence**       |      |                                                                       |        | **75** |

Chaque story détaillée contient rôle, action, bénéfice, lien vers l’epic, thème et au moins deux critères d’acceptation. Pour E2, le TP demande du Gherkin. Pour découper le cas nominal et le conflit en deux stories dans Jira, rattacher le premier scénario du [chapitre 4](#4-du-besoin-au-product-backlog) à US5 et le second à US6. Ajouter sous US5 les sous-tâches données, API, écran et tests. Créer un bug distinct pour un créneau manquant entre 12 h et 14 h, rattaché à l’epic E2, ainsi qu’une tâche pour la CI. Ajouter la DoD à la documentation accessible depuis l’espace.

**Import CSV.** L’administrateur peut ouvrir **Paramètres → Système → Importation externe → CSV**. Préparer le fichier avec une ligne par ticket, choisir l’espace, l’encodage et le séparateur, associer au moins le titre au champ **Résumé**, vérifier les autres champs et relations, importer puis inspecter le résultat. Dans les supports eNotica, l’entrée se trouve dans le menu de la vue **Tickets**. La colonne **Parent** permet de revoir les liens en mode Liste. Pour afficher la priorité standard sur une story, le TP eNotica passe par **Backlog → story → Configurer** puis l’ajoute aux champs visibles. Le champ MoSCoW se crée sur le type Story.

**Preuves à préparer.** Fonctions et accès, champs Story, chronologie avec la dépendance, backlog, fiche détaillée et DoD. Capturer uniquement ce qui prouve la configuration et le résultat.

### TP 3 · Deux Sprints et une décision de release

**1. Estimer.** Utiliser le Planning Poker avec des cartes ou un module approuvé par un administrateur. Paramétrer les votants, le champ **Story point estimate**, le backlog à estimer et l’échelle. Révéler les votes, clarifier les écarts puis sauvegarder le consensus. Estimer les stories et expliquer comment les epic et sous-tâches les regroupent. Au moment du total de release, compter chaque unité choisie une seule fois.

**2. Choisir R1.** Les six Must de référence (US1, US4, US5, US6, US7, US10) totalisent 23 points. Le scénario ajoute cinq Should de 12 points (US2, US8, US9, US13, US17) et un Could de 3 points (US3), soit **38 points**. Le ratio des Must vaut `23 ÷ 38 × 100 ≈ 60,5 %`, proche du repère du cours. Le backlog complet contient 75 points. Le dénominateur du ratio correspond ici aux **38 points de la release**. L’horizon des epics donne une orientation. La sélection des stories fixe le périmètre précis utilisé dans le calcul.

**3. Prévoir le Sprint 1.** Quatre Developers sur dix jours moins deux jours d’absence donnent `4 × 10 − 2 = 38 jours-personnes`. Avec l’hypothèse du TP de `0,4 point/jour-personne`, la prévision vaut `38 × 0,4 = 15,2`, soit environ 15 points. L’objectif est « Se connecter avec son compte ENSAM et réserver une salle libre ». Sélectionner US1 (5), US4 (3), US5 (5) et US6 (2). Dans **Backlog → Créer un sprint**, glisser les stories puis démarrer avec l’objectif et la durée de deux semaines.

**4. Simuler, vérifier et clôturer.** Le TP condense le Sprint en trois périodes de dix minutes, chacune avec un Daily de trois minutes. Sur le tableau, faire évoluer les cartes, ajouter un drapeau sur un obstacle et expliquer la cause. US6 reste ouverte dans le scénario de référence. Un échec au test de réservation concurrente en est une cause possible. Les 15 points prévus donnent **13 points réellement terminés**. Faire vérifier la qualité avant l’état Terminé. À la clôture Jira, choisir où renvoyer les éléments ouverts et reconsidérer leur ordre. Les rapports de la simulation sont utiles pour inspecter la différence entre prévu et terminé. La vitesse de simulation ne représente pas le délai d’un Sprint réel.

**5. Prévoir le Sprint 2.** L’équipe au complet dispose de 40 jours-personnes. En utilisant le seul résultat du Sprint 1 comme hypothèse provisoire, `13 ÷ 38 × 40 ≈ 13,7 points`. L’objectif est « Gérer ses réservations et consulter son emploi du temps de la semaine ». Le scénario retient **14 points** avec US6 reportée (2), US7 (3), US10 (5), US2 (2) et US17 (2). Si la story reportée est estimée de nouveau, conserver une convention cohérente pour expliquer le total et les comparaisons.

**6. Décider de la release.** Si le Sprint 2 termine ses 14 points selon la DoD, les deux Sprints terminent `13 + 14 = 27 points`. Il reste `38 − 27 = 11 points` pour la release envisagée (US8, US9, US13, US3). Les six Must sont terminés. Le PO peut donc proposer un **MVP à la fin du Sprint 2** ou conserver le périmètre de 38 points et prévoir un Sprint supplémentaire. Adapter le périmètre tout en protégeant la qualité.

**Preuves à préparer.** Capture du Poker, estimation, ordre, requête et calcul MoSCoW, capacité, objectifs, carte bloquée, clôture et rapports. Expliquer pourquoi les chiffres de deux Sprints de simulation donnent une indication pour l’exercice. Pour relier code et tickets, autoriser l’intégration du dépôt puis reprendre la clé du ticket dans la branche ou le commit.

### Construire et diagnostiquer une requête JQL

Une condition combine champ, opérateur et valeur. Dans `project = SCAMP AND sprint in openSprints()`, la première condition limite l’espace, la seconde utilise la liste des Sprints actifs. Les guillemets délimitent les noms de champs avec espaces et les valeurs qui en contiennent. **AND** exige les deux conditions, **OR** accepte l’une ou l’autre et **NOT** exclut. Utiliser des parenthèses pour rendre l’intention explicite. **ORDER BY** règle le tri.

| Question                                                      | Requête du cours                                                                                      |
| ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Quels sont mes tickets en cours dans BAC ?                    | `project = BAC AND assignee = currentUser() AND statusCategory = "In Progress" ORDER BY updated DESC` |
| Quels éléments ouverts me sont assignés ?                     | `assignee = currentUser() AND statusCategory != Done`                                                 |
| Quelles stories figurent dans un Sprint actif ?               | `project = SCAMP AND sprint in openSprints() AND type = Story`                                        |
| Quelles stories sont classées Must, dans l’ordre du backlog ? | `project = SCAMP AND type = Story AND "Priorité MoSCoW" = "Must have" ORDER BY rank`                  |
| Quels Must doivent encore être estimés ?                      | `project = SCAMP AND "Priorité MoSCoW" = "Must have" AND "Story point estimate" is EMPTY`             |
| Quels éléments portent un drapeau ?                           | `project = SCAMP AND flagged is not EMPTY`                                                            |
| Quels éléments sont liés comme enfants à SCAMP-2 ?            | `parent = SCAMP-2`                                                                                    |
| Quels tickets ont changé durant les sept derniers jours ?     | `project = SCAMP AND updated >= -7d ORDER BY updated DESC`                                            |
| Quels bugs restent ouverts, par priorité ?                    | `project = SCAMP AND type = Bug AND statusCategory != Done ORDER BY priority DESC`                    |

Pour vérifier une requête qui retourne zéro ligne, commencer par l’espace seul, puis ajouter les conditions une à une et comparer avec un ticket connu. Contrôler les droits, le nom du champ, le type de ticket et la distinction entre un **statut** du workflow et une **catégorie de statut**. Si Jira signale un nom de champ ambigu, utiliser l’identifiant proposé par l’autocomplétion, par exemple `cf[10042]`.

Sources du chapitre. [TP Jira et mémento JQL](docs/E-Learning/09-travaux-pratiques-jira.html) · [TP eNotica 1](<docs/TP 1 Méthodes Agiles Framework Scrum Jira Software METSE.pdf>) · [TP eNotica 2](<docs/TP N° 2 Gestion du Product Backlog sous Jira Software.pdf>)

## 10. Entraînement et évaluation

### Résoudre les exercices avant de lire les corrigés

1. **Choix de l’approche.** La logistique connaît les règles d’accès d’une salle, mais ignore comment les étudiants organisent leurs réservations. Quel aspect est complexe ? Quelle première livraison teste une hypothèse de valeur ?
2. **Responsabilités Scrum.** Au jour 4, un manager veut ajouter le tableau de bord au Sprint. La réservation est encore en test. Qui peut changer le plan, dans quelles conditions et à quel moment l’équipe revoit-elle sa façon de travailler ?
3. **Règle métier et qualité.** L’étudiant peut annuler jusqu’à exactement 30 min avant le début. Écrire un scénario au seuil et un cas refusé. Donner un critère d’acceptation et une règle de DoD.
4. **Priorisation.** A (connexion) a un coût du retard de 12 et une taille de 6. B (réservation) a un coût du retard de 18 et une taille de 6. C (filtre) a un coût du retard de 9 et une taille de 3. B et C nécessitent A. Calculer les scores et proposer un ordre si le premier objectif est de réserver.
5. **Capacité et release.** Une équipe termine habituellement 24 points avec 48 jours-personnes. Elle en aura 36 au prochain Sprint. Quel volume prévoir ? S’il reste 85 points et que les vélocités comparables vont de 17 à 22, combien de Sprints prévoir pour le périmètre complet ?
6. **Burndown et flux.** Un Sprint commence à 30 points, 5 s’ajoutent, puis 7 restent à la fin. Combien de points sont terminés en supposant ces seuls changements ? Un flux stable passe de 10 à 8 éléments en cours avec 4 sorties par semaine. Quel effet moyen attendre ?
7. **Qualité technique.** Le test au-dessus de 100 DH passe, mais le test à 100 DH renvoie 90 DH au lieu de 100. Quelle condition changer ? Quel niveau de test suffit à localiser ce défaut et comment le protéger à chaque livraison ?
8. **IA et MLOps.** Le modèle d’affluence a été entraîné avant l’ouverture d’un bâtiment. Les réservations concernent désormais d’autres salles et la performance baisse. Quelle dérive examiner ? Quelles preuves demander avant de remplacer le modèle ?

### Corrigés et raisonnement

1. **Choix de l’approche.** Les usages restent complexes parce qu’il faut les observer pour comprendre la demande. Garder les règles d’accès connues comme contraintes. Piloter une première version sur quelques salles avec consultation et réservation, puis mesurer les réservations en ligne et interroger les personnes qui abandonnent.
2. **Responsabilités Scrum.** Les Developers adaptent le Sprint Backlog. Ils discutent du périmètre avec le PO en préservant le Sprint Goal et la DoD. Le tableau de bord peut entrer au Product Backlog pour être ordonné. Le Daily aide à ajuster le plan immédiat, la Review aide à ajuster le produit et la Retrospective aide à améliorer la manière de travailler.
3. **Règle métier et qualité.** *Soit* une réservation qui commence à 15 h, *quand* l’étudiant l’annule à 14 h 30, *alors* la réservation est annulée et le créneau redevient disponible. À 14 h 31, l’annulation est refusée et la réservation reste active. Le comportement à 30 min est un critère propre à cette story. La règle de DoD « les tests automatisés de l’équipe passent dans la CI » s’applique à tous les éléments.
4. **Priorisation.** `A = 12 ÷ 6 = 2`, `B = 18 ÷ 6 = 3` et `C = 9 ÷ 3 = 3`. A précède B et C en raison de la dépendance. Choisir ensuite B pour permettre la réservation, puis C. Expliquer que le score éclaire la décision en présence de dépendances et d’un objectif métier.
5. **Capacité et release.** Le rendement précédent vaut `24 ÷ 48 = 0,5` point par jour-personne. Appliqué à 36 jours-personnes, il donne **18 points**. Pour la release, `⌈85 ÷ 22⌉ = 4` et `⌈85 ÷ 17⌉ = 5`. Prévoir **4 à 5 Sprints** sous l’hypothèse d’un périmètre stable et d’une vélocité comparable.
6. **Burndown et flux.** Le bilan vaut `30 + 5 − 7 = 28 points` terminés. En flux, le temps de cycle moyen passe de `10 ÷ 4 = 2,5 semaines` à `8 ÷ 4 = 2 semaines` si le débit et les bornes sont maintenus. Les points Scrum et les éléments Kanban sont des unités différentes.
7. **Qualité technique.** Appliquer la remise pour `brut > 100`. Un test unitaire paramétré avec 99, 100 et 101 DH localise le défaut sur le seuil. En TDD, observer l’échec, corriger la condition puis exécuter toute la suite. Inclure le test dans le pipeline et examiner la PR.
8. **IA et MLOps.** Examiner le **data drift** lié à la distribution des salles. Vérifier aussi si les habitudes modifient la relation entre réservations et affluence (**concept drift**). Demander une comparaison avec le modèle actuel sur une période récente représentative, un jeu de test protégé, le détail des erreurs, la reproductibilité et un plan de supervision.

### Se préparer à l’examen

Le module comprend **24 h** (10 h de cours, 6 h de TD, 6 h de TP et 2 h d’évaluation). Le support présente un examen de **2 h sans documents**, avec un barème indicatif.

| Partie                          | Barème | Méthode                                                                                                                                                       |
| ------------------------------- | -----: | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **A. QCM Scrum**                |   6/20 | Identifier la responsabilité, l’événement ou l’engagement visé. Revenir aux formulations du Scrum Guide 2020.                                                 |
| **B. Trois études de cas**      |   6/20 | Écrire **constat → règle → action**. Citer un fait observable, la règle qui s’applique et une décision réalisable par les bons acteurs.                       |
| **C. Backlog et planification** |   8/20 | Rédiger des critères vérifiables. Poser le calcul avec ses unités, expliciter les hypothèses et expliquer une décision avec les résultats et les dépendances. |

**Questions courtes à savoir justifier.** Qui ordonne le Product Backlog ? Le PO. Quel événement examine le résultat avec les parties prenantes ? La Review. Quel est l’engagement de l’Increment ? La DoD. Qui peut annuler un Sprint et quand ? Le PO si le Sprint Goal devient obsolète. Quelle contribution à la vélocité pour une story de 8 points à 90 % ? Zéro. Quel est le maximum d’une Retrospective d’un Sprint d’un mois ? Trois heures.

### Préparer le mini-projet

Former une équipe de **4 à 6**. Utiliser SmartCampus ou faire valider un autre sujet. Remettre un rapport de **25 pages au plus hors annexes** accompagné d’un accès Jira en lecture. Documenter le problème, la vision, le Product Goal et les responsabilités. Inclure au moins **15 stories** avec critères d’acceptation, un backlog ordonné, des preuves du Planning Poker et du calcul MoSCoW, une prévision de release et au moins **deux Sprints**. Ajouter les captures utiles (drapeau, clôture, rapports), puis expliquer ce que les chiffres permettent de conclure dans le contexte. Terminer avec une rétrospective et des actions suivies.

| Critère                                 | Points |
| --------------------------------------- | -----: |
| Vision, Product Goal, parties prenantes |      2 |
| Qualité du backlog et des stories       |      4 |
| Estimation                              |      2 |
| Priorisation et ordre                   |      3 |
| Planification et prévision              |      3 |
| Configuration et usage de Jira          |      3 |
| Regard critique et rétrospective        |      2 |
| Rapport et soutenance                   |      1 |

Sources de l’évaluation. [Présentation du module](docs/E-Learning/00-presentation-generale.html) · [Annexes et mini-projet](docs/E-Learning/10-ressources-annexes.html) · [Guide TD, TP et mini-projet](docs/Cours/AG-Guide-TD-TP-mini-projet-annexes.pdf)

### Supports de référence

- [Polycopié complet](docs/Cours/AG-Polycopie-de-cours-complet.pdf)
- [Diapositives du cours](docs/Cours/AG-Slides-du-cours-complet.pdf)
- [Polycopié numérique et glossaire](docs/E-Learning/Polycopie-de-cours.pdf)
- [Fiche de révision des méthodes agiles](FICHE-DE-REVISION.md)
