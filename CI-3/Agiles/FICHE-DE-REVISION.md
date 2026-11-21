# Fiche de révision des méthodes agiles

**Examen · ENSAM Casablanca · IAGI · Pages 1 à 103 du PDF**

Le périmètre suit les pages du lecteur PDF. La couverture ajoutée décale d’une page le numéro imprimé sur les diapositives. La dernière page au programme est « Zombie Scrum et autres anti-patterns » (p. 103 du PDF, diapo 102). [Support du cours](docs/AG-Slides-du-cours-complet.pdf#page=1)

Le module compte **24 h** (10 h de cours, 6 h de TD, 6 h de TP et 2 h d’évaluation). L’organisation annonce un examen écrit avec QCM, études de cas et exercice de planification. [Organisation du module, p. 3](docs/AG-Slides-du-cours-complet.pdf#page=3)

[Agilité](#1-fondements-de-lagilité) · [Scrum](#2-framework-scrum) · [Équipes](#3-personnes-et-équipes) · [Backlog](#4-product-backlog) · [Pilotage](#5-pilotage-et-amélioration-continue) · [Guide approfondi](GUIDE-APPROFONDI.md)

## 1. Fondements de l’agilité

### Pourquoi adapter le développement logiciel

- **Logiciel immatériel, changeant, complexe et créatif.** L’avancement se voit à l’exécution, les besoins évoluent, les composants interagissent et chaque produit demande des choix. La crise du logiciel conduit à la conférence de Garmisch en 1968. Dans *No Silver Bullet*, Brooks souligne la complexité essentielle du logiciel.
- **Économie.** Le coût du matériel baisse tandis que le logiciel occupe une part croissante du coût. La maintenance corrective et évolutive pèse le plus sur le cycle de vie présenté (10 à 15 ans). Plus un défaut est découvert tard, plus la correction coûte cher. Livrer et tester tôt, garder le code modifiable.
- **Échecs cités.** Mariner 1 (1962), erreur de formule de guidage. Ariane 5 vol 501 (1996), conversion numérique en dépassement après réutilisation de code. Therac-25 (1985–1987), concurrence logicielle et surdoses. An 2000, année sur deux chiffres. Leçons communes **tester tôt, revalider le code réutilisé, gérer les exceptions et impliquer le métier**.
- **CHAOS Report 2015, chiffres de la diapo.** Agile **39 % réussis, 52 % contestés, 9 % échoués**. Cascade **11 %, 60 %, 29 %**. Réussi = à temps, dans le budget, résultat satisfaisant. Contesté = retard, dépassement ou incomplet. Échoué = annulé ou inutilisé. Méthodologie propriétaire, écart présenté comme plus net pour les grands projets.

### Cycles, complexité et empirisme

**SDLC** (*Software Development Life Cycle*) = besoins → conception → implémentation → tests → déploiement → maintenance. Le modèle de processus organise ces activités.

| Approche                    | Repères                                                                                                                                                                                                                                                        |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cascade** (Royce, 1970)   | Phases closes et validées successivement. Convient aux besoins stables et à une technologie maîtrisée. Le périmètre est fixé, coût et délai sont estimés. Effet tunnel, retour client et tests tardifs, changements coûteux.                                   |
| **Cycle en V**              | Plans de test préparés dès la conception. Exigences ↔ acceptation, spécifications ↔ système, conception générale ↔ intégration, conception détaillée ↔ tests unitaires. Le produit intégré est testé et présenté tard. Usage cité dans les systèmes critiques. |
| **Modèles itératifs**       | Spirale de Boehm (1988), processus unifié.                                                                                                                                                                                                                     |
| **Adaptatif**               | Planification continue, cadence et équipe stables pour maîtriser coût et délai, périmètre ajusté par priorité. La qualité est une contrainte dans les deux triangles.                                                                                          |
| **Incrémental et itératif** | Incrémental = ajouter des parties utilisables, par exemple recherche → réservation → paiement. Itératif = affiner d’esquisse à résultat abouti grâce au retour. L’agilité associe les deux.                                                                    |

**Stacey** situe l’accord sur le besoin (« quoi ») et la certitude technique (« comment »). **Simple** → suivre des procédures. **Compliqué** → faire analyser par des experts. **Complexe** → inspecter et adapter à partir d’essais (domaine de Scrum, lien avec Cynefin). **Chaotique** → agir pour stabiliser.

**Contrôle défini** = mêmes entrées, mêmes sorties attendues, plan anticipé. **Contrôle empirique** = décisions fondées sur l’expérience et l’observation. Exemple du thermostat **rendre visible la température réelle → comparer régulièrement à 21 °C → ajuster chauffage ou refroidissement**. Les trois piliers sont **transparence, inspection, adaptation**.

### Manifeste, approches et état d’esprit

Le **Manifeste agile** est rédigé à Snowbird en 2001 par **17 praticiens**. Les éléments prioritaires sont à gauche. Les éléments de droite gardent leur valeur.

| Priorité                  | Autres éléments utiles    |
| ------------------------- | ------------------------- |
| Individus et interactions | Processus et outils       |
| Logiciel opérationnel     | Documentation exhaustive  |
| Collaboration client      | Négociation contractuelle |
| Adaptation au changement  | Suivi d’un plan           |

|   Nº | Principe                                                 |   Nº | Principe                                                                         |
| ---: | -------------------------------------------------------- | ---: | -------------------------------------------------------------------------------- |
|    1 | Livrer tôt et régulièrement de la valeur au client.      |    7 | Mesurer l’avancement d’abord par le logiciel opérationnel.                       |
|    2 | Accueillir les changements même tardifs.                 |    8 | Soutenir un rythme constant dans la durée.                                       |
|    3 | Livrer fréquemment, en préférant les cycles courts.      |    9 | Entretenir excellence technique et bonne conception.                             |
|    4 | Faire collaborer métier et Developers au quotidien.      |   10 | Simplifier en évitant le travail inutile.                                        |
|    5 | Soutenir les personnes motivées et leur faire confiance. |   11 | Laisser conception, architecture et exigences émerger d’équipes auto-organisées. |
|    6 | Privilégier la conversation directe.                     |   12 | Réfléchir régulièrement et ajuster son comportement.                             |

- **Panorama.** DSDM (1994) emploie MoSCoW et le timeboxing. Scrum (Schwaber et Sutherland, 1995) organise le travail empirique. FDD (De Luca et Coad, 1997) avance par fonctionnalités métier. XP (Beck, Jeffries et Cunningham, 1999) privilégie la qualité technique. Crystal (Cockburn, années 1990) adapte à la taille et à la criticité. Lean Software Development (Poppendieck, 2003) vise la valeur et la réduction du gaspillage. Kanban (Anderson, 2007–2010) visualise et gère le flux. Le support situe aussi DevOps en 2009, le premier Scrum Guide en 2010 et SAFe en 2011.
- **Oignon agile, extérieur → centre.** Outils → pratiques → processus → principes → valeurs → état d’esprit. Curiosité, collaboration, apprentissage et valeur client donnent un sens aux pratiques. Chez Carol Dweck, une mentalité fixe voit la capacité comme innée. Une mentalité de croissance voit la capacité comme développable et l’erreur comme une occasion d’apprendre.

[Pages 6 à 26](docs/AG-Slides-du-cours-complet.pdf#page=6)

## 2. Framework Scrum

**Cadre léger et volontairement incomplet** pour créer de la valeur dans des problèmes complexes. Le nom évoque la mêlée de rugby (Takeuchi et Nonaka, 1986). Schwaber et Sutherland présentent Scrum en 1995. Base théorique **empirisme et pensée Lean**. Valeurs **CFORE** (courage, focus, ouverture, respect, engagement).

### Trois responsabilités

La **Scrum Team** est unique, pluridisciplinaire, autogérée et généralement de **10 personnes ou moins**. Elle s’occupe de toutes les activités du produit. Plusieurs équipes sur un même produit partagent Product Goal, Product Backlog et PO.

| Responsabilité         | Décisions et actions                                                                                                                                                                                                                                      |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Product Owner (PO)** | Maximise la valeur. Formule et communique le Product Goal, rend les éléments clairs, ordonne et maintient un Product Backlog visible et compris. Une seule personne porte cette responsabilité, même si elle délègue des activités.                       |
| **Scrum Master (SM)**  | Établit Scrum et répond de l’efficacité de l’équipe. Coache l’autogestion, aide à lever les obstacles et veille à des événements productifs dans leur timebox. Aide le PO à clarifier objectifs et backlog, et accompagne l’adoption dans l’organisation. |
| **Developers**         | Créent le Sprint Backlog, estiment et sélectionnent le travail, respectent la DoD, adaptent chaque jour leur plan et se tiennent mutuellement responsables. Tout métier qui contribue à l’Increment est concerné.                                         |

**Situations typiques.** PO proxy → mandater un PO disponible. SM qui assigne ou se limite au secrétariat → coacher l’autogestion et traiter les obstacles. Spécialisation rigide → binôme et partage de compétences. Demande d’un manager en cours de Sprint → passer par le PO. Équipe trop grande → former de petites équipes autour du même produit.

### Cinq événements

| Événement         | Durée de référence           | But, participants et résultat                                                                                                                                                                                                                                                      |
| ----------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sprint**        | Durée fixe ≤ **1 mois**      | Contient tous les autres événements. Une Scrum Team crée un ou plusieurs Increments utilisables. Le suivant commence immédiatement.                                                                                                                                                |
| **Planning**      | **8 h max.** pour 1 mois     | Scrum Team, invités possibles. **Pourquoi** → Sprint Goal. **Quoi** → éléments choisis par les Developers. **Comment** → plan de réalisation, souvent en tâches d’une journée ou moins. Entrées du schéma : backlog ordonné, dernier Increment, capacité, performance passée, DoD. |
| **Daily**         | **15 min** chaque jour ouvré | Developers, même moment et même lieu. Inspecter le Sprint Goal et adapter le plan. PO et SM participent comme Developers s’ils travaillent activement sur le Sprint Backlog. Format libre, par exemple tableau de droite à gauche.                                                 |
| **Review**        | **4 h max.** pour 1 mois     | Scrum Team et parties prenantes clés. Faire examiner l’Increment, les progrès vers le Product Goal et le contexte. Discuter de la suite, ajuster le backlog et les prévisions.                                                                                                     |
| **Retrospective** | **3 h max.** pour 1 mois     | Scrum Team. Inspecter interactions, processus, outils et DoD. Choisir des améliorations de qualité et d’efficacité. Clôt le Sprint.                                                                                                                                                |

- **Repères pour deux semaines** (usages) **4 h de Planning, 2 h de Review, 1 h 30 de Retrospective**, Daily de 15 min. Exemple de Review de 90 min : rappel du but (10), démo réelle (30), retours (20), contexte (15), backlog et prévisions (15).
- **Pendant le Sprint**, préserver le Sprint Goal et la qualité. Affiner le Product Backlog au besoin. Les Developers peuvent renégocier le périmètre avec le PO. **Seul le PO peut annuler si le Sprint Goal devient obsolète.**
- **Refinement** = activité continue, pas un sixième événement. PO et Developers découpent, clarifient, estiment et ordonnent. Le PO clarifie et arbitre, les Developers dimensionnent. En haut, des éléments plus petits et précis. L’atelier hebdomadaire de 1–2 h ou ~10 % de la capacité est un repère d’usage.

### Trois artefacts et trois engagements

| Artefact            | Engagement                   | Contenu                                                                                                                                                                                                                       |
| ------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Product Backlog** | **Product Goal**             | Source unique du travail de la Scrum Team. Liste émergente et ordonnée (features, corrections, exigences non fonctionnelles, dette, essais). Atteindre ou abandonner le Product Goal avant de poursuivre le suivant.          |
| **Sprint Backlog**  | **Sprint Goal**              | Objectif unique + éléments sélectionnés + plan. Mis à jour par les Developers. Exemple : un étudiant peut réserver une salle de TP en ligne et recevoir un e-mail de confirmation.                                            |
| **Increment**       | **Definition of Done (DoD)** | Progrès concret, utilisable et compatible avec les Increments précédents. Livrable dès qu’il est utilisable. Un élément incomplet retourne au Product Backlog, reste hors de l’Increment livré ou présenté et compte 0 point. |

- **DoD** = niveau de qualité commun. Respecter la norme organisationnelle le cas échéant. Exemple Java du support **PR approuvée, tests JUnit verts, couverture JaCoCo ≥ 80 % sur code modifié, CI verte, zéro défaut bloquant ou critique dans SonarQube, critères acceptés, documentation et déploiement recette à jour**. Atelier **Now / Next / Future** : lister les conditions, classer en systématiques, abordables et à investir, puis faire évoluer la DoD à la rétrospective.
- **DoR** (*Definition of Ready*) = aide facultative à préparer un élément (format, critères, INVEST, estimation, dépendances, maquette selon besoin). **Critères d’acceptation** = conditions propres à une story.
- **Guide 2020** = une seule Scrum Team, trois responsabilités, autogestion, engagements explicites, ajout du **pourquoi** au Planning, Daily libre centré sur le Sprint Goal, langage moins prescriptif. Chaque Sprint vise un Increment utilisable dès le premier. L’équipe planifie et documente en continu selon les besoins.

[Pages 27 à 54](docs/AG-Slides-du-cours-complet.pdf#page=27)

## 3. Personnes et équipes

- **Autogestion.** Le management fixe le cap et les contraintes. L’équipe décide qui fait quoi, quand et comment. Les profils en **T** combinent expertise et compétences transversales. Les équipes **feature** livrent de bout en bout grâce aux compétences et à une architecture partagées. Les équipes **composant** génèrent des transferts lorsqu’un changement traverse plusieurs couches.
- **Délégation** (Appelo, Management 3.0). **Dire → vendre → consulter → s’accorder → conseiller → s’enquérir → déléguer**. Choisir le niveau pour chaque domaine et l’ajuster à la maturité et à la confiance.
- **Postures du SM** (Overeem). **Leader au service, facilitateur, coach, enseignant, mentor, leveur d’obstacles, agent du changement, manager de la culture et des limites.** Le coach aide à trouver une solution. Le mentor partage son expérience. Le facilitateur rend les échanges efficaces.
- **Motivation** (Pink). **Autonomie** dans le travail, **maîtrise** par l’apprentissage, **sens** par le but et le contact utilisateur. Les récompenses externes conviennent mieux aux tâches mécaniques. Le graphique de Weinberg illustre environ **40 % de temps perdu avec trois projets en parallèle**. Maintenir une cadence soutenable (principe 8). Repère XP du cours : 40 h par semaine, heures supplémentaires évitées deux semaines de suite.
- **Sécurité psychologique** (Edmondson). Pouvoir poser une question, avouer une erreur ou contredire sans humiliation ni sanction. Favorise la transparence. Le support cite Project Aristotle. Exemples d’accords à revoir en rétrospective **Daily à l’heure, terminer avant d’ouvrir du travail, relire chaque PR sous 24 h, discuter les idées avec respect**.

| Modèle             | Repères                                                                                                                                                                                                          |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tuckman**        | Formation → tension → normalisation → performance → dissolution. Le SM enseigne, coache ou médie, facilite, se met en retrait, puis aide à capitaliser. Un changement de composition peut relancer la formation. |
| **Lencioni**       | Absence de confiance → peur du conflit → manque d’engagement → évitement des responsabilités → inattention aux résultats.                                                                                        |
| **Speed Leas**     | Problème à résoudre → désaccord → compétition → croisade → guerre totale. Niveaux 1–2 : débat productif possible. Dès 3 : facilitation ou médiation centrée sur les faits et l’intérêt commun.                   |
| **Thomas-Kilmann** | Compétition, collaboration, compromis, évitement, accommodation.                                                                                                                                                 |

[Pages 55 à 66](docs/AG-Slides-du-cours-complet.pdf#page=55)

## 4. Product Backlog

### Vision, découpage et confirmation

- **SmartCampus ENSAM.** Les étudiants veulent voir les disponibilités, les enseignants réserver des amphis et des créneaux récurrents, la logistique bloquer des salles et suivre l’occupation, et l’administration anticiper l’affluence. **Product Goal** : 80 % des réservations en ligne sans intervention de la logistique d’ici juin 2027.
- **Vision** (elevator pitch de Moore) = cible + problème + solution + bénéfice + différenciation. Courte, partagée et affichée. Autres outils cités : Product Vision Board, Lean Canvas, Impact Mapping.
- **Lean Startup** (Ries) = **Construire → Mesurer → Apprendre**. Le **MVP** est la version la plus simple pour apprendre vite. Mesurer l’usage ou la conversion, puis persévérer ou pivoter. La Review permet d’inspecter une hypothèse.
- **Hiérarchie possible** : vision/objectifs → epics → features → stories → tâches. Thèmes, epics et features sont des conventions. Une story préparée doit tenir dans un Sprint. Une tâche peut détailler le travail technique.
- **User Story** « En tant que [rôle], je veux [action] afin de [bénéfice]. » **3 C** : carte, conversation, confirmation. Vérifier **INVEST** (indépendante, négociable, valeur, estimable, petite, testable). Une demande de base MySQL décrit un moyen. « Rapide » exige une condition mesurable. Un bloc réservation + annulation + rappels + statistiques appelle un découpage.
- **Tranches verticales.** Traverser les couches nécessaires à la valeur (interface, API, métier, données et tests). Taille pratique du support **1 à 3 jours de travail pour l’équipe**. **SPIDR** (Cohn) : *Spike* pour explorer, *Paths* par scénario, *Interfaces* par canal, *Data* par sous-ensemble, *Rules* par règle métier.
- **Story Mapping** (Patton). Horizontal = parcours, vertical = priorité. La première tranche horizontale traverse le parcours et forme le MVP. **DEEP** (Pichler et Cohn) = *Detailed appropriately*, *Estimated*, *Emergent*, *Prioritized*. Affiner le haut du backlog à mesure que le travail se rapproche.
- **Gherkin.** **Soit** le contexte, **Quand** l’action, **Alors** le résultat. Rédiger avec les Developers et testeurs avant ou pendant le Planning. P. 74 : TP-12 libre de 14 h à 16 h → réserver ce créneau → confirmation et e-mail. TP-12 réservée de 14 h à 16 h → demander 15 h–17 h → refus et « Créneau indisponible ». Les scénarios peuvent devenir des tests d’acceptation.

### Estimation et priorisation

- **Story points** = effort + complexité + incertitude, évalués relativement à une story de référence (p. ex. 3 points). Échelle du cours **0, ½, 1, 2, 3, 5, 8, 13, 20, 40, 100**. Au-delà de 13 ou 20, envisager un découpage. « ? » pour une information manquante, tasse pour une pause. Les Developers estiment.
- **Planning Poker** (Grenning, Cohn). Le PO présente → vote secret → révélation simultanée → justifier les extrêmes → échanger et revoter (repère 2–3 tours). La révélation simultanée limite l’ancrage.
- **Autres estimations.** T-shirt sizing pour les epics et roadmaps (XS–XL). **Affinity Estimation** pour regrouper les tailles proches. **Magic Estimation** pour placer et déplacer silencieusement les cartes, marquer celles qui bougent, puis en discuter avec le PO. **#NoEstimates** pour découper en tailles comparables et prévoir par le débit.

| Outil               | Utilisation                                                                                                                                                                                                                                                                       |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MoSCoW**          | *Must* indispensable à cette release, *Should* important avec contournement, *Could* si capacité, *Won’t have this time* exclu de cette release. Repère DSDM : **Must ≤ 60 % de l’effort de la release**. Le rang à l’intérieur de chaque catégorie se décide séparément.         |
| **Valeur / effort** | Valeur haute et effort faible → *quick wins*. Valeur et effort hauts → planifier ou découper. Valeur et effort faibles → utiliser une capacité restante. Valeur faible et effort haut → écarter ou reconsidérer. PO et parties prenantes estiment la valeur, Developers l’effort. |
| **WSJF**            | `Coût du retard = valeur métier + criticité temporelle + réduction du risque ou opportunité`. `WSJF = coût du retard ÷ taille`. Ordre par score décroissant.                                                                                                                      |
| **Kano**            | Basique (absence décevante), performance (satisfaction augmente avec le niveau), enchantement (surprise qui peut devenir un attendu).                                                                                                                                             |
| **Buy a Feature**   | Tarifer selon l’effort, donner un budget fictif inférieur au coût total, faire acheter seuls ou en commun, puis discuter des achats et des sujets délaissés.                                                                                                                      |

| WSJF du support        | Coût du retard | Taille |   Score |
| ---------------------- | -------------: | -----: | ------: |
| Confirmation e-mail    | 5 + 3 + 2 = 10 |      2 | **5,0** |
| Réservation en ligne   | 8 + 8 + 5 = 21 |      8 |     2,6 |
| Tableau de bord        | 5 + 2 + 3 = 10 |      8 |     1,3 |
| Prédiction d’affluence | 3 + 1 + 8 = 12 |     13 |     0,9 |

- **Cône d’incertitude.** L’estimation initiale peut illustrativement s’écarter d’un facteur quatre dans les deux sens. Réviser en Review avec le retour réel, annoncer une fourchette ou une probabilité.
- **Contrat agile.** Fixer budget et délai, ajuster le périmètre par la priorité. Exemples du support : remplacer un besoin non commencé par un autre de taille égale, réordonner à chaque Sprint, demander une livraison supplémentaire ou arrêter avec une indemnité convenue. Exemple de clause « Money for nothing, change for free ».

[Pages 67 à 92](docs/AG-Slides-du-cours-complet.pdf#page=67)

## 5. Pilotage et amélioration continue

### Suivre et prévoir

| Indicateur        | Lecture                                                                                                                                                                                                                                                                                                                                                    |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tableau Scrum** | Vue du Sprint Backlog tenue par les Developers. Le schéma montre le Sprint Goal au-dessus des stories et des colonnes À faire → En cours (3 sujets max. dans l’exemple) → Revue/test → Terminé (DoD). Physique ou numérique.                                                                                                                               |
| **Burndown**      | Travail restant dans le Sprint (points ou tâches). Au-dessus de la tendance : examiner le retard possible. Dessous : avance possible. Plateau : examiner blocages, taille des stories ou fin de Sprint en mini-cascade. Remontée : vérifier les ajouts. Zéro très tôt : revoir capacité ou estimation, convenir avec le PO si un élément peut être ajouté. |
| **Burnup**        | Terminé cumulé et périmètre total. Les changements de portée se voient sur la seconde courbe. La rencontre correspond à l’achèvement de la portée prévue. Support de discussion en Review.                                                                                                                                                                 |
| **Vélocité**      | Somme des points des éléments conformes à la DoD sur un Sprint. Un élément à 90 % vaut 0. Aide à prévoir et discuter des variations au sein d’une équipe. La loi de **Goodhart** explique l’inflation des points si la mesure devient une cible. Les échelles diffèrent entre équipes.                                                                     |

**Prévision de release donnée p. 91.** Reste **120 points**. Vélocités récentes **22, 18, 21**. Optimiste `⌈120 ÷ 22⌉ = 6`. Prudente `⌈120 ÷ 18⌉ = 7`. À deux semaines par Sprint, **12 à 14 semaines**. Arrondir au Sprint supérieur et réviser avec de nouvelles observations.

**Applications du TD.** Capacité = disponibilité future en jours-personnes. Vélocité = points terminés observés. Pour la même équipe en conditions comparables, `prévision = vélocité historique ÷ capacité historique × capacité future`. Lecture du burndown en cas d’ajout seul : `terminé = initial + ajouté − restant`, par exemple `40 + 7 − 8 = 39` points. [Compléments de pilotage](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

### Améliorer le travail

1. **Rétrospective** (Derby et Larsen) **ouvrir → collecter → comprendre → décider → clore**. Produire **1 à 3 actions SMART** et les suivre au prochain Sprint.
2. **Formats.** *Start / Stop / Continue*. *Starfish* = Keep, More, Less, Stop, Start, avec réflexion individuelle → regroupement → vote → actions. *Sailboat* = vent (aides), ancres (freins), rochers (risques), île (objectif). *4L* = Liked, Learned, Lacked, Longed for.
3. **5 pourquoi.** Remonter du symptôme à une cause systémique sur laquelle agir. Exemple p. 101 : releases tardives → régression de trois jours → tests manuels → aucun test automatisé → DoD sans test automatisé → manque de formation au TDD. Ajouter une exigence de tests à la DoD et planifier un atelier puis l’automatisation des scénarios critiques.
4. **Dette technique** (Cunningham). Un raccourci crée des « intérêts » en ralentissant les futurs changements et peut masquer du travail dans un élément qui semble terminé. DoD exigeante, dette visible dans le backlog, refactoring continu, règle du boy-scout, mesure (p. ex. SonarQube) et discussion en rétrospective.
5. **Zombie Scrum**. Quatre symptômes : utilisateurs absents, Increments rarement ou jamais livrés, rétrospectives sans effets et décisions imposées. Rétablir le retour utilisateur, la qualité livrable, les actions suivies et l’autogestion.

[Pages 93 à 103](docs/AG-Slides-du-cours-complet.pdf#page=93)
