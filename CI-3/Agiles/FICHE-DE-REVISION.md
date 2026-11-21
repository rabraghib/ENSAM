# Fiche de révision des méthodes agiles

**ENSAM Casablanca · IAGI 3 · Scrum Guide 2020**

[Agilité](#1-fondements-de-lagilité) · [Scrum](#2-framework-scrum) · [Équipes](#3-personnes-et-équipes) · [Backlog](#4-product-backlog) · [Calculs et pilotage](#5-pilotage-et-amélioration-continue) · [Kanban](#6-lean-et-kanban) · [Ingénierie](#7-pratiques-dingénierie) · [Échelle et IA](#8-agilité-à-léchelle-et-machine-learning) · [Jira et JQL](#9-travaux-pratiques-jira) · [Évaluation](#10-évaluation-et-mini-projet)

## 1. Fondements de l’agilité

Le logiciel est **immatériel, changeant, complexe et créatif**. Sa maintenance représente une part importante de son coût total. Les outils peuvent réduire la complexité accidentelle (celle liée aux moyens de réalisation). La complexité essentielle (celle du problème) demande de raccourcir les boucles de retour. Plus un défaut est détecté tard, plus il est coûteux à corriger.

| Approche   | Fonctionnement et contexte                                                                                                                                                                                               |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Cascade    | Besoins → conception → construction → vérification → déploiement → maintenance. Phases séquentielles pour un contexte stable et maîtrisé. Retour métier tardif et changements coûteux, d’où l’**effet tunnel**.          |
| Cycle en V | Chaque niveau de conception a un niveau de test associé. Les tests se préparent dès la conception. Pertinent si la traçabilité et la validation formelle dominent, avec un produit intégré visible tardivement.          |
| Adaptative | Cadence régulière, équipe stable et périmètre ajustable par priorité. **Incrémental** signifie ajouter de la valeur utilisable. **Itératif** signifie améliorer l’existant en fonction du retour. Les deux se combinent. |
| Hybride    | Garder les jalons et preuves formelles requis, puis itérer sur ce qui reste incertain. La spirale de Boehm illustre une approche itérative guidée par les risques.                                                       |

**Matrice de Stacey.** Situer l’accord sur les exigences et la certitude technique. **Simple** → appliquer une procédure. **Compliqué** → analyser avec des experts. **Complexe** → expérimenter, observer, ajuster. **Chaotique** → agir pour stabiliser, puis réévaluer. Un processus défini convient aux résultats répétables. Un processus empirique fonde les décisions sur l’expérience.

**Empirisme.** Rendre visibles le travail et les résultats (**transparence**), examiner les écarts fréquemment (**inspection**), ajuster rapidement (**adaptation**). Un thermostat mesure la température réelle, la compare à la cible de 21 °C, puis ajuste le chauffage.

**Manifeste agile (2001, 17 signataires).** Dans chaque paire, la première colonne indique la préférence, la seconde conserve sa valeur.

| Priorité                     | Également utile           |
| ---------------------------- | ------------------------- |
| Individus et interactions    | Processus et outils       |
| Logiciel opérationnel        | Documentation exhaustive  |
| Collaboration avec le client | Négociation contractuelle |
| Adaptation au changement     | Suivi d’un plan           |

|     | Les 12 principes                                                        |     | Les 12 principes (suite)                                                             |
| --- | ----------------------------------------------------------------------- | --- | ------------------------------------------------------------------------------------ |
| 1   | Satisfaire le client par des livraisons utiles, précoces et régulières. | 7   | Mesurer l’avancement d’abord par le logiciel opérationnel.                           |
| 2   | Accueillir les changements, même tardifs.                               | 8   | Maintenir un rythme soutenable dans la durée.                                        |
| 3   | Livrer fréquemment, avec une préférence pour les cycles courts.         | 9   | Entretenir l’excellence technique et la qualité de conception.                       |
| 4   | Faire collaborer quotidiennement métier et développement.               | 10  | Maximiser le travail qu’il est possible d’éviter.                                    |
| 5   | Soutenir les personnes motivées et leur faire confiance.                | 11  | Laisser architectures, exigences et conceptions émerger des équipes auto-organisées. |
| 6   | Privilégier la conversation directe.                                    | 12  | Réfléchir régulièrement à son efficacité et ajuster ses pratiques.                   |

- **Panorama.** Scrum organise le travail empirique sur un produit complexe. XP renforce la qualité technique. Lean optimise la chaîne de valeur. Kanban pilote le flux. DSDM emploie des échéances fixes et MoSCoW. FDD travaille par fonctionnalités métier. Crystal adapte la méthode à la taille et à la criticité.
- **État d’esprit agile.** L’oignon agile relie outils et pratiques aux principes, aux valeurs et à l’état d’esprit. L’état d’esprit de croissance traite les erreurs comme des occasions d’apprendre.
- **Valeur d’une livraison précoce.** Gain cumulé = somme des gains mensuels × mois en production, calculée par fonctionnalité. Dans le TD 1, à 18 mois, les quatre fonctionnalités livrées au mois 12 rapportent `(40 + 25 + 15 + 10) × 6 = 540` kMAD. Livrées aux mois 3, 6, 9 et 12, elles rapportent `40 × 15 + 25 × 12 + 15 × 9 + 10 × 6 = 1 095` kMAD, sous les hypothèses de l’exercice.

## 2. Framework Scrum

Cadre léger et volontairement incomplet pour générer de la valeur face à des problèmes complexes. **Empirisme + pensée Lean.** Cinq valeurs **CFORE** (courage, focus ou concentration, ouverture, respect, engagement). L’équipe est pluridisciplinaire, autogérée, généralement de **10 personnes ou moins**, et travaille vers un Product Goal à la fois. Elle prend en charge l’ensemble des activités liées au produit.

### Trois responsabilités

| Responsabilité         | Décisions et actions                                                                                                                                                                                                                                         |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Product Owner (PO)** | Maximise la valeur. Une personne porte cette responsabilité, même si elle délègue du travail. Formule et communique le Product Goal, clarifie et ordonne les éléments du Product Backlog, le rend visible et compris.                                        |
| **Scrum Master (SM)**  | Met en place Scrum et répond de l’efficacité de l’équipe. Accompagne l’autogestion, aide à lever les obstacles et veille à des événements productifs dans leur timebox. Aide le PO à gérer le backlog et accompagne l’adoption de Scrum dans l’organisation. |
| **Developers**         | Toutes les personnes qui contribuent à l’Increment, quel que soit leur métier. Estiment les éléments, sélectionnent et planifient le travail du Sprint, maintiennent la DoD, adaptent le plan chaque jour et se tiennent mutuellement responsables.          |

### Cinq événements

| Événement                | Timebox pour un Sprint d’un mois | Participants et résultat                                                                                                                                                                                                                 |
| ------------------------ | -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sprint**               | Durée fixe **≤ 1 mois**          | Contient les autres événements et produit un Increment utilisable. Le suivant débute immédiatement.                                                                                                                                      |
| **Sprint Planning**      | **8 h max.**                     | Scrum Team, invités possibles. **Pourquoi** le Sprint a de la valeur → Sprint Goal finalisé avant la fin. **Quoi** → les Developers sélectionnent les éléments en échangeant avec le PO. **Comment** → les Developers élaborent le plan. |
| **Daily Scrum**          | **15 min** chaque jour ouvré     | Developers, au même moment et au même endroit. Inspecter la progression vers le Sprint Goal et adapter le plan. Format libre. PO et SM y participent comme Developers s’ils travaillent sur des éléments du Sprint Backlog.              |
| **Sprint Review**        | **4 h max.**                     | Scrum Team et parties prenantes clés. Examiner l’Increment, la progression vers le Product Goal et les changements de contexte. Collaborer sur la suite et adapter le Product Backlog au besoin.                                         |
| **Sprint Retrospective** | **3 h max.**                     | Scrum Team. Inspecter interactions, processus, outils et DoD. Choisir des améliorations de qualité et d’efficacité. Clôt le Sprint.                                                                                                      |

- **Sprint de deux semaines.** Le cours donne environ 4 h de Planning, 2 h de Review et 1 h 30 de Retrospective comme repères d’usage. Le Daily reste à 15 min. Les Developers peuvent renégocier le périmètre avec le PO en préservant le Sprint Goal et la qualité. **Seul le PO peut annuler** un Sprint si le Sprint Goal devient obsolète.
- **Boucles d’inspection.** Au Daily, parcourir le tableau de droite à gauche pour aider à terminer et traiter les blocages après la réunion. À la Review, recueillir du retour sur le produit et ses perspectives. En Retrospective, améliorer la façon de travailler.

### Trois artefacts et leurs engagements

| Artefact            | Engagement                   | Ce qu’il rend visible                                                                                                                                                                                                              |
| ------------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Product Backlog** | **Product Goal**             | Liste émergente et ordonnée de tout le travail nécessaire au produit, y compris corrections, dette et expérimentations. Le Product Goal décrit un état futur. L’équipe l’atteint ou l’abandonne avant d’en poursuivre un autre.    |
| **Sprint Backlog**  | **Sprint Goal**              | Objectif unique + éléments sélectionnés + plan de réalisation. Plan vivant créé par et pour les Developers. Exemple d’objectif métier pour SmartCampus « Un étudiant peut réserver une salle de TP et recevoir une confirmation. » |
| **Increment**       | **Definition of Done (DoD)** | Résultat concret, utilisable, vérifié et compatible avec les Increments précédents. Plusieurs Increments peuvent naître pendant un Sprint et être livrés avant la Review.                                                          |

- **DoD.** Standard de qualité commun aux éléments. Appliquer au minimum le standard de l’organisation s’il existe. Plusieurs équipes sur le même produit partagent une DoD. Un élément incomplet retourne au Product Backlog, compte **0 point**, et reste hors de l’Increment livré et présenté. Exemple Java à adapter par l’équipe **PR approuvée, tests JUnit verts, CI verte, couverture JaCoCo ≥ 80 % du code modifié, aucun défaut critique ou bloquant détecté, critères d’acceptation vérifiés, documentation et recette à jour**.
- **Critères d’acceptation.** Conditions vérifiables propres à un élément. **Definition of Ready (DoR).** Aide facultative à l’affinage, par exemple critères compris, dépendances repérées et taille compatible avec le Sprint. **Refinement.** Activité continue de découpage, clarification et estimation, détaillée au [Product Backlog](#4-product-backlog).
- **DoD évolutive.** Atelier *Now / Next / Future*. Lister les activités nécessaires pour livrer, distinguer celles déjà systématiques, abordables et nécessitant un investissement. Revoir le passage de *Next* à *Now* en rétrospective.
- **Repères 2020.** Une Scrum Team et trois responsabilités. Autogestion, Product Goal et engagements explicites, trois sujets au Planning et format libre du Daily. Chaque Sprint vise un Increment utilisable, y compris le premier.

## 3. Personnes et équipes

- **Autogestion.** L’organisation donne le cap et les contraintes. L’équipe décide qui fait quoi, quand et comment. Viser un objectif partagé, la stabilité, la responsabilité collective et des profils en **T** (expertise profonde et compétences transversales). Une **équipe feature** peut livrer une fonctionnalité de bout en bout. Une **équipe composant** possède une couche et multiplie les transferts quand une fonctionnalité en traverse plusieurs.
- **Leadership au service.** Développer l’autonomie et la capacité de décision de l’équipe. Les huit postures du SM sont leader au service, facilitateur, coach, enseignant, mentor, leveur d’obstacles, agent du changement et manager du cadre. Faciliter structure les échanges. Coacher aide l’équipe à trouver sa solution. Une équipe mature bénéficie encore d’un accompagnement sur ses obstacles systémiques.
- **Motivation selon Pink.** Autonomie (choix de l’organisation), maîtrise (progression) et sens (but et impact). Limiter le multitâche et garder une cadence soutenable. L’illustration de Weinberg estime une perte de contexte d’environ 40 % avec trois projets simultanés.
- **Sécurité psychologique.** Pouvoir questionner, contredire ou signaler une erreur sans crainte d’humiliation ou de sanction. Formaliser des accords de travail et les revoir en rétrospective. Donner un retour factuel et rapide selon **situation → comportement → impact → demande**. Exemple « Sur la PR de mardi, les critères manquaient. La revue a pris un jour de plus. Peux-tu les joindre à la prochaine PR ? »

| Modèle                           | Repères utilisables                                                                                                                                                                                                                                                              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Délégation (Appelo)              | Dire → vendre → consulter → s’accorder → conseiller → s’enquérir → déléguer. Choisir le niveau par domaine de décision.                                                                                                                                                          |
| Développement d’équipe (Tuckman) | Formation → tension → normalisation → performance → dissolution. Accompagner les tensions, construire les accords, capitaliser à la fin.                                                                                                                                         |
| Dysfonctionnements (Lencioni)    | Absence de confiance → peur du conflit → manque d’engagement → évitement de la responsabilité → inattention aux résultats collectifs.                                                                                                                                            |
| Conflits (Speed Leas)            | Problème à résoudre → désaccord → compétition → croisade → guerre totale. Dès la compétition, faciliter ou médier en revenant aux faits et à l’intérêt commun. Thomas-Kilmann décrit cinq styles de réponse (compétition, collaboration, compromis, évitement et accommodation). |

**Étude de cas.** Décrire le **constat** observable, citer la **règle** pertinente, proposer une **réponse** concrète. Exemple avec un Daily qui dure 35 min en mode compte rendu au manager. Le Daily est un point de 15 min destiné aux Developers. Ils reprennent l’animation, examinent le Sprint Goal et conviennent des ajustements de la journée.

## 4. Product Backlog

### Du besoin à la story

1. **Vision produit.** Nommer la cible, son problème, la solution, le bénéfice et la différenciation avec un elevator pitch, un Product Vision Board, un Lean Canvas ou une Impact Map. **SmartCampus** centralise la réservation de salles et d’équipements pour les étudiants et le personnel. Son Product Goal vise **80 % des réservations en ligne, sans intervention du service logistique, d’ici juin 2027**.
2. **Découverte.** Recueillir les besoins auprès des utilisateurs par entretiens, observation et ateliers. Un **persona** représente un profil et ses objectifs. Le **MVP** est la plus petite version permettant de tester une hypothèse utile. Suivre la boucle **construire → mesurer → apprendre**, mesurer l’usage réel, puis persévérer ou pivoter.
3. **Structuration.** Thème (objectif métier) → epic (grand besoin) → feature ou stories selon la convention → tâches ou sous-tâches de réalisation. Un **PBI** est tout élément du Product Backlog. Un **spike** est une exploration limitée dans le temps pour réduire une incertitude. Le **Story Mapping** place le parcours de gauche à droite, la priorité de haut en bas et les releases en tranches horizontales. La première couvre le parcours essentiel du MVP.
4. **Rédaction.** « En tant qu’[utilisateur], je veux [action] afin de [bénéfice]. » Les **3 C** sont carte, conversation et confirmation. **INVEST** correspond à indépendante, négociable, porteuse de valeur, estimable, petite (*Small*) et testable. Découper en **tranches verticales** traversant les couches utiles (UI, métier, données, tests), idéalement de 1 à 3 jours de travail pour l’équipe.
5. **Découpage SPIDR.** *Spike* pour lever l’inconnu, *Paths* par scénarios, *Interfaces* par canaux, *Data* par sous-ensembles, *Rules* par règles métier. Par exemple, réserver une salle sur le Web, puis étendre aux imprimantes 3D et aux quotas.
6. **Affinage (refinement).** Détailler, scinder, estimer et réordonner. Le PO clarifie la valeur et les Developers dimensionnent. Viser environ un à deux Sprints d’éléments exploitables. **DEEP** signifie détaillé au bon niveau, estimé, émergent et priorisé. Le haut est petit et précis, le bas peut rester grossier.

**Story.** « En tant qu’étudiant, je veux réserver une salle libre afin d’avoir un lieu de travail. » Décrire le cas nominal, les limites et les échecs observables. Deux critères d’acceptation en Gherkin donnent une base de test.

```gherkin
# language: fr
Fonctionnalité: Réserver une salle

  Scénario: Le créneau est libre
    Soit un étudiant connecté et un créneau libre pour la salle TP-12
    Quand il confirme la réservation de ce créneau
    Alors la réservation apparaît dans ses réservations
    Et le créneau devient indisponible pour les autres étudiants

  Scénario: Le créneau vient d’être réservé
    Soit un étudiant connecté et un créneau devenu indisponible
    Quand il tente de confirmer la réservation de ce créneau
    Alors un message « Créneau indisponible » est affiché
    Et aucune nouvelle réservation n’est créée
```

### Estimation et ordre

- **Story points.** Taille relative fondée sur effort, complexité et incertitude. Choisir une story de référence (p. ex. 3 points), puis comparer avec une échelle de Fibonacci modifiée (1, 2, 3, 5, 8, 13, 20…). Une taille très élevée invite à découper. Les Developers estiment avec leur propre échelle.
- **Planning Poker.** Le PO présente la story et répond aux questions → votes secrets → révélation simultanée → explication des extrêmes → échange et nouveau vote. Exemple SSO **3, 3, 8, 13** révèle une incertitude sur LDAP. Une fois l’accès de test clarifié, **5, 5, 5, 8** mène à **5 points** et à une dépendance documentée. Carte « ? » → clarifier ou faire un spike.
- **Autres techniques.** *T-shirt sizing* (XS à XL pour les epics), *Affinity Estimation* (grouper les tailles proches), *Magic Estimation* (placement et déplacement silencieux, puis discussion des cartes litigieuses), *#NoEstimates* (petits éléments homogènes et prévision par le débit).

| Technique           | Application                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MoSCoW**          | **Must** indispensable à cette release, **Should** important avec contournement, **Could** souhaitable si capacité, **Won’t** exclu de cette release. Pour garder une marge, DSDM recommande une part de Must d’environ **60 % au maximum** (`effort Must ÷ effort total de la release × 100`).                                                                                               |
| **Valeur / effort** | Commencer par valeur forte et effort faible (*quick wins*), découper les gros sujets, réexaminer les sujets peu utiles et coûteux.                                                                                                                                                                                                                                                            |
| **WSJF**            | `Coût du retard = valeur métier + criticité temporelle + réduction du risque ou opportunité`. `WSJF = coût du retard ÷ taille`. Trier par score décroissant, puis valider les dépendances, le risque et la préparation. Exemple confirmation e-mail `(5 + 3 + 2) ÷ 2 = 5`, réservation `(8 + 8 + 5) ÷ 8 = 2,625`. Si la confirmation dépend de la réservation, ordonner la réservation avant. |
| **Kano**            | Basique (absence pénalisante), performance (satisfaction proportionnelle), enchantement (surprise appréciée).                                                                                                                                                                                                                                                                                 |
| **Buy a Feature**   | Chiffrer les fonctionnalités, donner aux parties prenantes un budget fictif limité, les laisser mutualiser leurs achats, puis discuter des choix.                                                                                                                                                                                                                                             |

Le PO ordonne chaque élément selon la valeur, la taille, l’urgence, le risque et les dépendances, y compris à l’intérieur d’une catégorie MoSCoW.

## 5. Pilotage et amélioration continue

### Mesures et prévisions

| Besoin                              | Calcul ou lecture                                                                                                                                                                                                                                                                                                                 |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Capacité à venir**                | Somme des jours disponibles × taux d’affectation de chacun, après jours fériés et absences. Unité **jours-personnes**. Exemple TD 3 `5 × 9 − 2 − 4,5 = 38,5 j-p`.                                                                                                                                                                 |
| **Prévision ajustée à la capacité** | `Vélocité historique ÷ capacité historique × capacité à venir` pour une même équipe, dans des conditions comparables. Exemple `20 ÷ 50 × 38,5 ≈ 15 points`. Le rendement historique intègre les événements et l’affinage habituels. En planification par heures de travail effectif, retrancher le temps réservé à ces activités. |
| **Vélocité observée**               | Somme des points des seuls éléments conformes à la DoD pendant le Sprint. Une story de 8 points achevée à 90 % compte **0**. Comparer les Sprints d’une même équipe à cadence stable. Le cours recommande au moins trois observations.                                                                                            |
| **Release à périmètre fixé**        | `Sprints optimistes = ⌈reste ÷ vélocité haute⌉`, `Sprints prudents = ⌈reste ÷ vélocité basse⌉`. Avec 120 points et des vélocités de 18 à 22, prévoir **6 à 7 Sprints**, soit 12 à 14 semaines à deux semaines par Sprint.                                                                                                         |
| **Release à date fixée**            | `Sprints disponibles × vélocité basse à haute`. En six Sprints à 18–22 points, prévoir **108 à 132 points**. En Review, réévaluer le périmètre et la date à partir des observations.                                                                                                                                              |
| **Tableau Scrum**                   | Les Developers tiennent à jour les états du Sprint Backlog, les blocages et le travail restant. L’équipe s’appuie dessus en Daily pour adapter son plan vers le Sprint Goal.                                                                                                                                                      |
| **Burndown**                        | Travail restant au fil du temps. Plateau → chercher un blocage, une story trop grosse ou des tests tardifs. Remontée → vérifier ajout de périmètre ou réestimation. Chute tardive → examiner un fonctionnement en mini-cascade. Reste positif en fin de Sprint → traiter les éléments incomplets.                                 |
| **Burnup**                          | Travail terminé cumulé et périmètre total. Un saut de la courbe de périmètre rend visible un changement de portée. La rencontre des courbes indique l’achèvement du périmètre.                                                                                                                                                    |

- **Burndown du TD 3.** En partant de 40 points avec 7 points ajoutés, 8 points restent à la fin. Avec ces seuls changements, `40 + 7 − 8 = 39 points terminés`. Renvoyer les éléments incomplets au Product Backlog.
- **Loi de Goodhart.** Transformer un indicateur en cible pousse à l’optimiser, parfois en gonflant les estimations. Employer les points pour prévoir au sein de l’équipe et expliquer les variations. Les échelles de points sont propres aux équipes.
- **Cône d’incertitude.** La précision initiale est faible (ordre de grandeur d’un facteur 4 dans l’illustration du cours). Réviser les fourchettes ou probabilités au fil des livraisons. Un contrat agile peut fixer budget et délai, avec un ordre et un périmètre révisables par lots.

### Rétrospective et dette technique

1. **Ouvrir** et installer la confiance.
2. **Collecter** les faits et ressentis.
3. **Comprendre** les causes. Employer les **5 pourquoi** (nombre indicatif) ou un diagramme d’Ishikawa. Exemple **releases tardives → régressions manuelles longues → tests automatisés absents → DoD incomplète et formation manquante**.
4. **Décider** d’une à trois actions **SMART**, spécifiques, mesurables, atteignables, réalistes et bornées dans le temps. Attribuer un responsable et rendre les actions visibles, éventuellement dans le Sprint Backlog suivant.
5. **Clore**, remercier et recueillir un retour. Vérifier l’effet des actions à la rétrospective suivante.

- **Formats.** *Start / Stop / Continue* pour démarrer. *Starfish* ajoute **More** et **Less**. *Sailboat* associe vent aux forces, ancres aux freins, rochers aux risques et île à l’objectif. *4L* recueille ce qui a été aimé, appris, a manqué ou a été souhaité (*Liked, Learned, Lacked, Longed for*).
- **Dette technique.** Un raccourci ou une conception devenue inadaptée engendre des « intérêts » (ralentissement, défauts, risque de changement). Dette de conception, de code, de tests, de documentation ou d’infrastructure. Le quadrant de Fowler croise **délibérée / involontaire** et **prudente / imprudente**. Prévenir par la DoD, rendre visible dans le backlog, mesurer si utile, refactorer régulièrement et prioriser les zones souvent modifiées.
- **Zombie Scrum.** Des retours utilisateurs rares, des Increments rarement livrables, des problèmes récurrents et des décisions centralisées signalent une perte d’empirisme. Rétablir le contact utilisateur, une cadence de livraison, des actions mesurables et l’autogestion.

## 6. Lean et Kanban

**Lean (Toyota).** Juste-à-temps pour produire selon la demande, **jidoka** pour arrêter au défaut. Les cinq principes du Lean Thinking sont définir la valeur, identifier la chaîne de valeur, fluidifier, tirer par la demande et rechercher la perfection (*kaizen*, amélioration continue).

- **Muda** (gaspillage), **mura** (irrégularité), **muri** (surcharge). Les sept gaspillages logiciels sont le travail partiellement fait, les fonctionnalités superflues, le réapprentissage ou les processus inutiles, les transferts, les attentes, les changements de tâche et les défauts.
- **Lean Software Development.** Éliminer les gaspillages, intégrer la qualité, créer de la connaissance, différer l’engagement jusqu’au dernier moment responsable, livrer vite en petits lots, respecter les personnes et optimiser le système entier.
- **Flux tiré.** Un poste aval tire seulement quand il a de la capacité. Un flux poussé alimente les files devant le goulot. Si une étape atteint sa limite de **WIP** (*Work In Progress*), aider à finir ou à débloquer en aval. La capacité du goulot limite le débit global.

### Construire et faire évoluer un système Kanban

1. Partir du service réel, de la demande et des besoins du client. Faire évoluer le système par petits changements avec du leadership à tous les niveaux. L’équipe s’organise autour du travail.
2. **Visualiser** les états et les files en séparant éventuellement « en cours » et « fait ». **Limiter le WIP**, **gérer le flux**, **expliciter les règles**, établir des **boucles de retour** et **améliorer par expérimentation**. Ce sont les six pratiques générales.
3. Rédiger la **Definition of Workflow (DoW)** avec unité de travail, points de début et de fin, états, contrôle du WIP, politiques de déplacement et **SLE** (attente de niveau de service). Exemple **À faire → En cours (WIP 3) → Revue (2) → Test (2) → Terminé selon la DoD**. Indiquer l’âge et les blocages sur les cartes.
4. Définir les classes de service si utiles. **Urgente** passe en tête avec une exception explicite au WIP, souvent une seule à la fois. **Date fixe** démarre à temps pour l’échéance. **Standard** suit souvent le premier entré, premier sorti. **Intangible** avance quand la capacité le permet.
5. Adapter les cadences. Point quotidien sur le flux (souvent 15 min), réapprovisionnement hebdomadaire et planification à chaque livraison. Ajouter au besoin des revues de service, d’opérations, de risques et de stratégie. **STATIK** suit finalité du service → insatisfactions → demande → capacité actuelle → workflow réel → classes de service → système Kanban → déploiement et ajustements.

### Mesurer le flux

| Mesure                             | Définition ou calcul                                                                                                                                                                                                                                                    |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **WIP**                            | Nombre d’éléments commencés et encore ouverts, files incluses à l’intérieur des bornes du flux.                                                                                                                                                                         |
| **Débit** (*throughput*)           | Nombre d’éléments terminés par unité de temps.                                                                                                                                                                                                                          |
| **Âge**                            | Temps depuis le démarrage d’un élément encore ouvert.                                                                                                                                                                                                                   |
| **Temps de cycle**                 | Temps écoulé du début du travail à la fin de l’élément.                                                                                                                                                                                                                 |
| **Lead time**                      | Délai de la demande ou de l’engagement jusqu’à la livraison, selon les bornes déclarées. Inclure l’attente dans ces bornes.                                                                                                                                             |
| **Loi de Little**                  | `Temps de cycle moyen = WIP moyen ÷ débit moyen` pour un système stable, avec les mêmes bornes. `12 ÷ 4 = 3 semaines`. À 4 éléments par semaine, viser `1,5 × 4 = 6 éléments en cours` pour 1,5 semaine en moyenne.                                                     |
| **Efficience du flux**             | `Temps de travail actif ÷ délai total × 100`. Exemple `3,5 ÷ 10 × 100 = 35 %`. Pour raccourcir le délai, réduire d’abord les files et les temps de transfert les plus longs.                                                                                            |
| **CFD** (diagramme de flux cumulé) | Épaisseur verticale d’une bande = nombre dans cet état. Pente de « Terminé » = débit. Écart horizontal entre deux frontières = délai approximatif entre ces étapes. Bande qui s’élargit = accumulation. Arrivées durablement supérieures aux sorties → file croissante. |
| **Dispersion et SLE**              | Tracer chaque élément terminé (date de fin, temps de cycle), puis lire un percentile. Une équipe peut prévoir que **85 % des éléments standards seront terminés en 7 jours ou moins**. Examiner les points atypiques et l’âge des éléments ouverts.                     |
| **Monte-Carlo**                    | Rééchantillonner les débits historiques et répéter des milliers de trajectoires. Lire les percentiles de dates ou de volumes. Dans l’exemple du cours, la probabilité de terminer 40 éléments en 12 semaines est de **85 %**.                                           |

La **cartographie de la chaîne de valeur** mesure traitement et attentes de la demande jusqu’à la production. Kanban vise l’optimisation d’un flux continu, par exemple pour le support. Scrum structure le développement produit en Sprints. **Scrumban** associe itérations et limites de WIP. Une Scrum Team peut ajouter Kanban en gardant ses événements et responsabilités, prévoir au Planning avec débit et SLE, examiner âge et blocages au Daily, partager les prévisions en Review et ajuster sa DoW en Retrospective.

## 7. Pratiques d’ingénierie

**XP (eXtreme Programming).** Cinq valeurs (communication, simplicité, feedback, courage, respect). Les pratiques comprennent client impliqué et petites livraisons, propriété collective et normes de code, rythme soutenable, intégration continue, TDD, binôme, conception simple et refactoring.

| Type de test                     | But et outils                                                                                                                                                                                                                                                                                                             |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Unitaire** (nombreux)          | Vérifier isolément une règle comme le chevauchement de créneaux. JUnit 5, Mockito, AssertJ.                                                                                                                                                                                                                               |
| **Intégration** (moins nombreux) | Vérifier la collaboration entre composants, API ou base de données. Spring Test, Testcontainers.                                                                                                                                                                                                                          |
| **Bout en bout** (quelques-uns)  | Vérifier des parcours essentiels via l’application complète. Selenium, Playwright. Le « cornet de glace » inverse les proportions et rend les suites lentes et fragiles.                                                                                                                                                  |
| **Acceptation / BDD**            | Vérifier un comportement observable. PO, Developer et testeur (« trois amis ») formulent des exemples Gherkin. Cucumber relie les étapes à des méthodes, par exemple `@Soit`, `@Quand`, `@Alors`. Un scénario peut s’exécuter au niveau intégration ou bout en bout. Les tests exploratoires manuels complètent la suite. |

### TDD et refactoring

1. **Red.** Écrire le plus petit test d’un comportement attendu et constater l’échec pour la raison attendue.
2. **Green.** Écrire le minimum de code de production qui fait passer le test, puis exécuter la suite.
3. **Refactor.** Améliorer la structure du code et des tests par petites étapes en gardant le même comportement observable. Relancer la suite, puis répéter avec le critère suivant.

**Panier du cours.** Total brut = `Σ(prix unitaire × quantité)`. Panier vide → 0 DH. Avec remise, le montant à payer est `brut × 0,90` si **brut > 100 DH**. Quantité ≤ 0 → rejet. Tester 99, 100 et 101 DH. Pour de vrais montants monétaires, employer `BigDecimal` ou des centimes entiers. JUnit 5 permet `@Test`, `@BeforeEach`, `@DisplayName`, `@ParameterizedTest` et `@CsvSource`, avec `assertEquals`, `assertTrue` et `assertThrows`. Le test suivant utilise `Panier`, `Produit` et `RemiseParPalier` du cours.

```java
@ParameterizedTest
@CsvSource({"99.0, 99.0", "100.0, 100.0", "101.0, 90.9"})
void appliqueLaRemiseAuDelaDe100Dh(double brut, double attendu) {
    Panier panier = new Panier(new RemiseParPalier(100.0, 0.10));
    panier.ajouter(new Produit("Article", brut), 1);
    assertEquals(attendu, panier.total(), 0.001);
}
```

| Code smell                                         | Refactoring                                                       |
| -------------------------------------------------- | ----------------------------------------------------------------- |
| Méthode ou classe trop longue                      | *Extract Method* ou *Extract Class*.                              |
| Duplication                                        | Extraire le comportement commun, éventuellement *Pull Up Method*. |
| Conditionnelles répétées selon le type             | Remplacer par polymorphisme, par exemple le patron Stratégie.     |
| Paramètres nombreux                                | *Introduce Parameter Object*.                                     |
| Méthode centrée sur les données d’une autre classe | *Move Method*.                                                    |
| Littéraux obscurs                                  | Nommer une constante ou extraire une méthode explicite.           |

S’appuyer sur les tests, les principes **SOLID** (responsabilité unique, ouvert/fermé, substitution de Liskov, ségrégation des interfaces, inversion des dépendances) et l’analyse statique. La règle du boy-scout consiste à laisser le code plus propre à chaque passage.

### Collaboration, Git et CI/CD

- **Binôme.** Le pilote écrit, le navigateur relit et anticipe. Échanger toutes les 15–30 min. En *ping-pong TDD*, l’un écrit le test et l’autre le fait passer puis écrit le suivant. En *mob programming*, toute l’équipe travaille sur un poste avec rotation plus courte.
- **GitHub Flow.** Git est distribué. Un commit regroupe un changement cohérent, une branche isole le travail, une fusion l’intègre. Créer une branche courte depuis `main` à jour, pousser, ouvrir une PR, faire relire et fusionner après approbation et CI verte. Garder `main` déployable. Le *trunk-based development* raccourcit encore la durée des branches. *GitFlow* comporte notamment des branches dédiées aux releases et correctifs.

```bash
git switch main
git pull --ff-only
git switch -c SCAMP-5-reserver-salle
git add src/
git commit -m "feat(reservation): reserver une salle libre (SCAMP-5)"
mvn -B verify
git push -u origin SCAMP-5-reserver-salle
```

- **Revue de PR.** Centrer chaque petite PR sur une story et demander au moins une approbation avec une CI au vert. Le cours donne comme repères une taille de moins de 400 lignes et une revue sous 24 h. Vérifier critères d’acceptation, tests nominaux et limites, lisibilité, duplication, erreurs, absence de secrets et documentation. Commenter le code et ses effets.
- **CI** (*intégration continue*). Intégrer au moins quotidiennement et déclencher compilation et tests automatiques. Sur push vers `main` et sur PR, un workflow Maven peut préparer le JDK, exécuter `mvn -B verify` et publier le rapport JaCoCo si configuré. Prolonger selon le pipeline avec contrôle qualité, création d’une image et déploiement en recette. Réparer un build cassé en priorité.
- **Livraison continue** (*Continuous Delivery*). Le logiciel reste déployable avec une décision de mise en production humaine. **Déploiement continu** (*Continuous Deployment*). Un changement validé par le pipeline part automatiquement en production.
- **DevOps.** Responsabilité partagée du code à l’exploitation. Automatiser, superviser et faire remonter les observations de production. Les quatre métriques **DORA** enseignées sont fréquence des déploiements, délai commit → production, taux de déploiements en échec et délai de restauration du service.

## 8. Agilité à l’échelle et Machine Learning

### Coordonner plusieurs équipes

Réduire les dépendances avec des équipes feature, une architecture découplée et une intégration fréquente. Dans Scrum, des équipes travaillant sur le même produit partagent le Product Goal, le Product Backlog, le PO et la DoD.

| Cadre           | Organisation présentée dans le cours                                                                                                                                                                                                                                    |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nexus**       | **3 à 9 équipes Scrum** sur un produit. Une Nexus Integration Team aide à supprimer les obstacles à l’intégration et à obtenir un Increment intégré par Sprint. Le Nexus Sprint Backlog rend les dépendances visibles.                                                  |
| **LeSS**        | **2 à 8 équipes**, LeSS Huge au-delà. Un PO, un backlog, un Sprint commun, une DoD commune et des équipes feature.                                                                                                                                                      |
| **SAFe**        | *Agile Release Train* de **50 à 125 personnes**. Cadence PI de **8 à 12 semaines** et PI Planning d’environ **2 jours** pour aligner objectifs et dépendances. Niveaux supplémentaires pour les grandes solutions et le portefeuille. Arbitrer le coût de coordination. |
| **Scrum@Scale** | Organisation récursive avec *Scrum of Scrums* pour la coordination des équipes et *MetaScrum* pour l’alignement des priorités.                                                                                                                                          |

### Du Sprint d’exploration au modèle en production

- **Produit ML = code + données + modèle.** Faisabilité incertaine, validation statistique et compétences croisées (métier, données, modèle, logiciel, exploitation). Utiliser des spikes limités dans le temps et des Sprint Goals d’apprentissage. Un résultat négatif documenté peut répondre à l’hypothèse et orienter le backlog.
- **CRISP-DM.** Comprendre le métier → comprendre les données → préparer les données → modéliser → évaluer → déployer. Les phases sont itératives. Un Sprint peut parcourir une boucle sur un sous-ensemble, par exemple tester un modèle de référence sur les salles de TP puis faire inspecter les résultats par les utilisateurs.
- **Exemple d’objectif.** Vérifier si les données d’assiduité permettent d’identifier les étudiants à risque avec un **rappel ≥ 0,80** sur un jeu de test figé. Le rappel est `vrais positifs ÷ (vrais positifs + faux négatifs)`. Examiner aussi les faux positifs selon l’usage de l’alerte.
- **DoD ML.** Comparaison à une référence, seuils sur jeu de test figé, expérience reproductible (code, données, paramètres et modèle versionnés), qualité des données, tests de non-régression, analyse des biais, explicabilité, *model card* et supervision. Traiter confidentialité et validation métier dès la conception.
- **MLOps.** Données versionnées → entraînement → évaluation → registre du modèle → déploiement → supervision → réentraînement selon les contrôles. **Data drift** signifie que les données d’entrée changent. **Concept drift** signifie que la relation entre entrées et résultat change. Transformer une dérive détectée en travail ordonné dans le Product Backlog. **DVC** versionne les données, **MLflow** trace les expériences et gère le registre, Docker et Kubeflow aident à exécuter et orchestrer.
- **IA générative.** Ébaucher stories, tests ou documentation, expliquer du code, proposer des refactorings et synthétiser des retours. Vérifier les réponses, les dépendances, les licences et les effets de sécurité. Protéger les données sensibles et le code. Inscrire les règles d’usage dans les accords de travail. Les Developers appliquent la DoD au code généré et restent responsables.

| Besoin                                  | Exemples d’outils                                                         |
| --------------------------------------- | ------------------------------------------------------------------------- |
| Backlog, tableau et itérations          | Jira, GitHub Projects, Azure Boards, GitLab Issues, Trello.               |
| Ateliers et documentation               | Miro, FigJam, Confluence, Notion, dépôt et wiki.                          |
| Code, build, tests et qualité           | Git, Maven, JUnit, Cucumber, JaCoCo, SonarQube.                           |
| Intégration, déploiement et supervision | GitHub Actions, GitLab CI, Jenkins, Docker, Kubernetes, Ansible, Datadog. |

**Certifications citées.** PSM et PSPO (Scrum.org), CSM et CSPO (Scrum Alliance), PMI-ACP (PMI), SAFe Agilist (Scaled Agile), ICP (ICAgile). Les Open Assessments de Scrum.org servent à s’entraîner.

## 9. Travaux pratiques Jira

### Vocabulaire et configuration

| Terme de l’interface                    | Usage                                                                                                                                                                                                                                                 |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Space** / **Project**                 | Espace ou projet. `SCAMP` est sa clé et préfixe les tickets. *Team-managed* laisse les réglages à l’équipe. *Company-managed* partage schémas, champs, workflows et permissions administrés.                                                          |
| **Work item** / **Issue**               | Élément de travail ou ticket. Le *work type* est son type. Une **story** porte un besoin utilisateur, une **tâche** un travail autonome, un **bug** un défaut et une **sous-tâche** le travail d’un ticket parent. Un **epic** regroupe des éléments. |
| **Parent, Étiquettes, Rank**            | Le parent relie une story à un epic ou une sous-tâche à son ticket. Les étiquettes représentent les thèmes dans le TP. Le rang est l’ordre du backlog, ajusté par glisser-déposer.                                                                    |
| **Story point estimate, Flag, Version** | Estimation, drapeau de blocage, version de livraison. Choisir les rapports selon le type d’espace et les fonctions activées.                                                                                                                          |

### TP 1 · Administrer le site et tester Kanban

1. Créer le site Jira Cloud Free `iagi3-gXX.atlassian.net`, vérifier l’offre dans **Facturation**. Régler dans le profil Atlassian la langue française et le fuseau `Africa/Casablanca`. Dans **Paramètres → Système**, régler le titre et les préférences par défaut.
2. Dans **Paramètres → Gestion des utilisateurs**, inviter l’équipe et l’enseignant comme utilisateurs Jira. Prévoir deux administrateurs Jira dans l’équipe. Créer le groupe `scrum-team-gXX`, y ajouter les membres et vérifier les invitations. Utiliser des comptes individuels et gérer les droits par groupes.
3. Créer l’espace Kanban « Bac à sable » (`BAC`), géré par l’équipe. Ajouter cinq tâches (JDK, dépôt Git, README, CI, charte). Tester assignation, étiquette, échéance, commentaire avec mention et lien « est bloqué par ».
4. Dans le menu de colonne **En cours → Définir une limite de colonne**, fixer **2**. Avec trois tickets, l’en-tête signale le dépassement et le déplacement reste possible. Dans **Filtres → Rechercher des tickets → JQL**, enregistrer « Mon travail en cours » avec la première requête du mémento ci-dessous.

**À rendre.** Adresse du site, utilisateurs et rôles, capture du groupe, tableau avec limite de WIP, requête du filtre et réponses aux cinq questions.

### TP 2 · Configurer Scrum et construire le backlog

1. Créer « SmartCampus ENSAM » (`SCAMP`), espace Scrum **privé et géré par l’équipe**. Dans **Paramètres de l’espace → Fonctionnalités**, activer backlog, Sprints, estimation en points, chronologie, rapports et versions selon disponibilité. Dans **Accès**, affecter PO et SM comme administrateurs de l’espace, Developers comme membres et enseignant en lecture seule.
2. Dans **Types de ticket → Story → Modifier le workflow**, vérifier **À faire → En cours → Revue en cours → Terminé**, avec retour de Revue vers En cours. Associer Revue à la catégorie En cours pour que les rapports reflètent le travail restant.
3. Dans **Types de ticket → Story**, ajouter **Priorité MoSCoW** (liste fermée Must have, Should have, Could have, Won’t have) et **Critères d’acceptation** (paragraphe). Vérifier **Étiquettes** et **Story point estimate**. Réserver la priorité Jira standard (Highest à Lowest) à l’urgence. MoSCoW décrit le périmètre de la release.
4. Créer les étiquettes `theme-vie-etudiante`, `theme-pedagogie` et `theme-socle-pilotage`. Créer les sept epics ci-dessous dans la chronologie, avec **E4 dépendant de E2**. Rédiger **au moins 15 stories**, chacune avec titre, rôle/action/bénéfice, parent, thème et **au moins deux critères d’acceptation** (Gherkin pour E2).
5. Sur « Réserver une salle libre », créer les sous-tâches données, API, écran et tests. Rattacher le bug du créneau 12 h–14 h à E2 et créer une tâche de configuration de la CI. Publier une **DoD d’au moins six critères** dans un document accessible depuis l’espace.

| Epic                         | Thème             | Horizon et exemples de stories                                                                                                |
| ---------------------------- | ----------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| E1 Comptes et accès          | Socle et pilotage | R1 · connexion ENSAM, expiration de session, profil.                                                                          |
| E2 Réservation de salles     | Vie étudiante     | R1 · voir les salles libres, réserver, traiter le conflit, consulter et annuler, filtrer, appliquer le quota de 4 h par jour. |
| E3 Emploi du temps           | Pédagogie         | R1–R2 · consulter la semaine, signaler les changements.                                                                       |
| E4 Notifications             | Vie étudiante     | R2 · rappel de réservation, annonces.                                                                                         |
| E5 Signalement d’incidents   | Vie étudiante     | R2 · signaler avec photo, suivre l’état.                                                                                      |
| E6 Pilotage des salles       | Socle et pilotage | R2 · tableau d’occupation, blocage pour maintenance.                                                                          |
| E7 Prédiction de l’affluence | Socle et pilotage | À explorer · prédire l’affluence par créneau, commencer par un spike sur les données.                                         |

**À rendre.** Captures des fonctions et accès, des champs Story, de la chronologie et de la dépendance, du backlog et d’une story détaillée. Ajouter la DoD et les réponses aux cinq questions.

### TP 3 · Estimer, prioriser et suivre deux Sprints

1. Utiliser un jeu de cartes ou une application de Planning Poker installée par un administrateur. Pour un module Marketplace, vérifier accès aux données et conditions d’usage. Choisir l’échelle, le champ **Story point estimate**, les votants et les stories. Révéler les votes, discuter, revoter si nécessaire et enregistrer la valeur retenue.
2. Renseigner MoSCoW, filtrer les Must avec JQL, sommer les points et vérifier la part des Must dans la release. Ordonner par valeur et dépendances. Créer une **Version** pour la release si la fonctionnalité est disponible.
3. Calculer la capacité, rédiger le Sprint Goal et sélectionner les stories. Dans **Backlog → Créer un sprint**, glisser les stories, vérifier le total et cliquer **Démarrer un sprint**. Saisir objectif, durée de deux semaines et dates.
4. Simuler trois journées de dix minutes, chacune avec un Daily de trois minutes. Déplacer les cartes, faire passer une story en revue, puis terminer selon la DoD. Sur un obstacle, **Ajouter un drapeau** et commenter la cause.
5. Cliquer **Terminer le sprint**. Réexaminer les éléments ouverts dans le backlog, puis resélectionner pour le Sprint suivant selon l’ordre, la capacité et son objectif. Comparer engagé et terminé dans la vélocité, le burnup et le Résumé. Les transitions simulées illustrent le calcul des rapports. Une prévision réelle demande plusieurs Sprints avec des mesures représentatives.
6. En option, automatiser le passage en revue quand toutes les sous-tâches sont terminées, tester la règle et vérifier le journal d’audit. Relier le dépôt Git et citer la clé Jira dans les branches, commits ou PR. Publier les comptes rendus de Review et de rétrospective.

| Calcul SmartCampus     | Résultat de référence                                                                                                                                                                                                                                                                                           |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Périmètre R1**       | 23 points Must + 12 Should + 3 Could = **38 points**. `23 ÷ 38 ≈ 60,5 %`, proche du repère des 60 %. Le MVP priorise les Must.                                                                                                                                                                                  |
| **Sprint 1**           | `4 × 10 − 2 = 38` jours-personnes. Hypothèse initiale `38 × 0,4 ≈ 15 points`. L’étudiant peut se connecter avec son compte ENSAM et réserver une salle. Sélectionner connexion (5), salles libres (3), réservation (5) et traitement du conflit (2). Ce dernier reste ouvert, donc **13 points sont terminés**. |
| **Sprint 2**           | 40 jours-personnes. `13 ÷ 38 × 40 ≈ 13,7` points d’après la simulation. L’étudiant peut gérer ses réservations et consulter son emploi du temps. Prévoir **14 points** avec conflit reporté (2), consultation et annulation (3), emploi du temps (5), déconnexion (2) et maintenance (2).                       |
| **Après deux Sprints** | `38 − 13 − 14 = 11 points` restent dans le périmètre R1. Les Must sont terminés dans ce scénario. Livrer le MVP en fin de Sprint 2 et reporter les éléments secondaires, ou viser un troisième Sprint pour le périmètre de 38 points.                                                                           |

**À rendre.** Capture du Planning Poker, backlog estimé et ordonné, requête JQL, calcul de capacité et MoSCoW, objectifs et contenu des deux Sprints, tableau avec drapeau, clôture, rapports et réponses aux dix questions.

### Mémento JQL

Combiner les conditions avec `AND`, `OR`, `NOT`. Trier via `ORDER BY`. Mettre entre guillemets les noms de champs avec espaces. En cas de doublon de champ personnalisé, utiliser son identifiant proposé par l’autocomplétion, par exemple `cf[10042]`.

| Besoin                          | Requête                                                                                               |
| ------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Mon travail en cours dans BAC   | `project = BAC AND assignee = currentUser() AND statusCategory = "In Progress" ORDER BY updated DESC` |
| Mes éléments ouverts            | `assignee = currentUser() AND statusCategory != Done`                                                 |
| Stories du Sprint actif         | `project = SCAMP AND sprint in openSprints() AND type = Story`                                        |
| Must dans l’ordre du backlog    | `project = SCAMP AND type = Story AND "Priorité MoSCoW" = "Must have" ORDER BY rank`                  |
| Must non estimés                | `project = SCAMP AND "Priorité MoSCoW" = "Must have" AND "Story point estimate" is EMPTY`             |
| Éléments signalés               | `project = SCAMP AND flagged is not EMPTY`                                                            |
| Enfants d’un epic               | `parent = SCAMP-2`                                                                                    |
| Modifiés depuis sept jours      | `project = SCAMP AND updated >= -7d ORDER BY updated DESC`                                            |
| Bugs ouverts triés par priorité | `project = SCAMP AND type = Bug AND statusCategory != Done ORDER BY priority DESC`                    |

### Import CSV et interface du TP eNotica

- **Importer.** Dans Jira Cloud, le TP indique **Paramètres → Système → Importation externe → CSV**. Dans les captures eNotica, ouvrir **Tickets → … → Importer les tickets à partir d’un fichier CSV**. Choisir le fichier et l’espace cible, régler encodage, séparateur et format des dates, associer les colonnes (par exemple au **Résumé**) et les valeurs, importer puis vérifier les tickets et leurs liens.
- **Afficher et modifier.** Dans la vue Liste de **Tickets**, afficher la colonne **Parent** et filtrer les stories. Depuis une story du backlog, ouvrir **Configurer**, ajouter le champ **Priorité** aux champs de description et enregistrer. Dans **Paramètres du projet → Types de tickets → Story**, ajouter la liste MoSCoW.
- **Exemple eNotica.** Story « Créer un compte de bénéficiaire afin de déposer une demande », avec tickets enfants pour la réalisation. Le TP illustre une priorité standard passée de *Medium* à *Highest*, une saisie directe de 5 points, puis la sauvegarde d’un vote consensuel dans **Story point estimate**. L’administrateur peut gérer les groupes dans **Gestion des utilisateurs** et vérifier les droits applicables, dont « Parcourir les utilisateurs et les groupes » dans **Système → Autorisations globales**.

## 10. Évaluation et mini-projet

**Module de 24 h** (10 h de cours, 6 h de TD, 6 h de TP, 2 h d’évaluation). Format d’examen annoncé dans le support, **2 h sans documents**, barème indicatif.

| Partie            | Attendus                                                                          | Points |
| ----------------- | --------------------------------------------------------------------------------- | ------ |
| A · QCM           | Environ 30 questions de type PSM I. Référence **Scrum Guide 2020**.               | 6      |
| B · Cas           | Trois situations. Réponse structurée en constat, règle et action.                 | 6      |
| C · Planification | Stories et critères, estimation, WSJF, lecture du burndown, prévision de release. | 8      |

- **TD 1.** Associer valeurs et principes à une situation, chiffrer les livraisons précoces, situer l’incertitude et justifier le choix d’approche.
- **TD 2.** Associer intentions, participants, timeboxes et résultats. Appliquer les responsabilités, la DoD et les règles d’adaptation du Sprint à des cas.
- **TD 3.** Rédiger et découper les stories, écrire les critères Gherkin, décider après des votes divergents, calculer WSJF et capacité, prévoir en fourchette, lire burndown et CFD.

**Mini-projet.** Équipe de **4 à 6** sur SmartCampus ou un sujet validé. Rendre **25 pages maximum hors annexes**, avec accès Jira en lecture. Documenter le problème, la vision, le Product Goal, l’équipe, le backlog (≥ 15 stories avec critères), la séance de Poker, MoSCoW et son calcul, le plan de release et au moins deux Sprints. Joindre captures et rapports, expliquer les limites des mesures et proposer des actions de rétrospective.

| Barème du mini-projet                             | Points |
| ------------------------------------------------- | ------ |
| Vision, Product Goal et parties prenantes         | 2      |
| Qualité du backlog, INVEST, découpage et critères | 4      |
| Démarche d’estimation                             | 2      |
| Priorisation et ordre                             | 3      |
| Planification, capacité, Sprint Goals et release  | 3      |
| Configuration et usage de Jira                    | 3      |
| Regard critique et rétrospective                  | 2      |
| Rapport et soutenance                             | 1      |

### Sources du cours

- [Polycopié complet](docs/Cours/AG-Polycopie-de-cours-complet.pdf) et [diapositives complètes](docs/Cours/AG-Slides-du-cours-complet.pdf).
- [Polycopié en ligne](docs/E-Learning/Polycopie-de-cours.pdf), [présentation du parcours](docs/E-Learning/00-presentation-generale.html), [TP Jira corrigés et JQL](docs/E-Learning/09-travaux-pratiques-jira.html), [annexes et bibliographie](docs/E-Learning/10-ressources-annexes.html).
- [Guide TD, TP et mini-projet](docs/Cours/AG-Guide-TD-TP-mini-projet-annexes.pdf), [support Scrum sur les premiers principes](<docs/Support de cours Partie 1 - Théorie et premiers principes Scrum.pdf>), [TP eNotica 1](<docs/TP 1 Méthodes Agiles Framework Scrum Jira Software METSE.pdf>) et [TP eNotica 2](<docs/TP N° 2 Gestion du Product Backlog sous Jira Software.pdf>).
