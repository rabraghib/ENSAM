# Guide approfondi des méthodes agiles

**Examen · ENSAM Casablanca · IAGI · Pages 1 à 103 du PDF**

SmartCampus doit permettre à un étudiant de trouver une salle libre, de la réserver et de recevoir une confirmation. Comment savoir quoi livrer d’abord ? Que faire si la réservation échoue pendant un Sprint ? Comment annoncer une date de release crédible ? Le guide suit les décisions de l’équipe pour expliquer les notions du cours.

Le périmètre se termine à **« Zombie Scrum et autres anti-patterns »**, page **103 du PDF** (diapositive imprimée **102**). La couverture explique le décalage. Le support annonce **24 h** de module, dont 10 h de cours, 6 h de TD, 6 h de TP et 2 h d’évaluation écrite (QCM, études de cas et exercice de planification). [Présentation du cours, p. 1 à 5](docs/AG-Slides-du-cours-complet.pdf#page=1)

| Chapitre | Ce que tu sauras faire |
| --- | --- |
| [1. Fondements de l’agilité](#1-fondements-de-lagilité) | Choisir un cycle à partir de l’incertitude et du coût du retour tardif. |
| [2. Scrum en pratique](#2-scrum-en-pratique) | Associer décisions, événements et artefacts, puis traiter les imprévus. |
| [3. Personnes et équipes](#3-personnes-et-équipes) | Favoriser l’autogestion et intervenir selon le problème de l’équipe. |
| [4. Du besoin au Product Backlog](#4-du-besoin-au-product-backlog) | Passer de la vision aux stories, aux critères et à un ordre argumenté. |
| [5. Pilotage et amélioration](#5-pilotage-et-amélioration) | Lire les graphiques, calculer une fourchette et améliorer la façon de travailler. |
| [Exercices de révision](#exercices-de-révision) | Tester ta compréhension avec des cas et des corrigés. |

Pour retrouver rapidement une définition ou une formule, utiliser la [fiche de révision](FICHE-DE-REVISION.md).

## 1. Fondements de l’agilité

### Pourquoi le logiciel se prête mal à un plan figé

Le logiciel est **immatériel** (on voit son état réel surtout à l’exécution), **changeant** (marché, utilisateurs et contraintes évoluent), **complexe** (les composants interagissent) et **créatif** (chaque produit appelle des choix de conception). Une équipe peut terminer l’interface de réservation et découvrir à l’intégration que la source officielle des disponibilités se rafraîchit trop lentement. Un écran qui semble terminé et un parcours utilisable donnent des informations différentes sur le risque réel.

La crise du logiciel conduit à la conférence de **Garmisch en 1968**, que le support associe à la naissance du génie logiciel. Dans *No Silver Bullet*, **Fred Brooks** souligne qu’aucune technique seule ne résout la complexité essentielle. Le graphique du cours illustre la baisse du coût du matériel depuis les années 1960 et la part croissante du logiciel. Sur le cycle de vie de 10 à 15 ans présenté, la maintenance corrective et évolutive pèse le plus lourd. Livrer tôt, tester souvent et garder le code modifiable réduisent les conséquences d’une erreur découverte tard.

| Échec étudié | Ce qui s’est passé | Leçon |
| --- | --- | --- |
| Mariner 1 (1962) | Une formule de guidage mal transcrite conduit à la destruction de la sonde peu après le lancement. | Vérifier les hypothèses et tester les calculs tôt. |
| Ariane 5 vol 501 (1996) | Une conversion numérique dans du code réutilisé provoque un dépassement, puis une explosion environ 40 s après le décollage. | Revalider le code dans son nouveau contexte et traiter les exceptions. |
| Therac-25 (1985–1987) | Des conditions de concurrence entraînent des surdoses mortelles. | Tester les scénarios critiques avec les experts métier. |
| Bogue de l’an 2000 | L’année sur deux chiffres entraîne des coûts importants de mise en conformité. | Examiner les limites de la représentation des données. |

**CHAOS Report 2015.** Le graphique montré en cours compare environ 10 000 projets logiciels sur la période 2011–2015. Un résultat réussi est livré à temps, dans le budget et satisfait le besoin. Un projet contesté dépasse le délai ou le budget, ou reste incomplet. Un échec correspond à une annulation ou à une absence d’usage. L’écart est présenté comme plus net sur les grands projets. La méthodologie propriétaire invite à interpréter les chiffres comme les résultats de cette illustration.

| Approche | Réussi | Contesté | Échoué |
| --- | ---: | ---: | ---: |
| Agile | 39 % | 52 % | 9 % |
| Cascade | 11 % | 60 % | 29 % |

### Choisir un cycle de développement

Le **SDLC** (`Software Development Life Cycle`) couvre analyse des besoins, conception, implémentation, tests, déploiement et maintenance. Un modèle de processus organise ces activités dans le temps. Il détermine notamment quand le métier pourra inspecter le résultat.

| Modèle du cours | Fonctionnement | Quand le considérer |
| --- | --- | --- |
| **Cascade** (Royce, 1970) | Les phases se succèdent. Chaque livrable est validé avant la phase suivante. Le retour client et les tests intégrés arrivent tard, d’où l’effet tunnel. | Besoins stables, technique maîtrisée, jalons de validation explicites. |
| **Cycle en V** | Les tests se préparent dès la conception. Exigences ↔ acceptation, spécifications ↔ tests système, conception générale ↔ intégration, conception détaillée ↔ tests unitaires. Le codage est au creux du V. | Traçabilité et vérification importantes, notamment dans des systèmes critiques. Le logiciel intégré reste visible tard. |
| **Itératif** | La spirale de Boehm (1988) et le processus unifié illustrent des modèles situés entre familles prédictive et adaptative. | Organiser l’apprentissage et le travail en plusieurs boucles. |
| **Adaptatif** | La planification évolue à partir de livraisons utilisables et des retours. | Besoins ou moyens incertains, produit livrable par petites tranches. |

**Incrémental** signifie ajouter une partie utilisable. Le schéma du cours enchaîne recherche, puis réservation, puis paiement. **Itératif** signifie raffiner une version à chaque cycle. L’analogie de la Joconde consiste à esquisser le tableau entier, puis préciser les détails. L’agilité combine l’ajout de valeur et le raffinement à partir des retours.

Dans le **triangle prédictif**, le périmètre est fixé et on estime le coût et le délai. Dans le **triangle adaptatif**, une cadence et une équipe stables aident à maîtriser le coût et le délai. Le périmètre varie en fonction des priorités et de l’apprentissage. La qualité reste une contrainte dans les deux cas. Un Sprint court donne un point d’observation plus tôt et réduit la durée pendant laquelle un choix peut rester sans retour.

**Application du TD sur la livraison précoce.** Quatre fonctionnalités rapportent 40, 25, 15 et 10 kMAD par mois chacune. Si elles sortent toutes au mois 12, le gain cumulé jusqu’au mois 18 vaut `(40 + 25 + 15 + 10) × 6 = 540 kMAD`. Si elles sortent aux mois 3, 6, 9 et 12, il vaut `40 × 15 + 25 × 12 + 15 × 9 + 10 × 6 = 1 095 kMAD`. L’écart vient du temps pendant lequel la valeur est disponible. L’exercice suppose que les fonctionnalités sont suffisamment indépendantes et produisent le gain prévu dès leur sortie, sans compter leurs coûts de mise en service. [Exemple du TD dans le cours en ligne](docs/E-Learning/01-chapitre-1-pourquoi-agilite.html)

### Diagnostiquer la complexité et observer le résultat

La **matrice de Stacey** croise l’accord sur les exigences (« quoi ») et la certitude technologique (« comment »). Les situations deviennent plus difficiles à prévoir quand on s’éloigne de l’accord et de la certitude. Le support rapproche cette lecture de Cynefin.

- **Simple.** La marche à suivre est connue. Appliquer et vérifier une procédure, par exemple un export déjà défini.
- **Compliqué.** Des experts peuvent analyser le problème, par exemple les correspondances entre deux formats de données.
- **Complexe.** Le résultat émerge de plusieurs inconnues. Faire un essai observable puis ajuster. Par exemple, proposer la réservation à quelques groupes pour comprendre leurs usages réels.
- **Chaotique.** Agir pour stabiliser la situation, puis réexaminer les causes. Par exemple, rétablir d’abord un moyen de réserver pendant une panne.

Un **processus défini** attend des sorties reproductibles à partir des mêmes entrées et se prête à un plan détaillé. L’**empirisme** fonde les décisions sur l’expérience et l’observation. Dans l’exemple du thermostat, **transparence** donne accès à la température réelle, **inspection** détecte l’écart par rapport à 21 °C et **adaptation** ajuste le chauffage ou le refroidissement. Sur SmartCampus, rendre visible l’usage effectif de la réservation, examiner où les personnes abandonnent et modifier le parcours.

### Lire le Manifeste dans les décisions du projet

En 2001, **17 praticiens** se réunissent à **Snowbird** (Utah) et formulent ce que leurs démarches ont en commun. Les diapositives citent notamment Kent Beck, Ward Cunningham, Ron Jeffries, Ken Schwaber, Jeff Sutherland et Mike Beedle. Le Manifeste exprime des préférences. Les éléments de la deuxième colonne gardent leur utilité.

| Priorité du Manifeste | Autre élément utile | Application |
| --- | --- | --- |
| Individus et interactions | Processus et outils | Parler du conflit de créneau avec la logistique, puis conserver l’accord dans le tableau. |
| Logiciel opérationnel | Documentation exhaustive | Faire essayer une réservation réelle et documenter ce qu’il faut pour l’utiliser et la maintenir. |
| Collaboration avec le client | Négociation contractuelle | Revoir le périmètre après avoir observé l’usage avec les étudiants et la logistique. |
| Adaptation au changement | Suivi d’un plan | Réordonner selon une contrainte découverte pendant les essais. |

| Principe | Traduction concrète |
| --- | --- |
| 1. Satisfaire le client tôt et régulièrement | Mettre le parcours essentiel à disposition dès qu’il est utilisable. |
| 2. Accueillir les changements | Examiner une règle tardive, sa valeur et son ordre. |
| 3. Livrer fréquemment | Se donner des cycles courts pour recueillir des retours. |
| 4. Collaborer chaque jour entre métier et technique | Clarifier le quota de réservation avec la logistique pendant la réalisation. |
| 5. Soutenir les personnes motivées | Donner accès aux utilisateurs, aux environnements et aux décisions. |
| 6. Favoriser la conversation directe | Résoudre une ambiguïté lors d’un échange et partager la décision utile. |
| 7. Mesurer par le logiciel opérationnel | Observer qu’un étudiant peut réserver et recevoir sa confirmation. |
| 8. Tenir un rythme soutenable | Ajuster le volume à la disponibilité de l’équipe. |
| 9. Entretenir l’excellence technique | Tester et simplifier régulièrement le code. |
| 10. Cultiver la simplicité | Éviter du travail qui ne sert pas encore le parcours essentiel. |
| 11. Laisser l’équipe s’organiser | Laisser émerger les choix de conception chez les personnes qui réalisent. |
| 12. Réfléchir régulièrement et s’adapter | Essayer une amélioration sur un Sprint et en inspecter l’effet. |

Le **panorama historique** situe Takeuchi et Nonaka en 1986, DSDM en 1994, Scrum en 1995, XP en 1999, le Manifeste en 2001, Lean Software Development en 2003, le Kanban logiciel en 2007, DevOps en 2009, la première édition du Scrum Guide en 2010, SAFe en 2011 et le Guide 2020. Les méthodes répondent à des besoins différents. Scrum organise la livraison empirique. XP privilégie TDD, binôme et intégration continue. DSDM emploie MoSCoW et le timeboxing. FDD (De Luca et Coad, 1997) avance par fonctionnalités et modèle métier. Crystal (Cockburn, années 1990) adapte la méthode à la taille et à la criticité. Le Lean Software Development (Poppendieck) vise la valeur et les gaspillages. Kanban (Anderson) rend le flux visible et le régule. Le support donne comme combinaison Scrum, pratiques XP et tableau Kanban.

L’**oignon agile** va de l’extérieur au centre par **outils → pratiques → processus → principes → valeurs → état d’esprit**. Tenir un Daily offre une occasion d’adapter le plan. Le rituel devient utile lorsque les Developers parlent franchement de ce qui bloque et décident comment agir. L’état d’esprit de croissance de **Carol Dweck** traite les capacités comme développables et les erreurs comme des occasions d’apprendre. Dans un état d’esprit fixe, l’erreur menace l’image que l’on a de ses capacités.

[Pourquoi l’agilité, p. 6 à 26](docs/AG-Slides-du-cours-complet.pdf#page=6)

## 2. Scrum en pratique

### Comprendre le cadre et les décisions de l’équipe

Scrum est un **cadre léger, volontairement incomplet**, pour générer de la valeur dans un problème complexe. Son nom rappelle la mêlée de rugby (Takeuchi et Nonaka, 1986). Schwaber et Sutherland le présentent en 1995. La **pensée Lean et l’empirisme** guident l’organisation du travail. La transparence donne à chacun une base commune, l’inspection découvre les écarts et l’adaptation permet de réagir au plus tôt. Les cinq valeurs **CFORE** (courage, focus, ouverture, respect et engagement) rendent les piliers possibles. Par exemple, l’ouverture permet de signaler une difficulté, le respect d’en parler sans jugement et le focus de revenir au Sprint Goal.

La **Scrum Team** est une équipe unique, pluridisciplinaire, autogérée et généralement de dix personnes ou moins. Elle réunit les compétences nécessaires pour créer, vérifier, maintenir et faire évoluer le produit. Pour un produit plus grand, plusieurs petites équipes peuvent partager le Product Goal, le Product Backlog et le Product Owner.

| Responsabilité | Ce qu’elle décide ou garantit | Exemple SmartCampus |
| --- | --- | --- |
| **Product Owner (PO)** | Maximise la valeur. Exprime le Product Goal, clarifie et ordonne les éléments, et rend le backlog visible et compris. Une personne assume la responsabilité et peut déléguer certaines activités. | Placer la réservation réelle avant une fonction secondaire et expliquer l’arbitrage au métier. |
| **Developers** | Estiment, sélectionnent le travail, créent et adaptent le Sprint Backlog, appliquent la DoD et se tiennent mutuellement responsables. Toutes les compétences contribuant à l’Increment sont concernées. | Déterminer ce que l’équipe peut terminer et prévoir les tests de chevauchement et la revue. |
| **Scrum Master (SM)** | Établit Scrum et aide la Scrum Team à devenir plus efficace. Coache l’autogestion, fait lever les obstacles, veille aux événements et accompagne le PO et l’organisation. | Aider le PO à rendre une story claire et traiter des attentes répétées d’accès en recette. |

Un PO « proxy » sans mandat multiplie les allers-retours. Donner à la personne qui porte le backlog la capacité de décider. Un SM qui assigne systématiquement les tâches réduit l’autogestion. Il peut demander à l’équipe comment elle souhaite se répartir le travail et l’aider à lever ses contraintes. Un SM réduit à la logistique des réunions peut recentrer son action sur les obstacles systémiques. Le binôme et le partage de compétences réduisent l’effet des spécialisations rigides. Une demande d’un manager en cours de Sprint se traite avec le PO et le backlog.

### Suivre les cinq événements

```mermaid
flowchart LR
    PB["Product Backlog<br/>Product Goal"] --> P["Sprint Planning"]
    P --> SB["Sprint Backlog<br/>Sprint Goal"]
    SB --> S["Travail du Sprint<br/>Daily et adaptations"]
    S --> I["Increment utilisable<br/>Definition of Done"]
    I --> R["Sprint Review<br/>Inspection du produit"]
    R --> PB
    R --> T["Sprint Retrospective<br/>Amélioration du travail"]
    T --> P
```

| Événement | Ce qu’on inspecte ou décide | Participants et durée |
| --- | --- | --- |
| **Sprint** | Transforme des idées en Increment utilisable. Contient les autres événements. Le prochain Sprint suit immédiatement. | Scrum Team. Durée fixe d’un mois ou moins. |
| **Sprint Planning** | **Pourquoi** le Sprint a de la valeur et quel est son but. **Quoi** inclure. **Comment** réaliser. Les Developers élaborent le plan, souvent avec des tâches d’une journée au plus. | Scrum Team et invités possibles. **8 h max.** pour un Sprint d’un mois. |
| **Daily Scrum** | Examine les progrès vers le Sprint Goal et adapte le plan. Le format appartient aux Developers. Par exemple, parcourir de droite à gauche pour aider les cartes proches de « Terminé ». | Developers. **15 min** chaque jour ouvré au même moment et au même endroit. PO et SM participent comme Developers s’ils travaillent activement sur les éléments du Sprint Backlog. |
| **Sprint Review** | Inspecte le résultat et les progrès vers le Product Goal, puis ajuste la suite. Les parties prenantes apportent feedback et contexte. | Scrum Team et parties prenantes clés. **4 h max.** pour un mois. |
| **Sprint Retrospective** | Inspecte les personnes, interactions, processus, outils et DoD, puis choisit des améliorations. Clôt le Sprint. | Scrum Team. **3 h max.** pour un mois. |

Dans le **Planning**, le diagramme prend comme entrées le Product Backlog ordonné, le dernier Increment, la capacité prévue, la performance passée et la DoD. Le résultat réunit le Sprint Goal, les éléments sélectionnés et le plan d’action. Le PO explique la valeur et les Developers choisissent ce qu’ils pensent pouvoir terminer. Les événements créent une régularité et limitent les réunions additionnelles. Une timebox fixe une durée maximale.

Pour **deux semaines**, 4 h de Planning, 2 h de Review et 1 h 30 de Retrospective sont des repères d’usage du support. Le Daily reste de 15 minutes. Le schéma de dix jours illustre le Planning au départ, un travail et un affinage continus, puis Review et Retrospective à la fin. Le **refinement** est une activité continue. L’équipe découpe, précise, estime et ordonne à mesure qu’elle apprend. Un atelier d’une à deux heures par semaine ou environ 10 % de la capacité sont des repères d’usage. Le PO clarifie le besoin et arbitre. Les Developers dimensionnent.

**Review en 90 minutes.** Rappeler le Sprint Goal (10 min), faire essayer l’Increment conforme à la DoD (30 min), recueillir le retour (20 min), examiner les changements de marché, budget ou calendrier (15 min), puis ajuster le backlog et la prévision (15 min). Le support présente aussi une facilitation en **introduction → inspection → adaptation → clôture**. Dans les deux cas, les retours débouchent sur une conversation sur la suite du produit.

### Relier les artefacts à leurs engagements

| Artefact | Engagement | Ce qu’il rend vérifiable |
| --- | --- | --- |
| **Product Backlog** | **Product Goal** | La liste émergente et ordonnée de tout le travail produit, dont fonctionnalités, corrections, dette, exigences non fonctionnelles et explorations. Le Product Goal donne un état futur. Il est atteint ou abandonné avant d’en poursuivre un autre. |
| **Sprint Backlog** | **Sprint Goal** | Pourquoi ce Sprint compte, quels éléments sont sélectionnés et comment les Developers pensent les réaliser. Ils actualisent le plan à mesure qu’ils apprennent. |
| **Increment** | **Definition of Done (DoD)** | Un résultat utilisable et compatible avec les précédents. La DoD décrit le niveau de qualité requis pour le considérer terminé. |

« Terminer les US-12, US-15, US-16 et US-18 » décrit un volume. « Un étudiant peut réserver une salle de TP en ligne et reçoit un e-mail de confirmation » donne un résultat métier observable. L’équipe peut ajuster les éléments précis du Sprint en préservant cet objectif. Plusieurs Increments peuvent être créés dans le même Sprint. Un Increment peut être livré avant la Review. Un élément qui ne satisfait pas la DoD retourne au Product Backlog et reste hors de l’Increment livré ou présenté.

Dans l’exemple **DoD Java** du support, la PR est approuvée, les tests JUnit 5 passent, la couverture JaCoCo atteint 80 % sur le code modifié, la CI est verte, SonarQube ne relève aucun défaut bloquant ou critique, les critères sont validés, la documentation est à jour et l’Increment est en recette. Les critères d’acceptation précisent le comportement d’une **story**. La DoD s’applique à **tous** les éléments. Si l’organisation a un standard, l’équipe s’appuie dessus. L’atelier **Now / Next / Future** liste les conditions de livraison, les classe entre systématiques, abordables et nécessitant un investissement, puis fait progresser la DoD en rétrospective.

La **Definition of Ready (DoR)** est une aide facultative à la conversation d’affinage. La story est compréhensible, respecte INVEST et tient dans le Sprint. Ses critères et ses dépendances sont connus, l’estimation a été discutée et une maquette est disponible si nécessaire. Si ces éléments manquent, les clarifier au lieu de transformer la DoR en procédure de validation rigide.

### Réagir à une demande ou un blocage

Au quatrième jour, une attente d’accès retarde la réservation. Les Developers montrent le blocage au Daily, examinent si le Sprint Goal reste atteignable, puis discutent du problème en détail après la réunion. Le SM peut aider à lever l’obstacle. Avec le PO, les Developers peuvent reporter un filtre secondaire et préserver le parcours de réservation. Le périmètre peut évoluer si le Sprint Goal reste protégé et que la qualité ne diminue pas. **Seul le PO peut annuler** le Sprint si le Sprint Goal devient obsolète.

| Dimension | Repère 2017 | Repère 2020 utilisé au cours |
| --- | --- | --- |
| Équipe | Development Team dans la Scrum Team. | Une Scrum Team avec des Developers. |
| Organisation | Auto-organisation du qui et du comment. | Autogestion du qui, quoi, quand et comment. |
| Responsabilités | Trois rôles. | Trois responsabilités et trois engagements explicites. |
| Planning | Quoi et comment. | Pourquoi, quoi, comment. |
| Daily | Trois questions recommandées. | Format libre centré sur le Sprint Goal. |
| Langage | Plus prescriptif et orienté logiciel. | Moins prescriptif et applicable à d’autres produits. |

Chaque Sprint vise un Increment utilisable dès le premier. La planification et la documentation restent des activités continues, ajustées à ce qui aide l’équipe. La vélocité sert à prévoir au sein d’une équipe.

[Le framework Scrum, p. 27 à 54](docs/AG-Slides-du-cours-complet.pdf#page=27)

## 3. Personnes et équipes

### Donner les décisions de travail aux personnes qui les réalisent

Le management fixe le cap et les contraintes. Une équipe **autogérée** décide qui fait quoi, quand et comment, dans le cadre du Product Goal, de la DoD et des timeboxes. Une **équipe feature** peut livrer de bout en bout. Des **équipes composant** répartissent les couches. Une réservation peut ainsi attendre l’interface, l’API, le métier et les données. Réunir les compétences autour d’une fonctionnalité réduit les transferts, à condition de maintenir une qualité d’architecture partagée. Un profil en **T** apporte une spécialité profonde et des compétences voisines pour aider ailleurs.

Le **Delegation Board** de Management 3.0 (Jurgen Appelo) rend visible le niveau de décision pour chaque domaine.

| Niveau | Qui décide |
| --- | --- |
| 1. Dire | Le manager décide et annonce. |
| 2. Vendre | Le manager décide et explique pour convaincre. |
| 3. Consulter | Le manager écoute puis décide. |
| 4. S’accorder | Manager et équipe décident ensemble. |
| 5. Conseiller | Le manager conseille, l’équipe décide. |
| 6. S’enquérir | L’équipe décide puis informe le manager. |
| 7. Déléguer | L’équipe décide de façon autonome. |

Une équipe peut choisir seule l’organisation des revues et prendre une décision partagée sur un sujet qui touche plusieurs équipes. La progression dépend de la maturité et de la confiance.

### Accompagner l’équipe selon la situation

| Posture du Scrum Master | Exemple |
| --- | --- |
| **Leader au service** | Obtenir l’accès aux utilisateurs pour que l’équipe travaille à partir de faits. |
| **Facilitateur** | Structurer les échanges lors d’un désaccord et faire formuler la décision. |
| **Coach** | Poser des questions pour aider l’équipe à découvrir sa manière de traiter une file de revues. |
| **Enseignant** | Expliquer le Sprint Goal et la DoD à une nouvelle équipe. |
| **Mentor** | Partager une expérience de découpage d’une réservation en petites stories. |
| **Leveur d’obstacles** | Faire progresser un blocage lié à l’environnement de recette. |
| **Agent du changement** | Travailler avec l’organisation sur une file de validation systématique. |
| **Manager de la culture et des limites** | Faire vivre les accords de travail et les conditions d’un événement productif. |

Les huit postures viennent du modèle de Barry Overeem. Le schéma de compétences d’Adkins et Spayd associe enseignement, mentorat, coaching et facilitation, avec des domaines de maîtrise technique, métier ou transformation. Le choix de la posture répond au problème rencontré.

**Motivation selon Pink.** L’autonomie donne la main sur l’organisation, la maîtrise permet de progresser et le sens rattache le travail à la valeur utilisateur. Les récompenses externes peuvent aider sur des tâches mécaniques. Le cours alerte sur leur usage pour le travail complexe ou créatif. L’illustration de **Weinberg** fait passer le temps perdu en changements de contexte de 0 %, 20 %, 40 %, 60 % à 75 % pour un à cinq projets simultanés. Avec trois projets, il reste environ 20 % du temps par projet. Favoriser des équipes stables et un Sprint Goal commun.

Le **rythme soutenable** du principe 8 doit pouvoir durer. Les heures supplémentaires prolongées épuisent et augmentent défauts et dette. Le support cite le repère XP de 40 h par semaine et d’éviter deux semaines d’heures supplémentaires consécutives.

### Comprendre la dynamique et traiter les désaccords

| Étape de Tuckman | Situation typique | Accompagnement |
| --- | --- | --- |
| **Formation** | Objectif encore flou, dépendance au leader. | Enseigner et clarifier. |
| **Tension** | Conflits et remise en cause. | Coacher et faciliter une médiation si nécessaire. |
| **Normalisation** | Règles communes et accords de travail. | Faciliter. |
| **Performance** | Autonomie et confiance. | Laisser davantage de place à l’équipe. |
| **Dissolution** | Fin et transmission. | Capitaliser et célébrer. |

La tension aide à faire émerger des accords. Un changement de composition peut relancer la formation. La **sécurité psychologique** (Edmondson, 1999, illustrée aussi par Project Aristotle) permet de poser une question, contredire ou signaler une erreur sans crainte d’humiliation. Elle rend possible la transparence. Des **accords de travail** concrets sont un Daily qui commence à l’heure, terminer avant d’entamer une nouvelle carte, une PR relue sous 24 h, porter la critique sur les idées et revoir les accords en rétrospective.

**Application au feedback.** Décrire la **situation**, le **comportement observable**, l’**impact**, puis formuler une **demande**. « Hier, les critères de conflit manquaient dans la story au moment de demander la revue. La PR a attendu une clarification. Peux-tu joindre ces critères à la prochaine demande ? » [Exemple de feedback dans le cours en ligne](docs/E-Learning/03-chapitre-3-personnes-equipes-agiles.html)

**Lencioni** part du manque de confiance. Il mène à la peur du conflit, au manque d’engagement, à l’évitement des responsabilités puis à l’inattention aux résultats collectifs. Les valeurs Scrum favorisent une discussion ouverte et un engagement partagé. **Speed Leas** distingue problème à résoudre, désaccord, compétition, croisade et guerre totale. Les deux premiers niveaux peuvent être constructifs. À partir de la compétition, revenir aux faits et à l’intérêt commun avec facilitation ou médiation. **Thomas-Kilmann** propose cinq styles de réponse : compétition, collaboration, compromis, évitement et accommodation.

**Cas.** Le Daily devient un compte rendu au manager et dure 35 minutes. Les Developers peuvent reprendre l’animation, parcourir les cartes proches de « Terminé », décider de l’ajustement utile au Sprint Goal et déplacer la discussion détaillée après les 15 minutes.

[Personnes et équipes agiles, p. 55 à 66](docs/AG-Slides-du-cours-complet.pdf#page=55)

## 4. Du besoin au Product Backlog

### Formuler la valeur pour chaque utilisateur

Le support situe **SmartCampus ENSAM** comme une application Web de réservation de salles de TP, amphithéâtres et équipements comme les imprimantes 3D du FabLab. La vision donne une direction commune à des utilisateurs qui ont des attentes différentes.

| Persona du support | Besoin |
| --- | --- |
| Étudiant | Voir les disponibilités en temps réel pour réserver une salle ou un équipement. |
| Enseignant | Réserver des amphithéâtres pour rattrapages et soutenances, parfois de façon récurrente. |
| Responsable logistique | Suivre l’occupation et bloquer une salle pendant une maintenance. |
| Administration | Piloter l’usage des locaux et anticiper l’affluence. |

L’**elevator pitch** de Geoffrey Moore associe une cible, un problème, une catégorie de solution, un bénéfice et une différenciation. Pour les étudiants et enseignants qui perdent du temps à chercher un créneau, SmartCampus affiche les disponibilités et permet de confirmer la réservation au même endroit. La comparaison avec les réservations par e-mail et registre papier précise le bénéfice. Le **Product Goal** en constitue une étape mesurable : **d’ici juin 2027, 80 % des réservations de salles et d’équipements s’effectuent en ligne sans intervention de la logistique**. Le support cite aussi Product Vision Board, Lean Canvas et Impact Mapping. Afficher la vision et s’en servir pour examiner les demandes.

**Lean Startup (Ries).** Transformer une idée en hypothèse, puis **construire → mesurer → apprendre**. Le **MVP** est la version la plus simple pour apprendre rapidement. Exemple : tester sur quelques salles si une réservation Web réduit les recours au service logistique. Mesurer l’usage ou le taux de conversion et recueillir des retours à la Review. Persévérer si les observations soutiennent l’hypothèse. Pivoter si elles conduisent vers une autre solution.

### Passer d’une idée à des stories utilisables

Un **PBI** est un élément du Product Backlog. Les **thèmes**, **epics** et **features** structurent le travail selon des conventions adaptées au projet. Une hiérarchie possible est **vision et Product Goal → epic Réservations → feature Réserver un créneau → story Réserver une salle de TP → tâches** (interface, service, test, documentation). Une story suffisamment préparée tient dans un Sprint. Les tâches représentent le travail de réalisation.

Une **User Story** exprime un besoin depuis le point de vue de l’utilisateur. Le modèle **« En tant que [rôle], je veux [action], afin de [bénéfice] »** garde ensemble le besoin et sa valeur. Les **3 C** de Ron Jeffries forment un cycle. La **carte** rappelle le besoin, la **conversation** permet de préciser les règles avec le PO et les parties prenantes, la **confirmation** donne les critères qui permettront de vérifier le résultat.

| Énoncé | Diagnostic et action |
| --- | --- |
| « Voir les salles libres pour un créneau afin de trouver où travailler » | Besoin et valeur observables. Préciser le créneau et le résultat attendu. |
| « Bloquer une salle pour maintenance afin d’éviter des réservations impossibles » | Objectif du responsable logistique. Définir le comportement lors du blocage et de son retrait. |
| « Je veux une base MySQL » | Choix technique. Retrouver le besoin rendu possible et garder la base comme tâche si elle est utile. |
| « Gérer réservations, annulations, rappels et statistiques » | Epic. Découper en capacités utilisables. |
| « Je veux que l’application soit rapide » | « Rapide » peut être interprété de plusieurs façons. Définir un seuil vérifiable. |
| « Réserver un amphi pour 3 h maximum afin d’organiser un rattrapage » | Besoin précis. Tester exactement 3 h et un dépassement. |

Une bonne story respecte **INVEST**. Elle est **indépendante** autant que possible, **négociable**, porteuse de **valeur**, **estimable** par les Developers, **petite** (*Small*) et **testable**. Si une seule story contient toute la réservation, choisir un découpage **vertical**. Une tranche verticale rend une capacité utilisable en traversant les couches nécessaires, comme interface, contrôleur ou API, service métier et données. La base seule peut constituer une tâche. Pour une story, le support donne un ordre de grandeur de **1 à 3 jours de travail pour l’équipe**.

| Découpage SPIDR | Application tirée du support |
| --- | --- |
| **Spike** | Limiter dans le temps une exploration, par exemple évaluer une API SMS sur une journée. |
| **Paths** | Réserver avec une carte étudiante, puis avec un code invité. |
| **Interfaces** | Commencer par le Web, puis traiter le mobile. |
| **Data** | Traiter d’abord les salles de TP, puis les imprimantes 3D. |
| **Rules** | Commencer par la réservation simple, puis appliquer le maximum de trois par semaine. |

### Rendre les critères vérifiables

Les **critères d’acceptation** s’écrivent avec les Developers et testeurs, avant ou pendant le Planning dans l’exemple du cours. Ils vérifient le comportement attendu pour cette story. La **DoD** garantit le niveau de qualité commun. La syntaxe **Gherkin** exprime un contexte (**Soit**), une action (**Quand**) et une conséquence observable (**Alors**). Les scénarios peuvent servir à des tests d’acceptation automatisés.

Les deux scénarios de la p. 74 éclairent une règle métier. Un créneau **libre** donne une réservation et une confirmation. Un **chevauchement partiel** doit être refusé. Le second test vérifie davantage que l’égalité des deux heures de début.

```gherkin
# language: fr
Fonctionnalité: Réserver une salle de TP

  Scénario: Créneau libre
    Soit la salle TP-12 libre le 12/11 de 14 h à 16 h
    Quand je réserve TP-12 le 12/11 de 14 h à 16 h
    Alors la réservation est confirmée
    Et je reçois un e-mail de confirmation

  Scénario: Créneau déjà occupé
    Soit la salle TP-12 réservée le 12/11 de 14 h à 16 h
    Quand je réserve TP-12 le 12/11 de 15 h à 17 h
    Alors la réservation est refusée
    Et le message « Créneau indisponible » apparaît
```

### Organiser et affiner le backlog

Dans le **Story Mapping** de Jeff Patton, les activités structurent l’axe horizontal et la priorité l’axe vertical. La tranche horizontale du **MVP** couvre les principales activités avec un minimum de stories. Le schéma du cours propose les exemples suivants.

| Tranche | Rechercher | Réserver | Être notifié | Gérer les salles |
| --- | --- | --- | --- | --- |
| **Release 1 · MVP** | Filtrer par type | Réserver un créneau | E-mail de confirmation | Ajouter une salle |
| **Release 2** | Voir les disponibilités | Annuler | Rappel une heure avant | Bloquer un créneau |
| **Release 3** | Carte du campus | Récurrence | Notification push | Statistiques |

Un backlog **DEEP** est détaillé au niveau approprié (*Detailed appropriately*), estimé (*Estimated*), émergent (*Emergent*) et priorisé (*Prioritized*). Les sujets du haut sont plus précis car l’équipe les sélectionnera bientôt. Le **refinement** les clarifie, les découpe, les estime et les ordonne. Un gros élément plus éloigné reste grossier jusqu’à ce que son échéance ou une décision exige des détails.

### Estimer par comparaison

Un **story point** combine effort, complexité et incertitude. L’équipe prend une story de référence (par exemple 3 points) puis compare un autre sujet à celle-ci. Les valeurs de Fibonacci modifiées (0, ½, 1, 2, 3, 5, 8, 13, 20, 40, 100) deviennent plus espacées pour les tailles incertaines. « ? » indique un besoin d’information et la tasse une pause. Le support propose de redécouper au-delà de 13 ou 20. Les points ont le sens que l’équipe donne à son échelle.

1. **Le PO** présente la story et répond aux questions.
2. **Chaque Developer** choisit une carte en secret.
3. **Révéler ensemble** limite l’effet d’ancrage sur un premier avis.
4. **Faire expliquer les extrêmes** révèle les hypothèses. Avec des votes 3, 5, 8 et 13, la valeur haute peut refléter une exception de réservation qui n’a pas encore été discutée.
5. **Clarifier, puis revoter**, avec un repère de deux à trois tours dans le cours. Une inconnue persistante peut justifier un spike. Le résultat utile est une taille partagée et les hypothèses qui la sous-tendent.

Le **Planning Poker** est associé à James Grenning et Mike Cohn. Dans **T-shirt sizing**, les tailles XS à XL donnent un ordre de grandeur pour les epics et la roadmap. Une conversion éventuelle (exemple S = 2, M = 3, L = 8) reste conventionnelle. L’**Affinity Estimation** regroupe les tailles proches puis les chiffre. En **Magic Estimation**, chacun place ses cartes silencieusement, peut déplacer les autres et marque celles qui bougent souvent. Discuter ces dernières avec le PO. Le support donne un ordre de grandeur de 50 à 100 éléments par heure. **#NoEstimates** cherche des stories de taille proche et compte les éléments terminés.

### Ordonner selon le besoin de décision

**MoSCoW** (DSDM) teste le périmètre d’une release. Un **Must** est indispensable. Un **Should** est important avec une solution de fortune possible. Un **Could** est souhaitable selon la capacité. Un **Won’t** est explicitement écarté de cette release. Le repère est **60 % au maximum de l’effort en Must** pour conserver une marge. Exemple d’application : avec 30 points de Must sur 45 points de release, `30 ÷ 45 ≈ 66,7 %`. Examiner si une story est vraiment indispensable et retenir la tranche dont l’absence rendrait la release inutilisable. MoSCoW classe par catégorie. Le PO décide aussi d’un ordre à l’intérieur de chaque catégorie.

La **matrice valeur/effort** place en ordonnée la valeur estimée par PO et parties prenantes, en abscisse l’effort estimé par les Developers. Valeur haute et effort faible donne un **quick win**. Une grosse fonctionnalité de grande valeur se planifie ou se découpe. Une petite de faible valeur peut remplir une capacité restante. Une faible valeur avec effort élevé invite à écarter ou réexaminer. L’estimation de valeur peut rester subjective.

**WSJF** (Don Reinertsen, popularisé par SAFe) transforme l’urgence économique et la taille en score. Sur des échelles relatives comparables, additionner **valeur métier + criticité temporelle + réduction du risque ou possibilité créée**. Diviser le coût du retard par la taille. Dans l’exemple, l’e-mail a un coût du retard inférieur à celui de la réservation, mais sa petite taille le place en tête du classement obtenu par le score.

| Fonctionnalité | Valeur | Criticité | Risque ou opportunité | Coût du retard | Taille | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Confirmation e-mail | 5 | 3 | 2 | 10 | 2 | **5,0** |
| Réservation en ligne | 8 | 8 | 5 | 21 | 8 | **2,6** |
| Tableau de bord | 5 | 2 | 3 | 10 | 8 | **1,3** |
| Prédiction d’affluence | 3 | 1 | 8 | 12 | 13 | **0,9** |

Pour appliquer un classement, rendre visibles les dépendances. Si l’e-mail a besoin d’une réservation déjà créée, l’ordre de réalisation doit en tenir compte. Le score explique la préférence économique des éléments comparés. [Complément du cours en ligne sur le WSJF et les dépendances](docs/E-Learning/04-chapitre-4-product-backlog.html)

**Kano** classe par effet sur la satisfaction. Un **basique** déçoit s’il manque. Une fonction de **performance** satisfait davantage quand son niveau augmente. L’**enchantement** surprend et peut devenir un attendu. **Buy a Feature** (Hohmann) donne aux parties prenantes un budget fictif et attribue un prix selon l’effort. Acheter seul ou mutualiser le budget. Le débrief identifie les achats et les demandes pour lesquelles personne n’a voulu payer.

### Prévoir en laissant une marge de décision

Le **cône d’incertitude** illustre une estimation qui peut s’écarter d’un facteur quatre dans les deux sens au début du projet. Chaque livraison fournit de l’information. Réviser la prévision en Review et la communiquer sous forme de fourchette ou de probabilité. Le calcul de la p. 91 est repris dans le chapitre suivant.

Dans le contrat forfaitaire décrit sur la p. 92, **prix, délai et périmètre** sont fixés ensemble et un changement demande un avenant. Un **contrat agile** peut fixer prix et délai et laisser ajuster le périmètre. Les livraisons fréquentes donnent au client un moyen de vérifier la valeur. Le support cite comme exemples l’échange d’une exigence non commencée contre une de taille équivalente, le réordonnancement à chaque Sprint, des livraisons supplémentaires et l’arrêt lorsque la valeur est suffisante avec une indemnité convenue (20 % du reste dans l’illustration). « Money for nothing, change for free » est le nom d’un exemple de clause.

[Le Product Backlog, p. 67 à 92](docs/AG-Slides-du-cours-complet.pdf#page=67)

## 5. Pilotage et amélioration

### Rendre l’avancement visible

Le **tableau Scrum** affiche le travail du Sprint. Les Developers l’actualisent eux-mêmes. Le schéma montre le Sprint Goal en haut, les stories et les colonnes **À faire → En cours → En revue/test → Terminé (DoD)**. La colonne En cours de l’exemple limite le travail simultané à trois éléments. Le tableau permet de repérer un obstacle concret, par exemple une réservation prête pour la revue mais dont le test de conflit est encore à faire. Il peut être physique ou numérique.

Le **burndown** mesure le **travail restant** en points ou tâches, de jour en jour. Un trait idéal donne une référence. Dans le Sprint 3 du support, 40 points sont prévus au départ et un plateau J3–J4 invite à regarder les blocages ou la taille des stories. Une courbe est un signal. Comparer avec les changements réels du Sprint Backlog avant d’en déduire une cause.

| Profil du burndown | Ce qu’il faut vérifier | Piste d’action |
| --- | --- | --- |
| Décroissance régulière | Les éléments terminés alimentent une progression observable. | Continuer à surveiller l’objectif du Sprint. |
| Courbe au-dessus de l’idéal | Retard possible, travail plus gros ou blocage. | Discuter au Daily et ajuster le périmètre avec le PO si besoin. |
| Plateau suivi d’une chute tardive | Mini-cascade, tests ou revues concentrés à la fin. | Réduire la taille des stories, limiter les sujets simultanés et tester en continu. |
| Remontée pendant le Sprint | Vérifier les ajouts de périmètre. | Passer par le PO et protéger le Sprint Goal. |
| Zéro atteint très tôt | Capacité sous-estimée ou stories surestimées. | Discuter du travail supplémentaire possible avec le PO. |

Le **burnup** montre séparément le **terminé cumulé** et le **périmètre total**. Le support SmartCampus montre des changements de périmètre aux Sprints 3 et 5. Si les deux courbes montent, la livraison peut progresser alors que l’écart reste constant parce que la cible s’éloigne. L’intersection indique l’achèvement du périmètre envisagé. En **Review**, utiliser cette vue pour expliquer l’écart et décider de la suite avec les parties prenantes.

**Application chiffrée.** On part de 40 points, on en ajoute 7, et il en reste 8. Avec ces seuls mouvements, `40 + 7 − 8 = 39 points terminés`. Vérifier en comptant les éléments conformes à la DoD. Cette lecture complète les profils de la diapositive. [Exemple corrigé du TD dans le cours en ligne](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

### Construire une prévision à partir de la vélocité

La **vélocité** correspond aux points des éléments terminés selon la DoD sur un Sprint. Une story de 8 points achevée à 90 % contribue pour **zéro**. L’écart entre prévu et terminé peut inviter à redécouper le travail ou à revisiter une hypothèse de capacité. La **loi de Goodhart** explique pourquoi une mesure transformée en cible peut perdre sa qualité. Si un responsable récompense une hausse des points, l’équipe peut changer son échelle sans livrer davantage. Les échelles sont propres aux équipes.

**Prévision du support.** Il reste **120 points** et les vélocités récentes d’une même équipe sont **22, 18, 21**.

- Optimiste : `120 ÷ 22 ≈ 5,45`, donc **6 Sprints** entiers.
- Prudente : `120 ÷ 18 ≈ 6,67`, donc **7 Sprints** entiers.
- Avec deux semaines par Sprint : **12 à 14 semaines**. Actualiser avec les prochains résultats.

Si la **date** est imposée, inverser le calcul. En six Sprints avec 18 à 22 points par Sprint, la capacité de livraison prévue est `6 × 18 = 108` à `6 × 22 = 132` points. Le PO ordonne une portée utilisable autour du niveau prudent et identifie des options à inclure selon l’avancement. [Complément sur la prévision à date fixe](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

**Complément sur la capacité.** La **capacité future** est la disponibilité de l’équipe au Sprint suivant. La vélocité est son résultat passé. Si 20 points sont habituellement terminés avec 50 jours-personnes, le rendement historique vaut `20 ÷ 50 = 0,4 point/jour-personne`. Avec cinq Developers, un férié sur dix jours, deux jours d’absence et une affectation à mi-temps sur neuf jours, la capacité vaut `5 × 9 − 2 − 4,5 = 38,5 jours-personnes`. En supposant des conditions comparables, prévoir `38,5 × 0,4 = 15,4`, soit environ **15 points**. C’est une prévision utilisée par les Developers pour choisir le travail. Les réunions habituelles sont déjà reflétées dans les observations passées. L’estimation doit être révisée si les conditions changent. [Exercice sur la capacité dans le cours en ligne](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

### Corriger les causes et suivre les actions

La **Retrospective** vise la façon de travailler. Le modèle **Derby et Larsen** propose cinq phases.

1. **Ouvrir.** Installer un climat de confiance et clarifier le but.
2. **Collecter.** Examiner ce qui s’est passé et recueillir les ressentis.
3. **Comprendre.** Chercher une cause profonde sur laquelle agir.
4. **Décider.** Choisir **une à trois actions SMART**, spécifiques, mesurables, atteignables, réalistes et bornées dans le temps.
5. **Clore.** Recueillir un retour sur la rétrospective, puis examiner les actions au Sprint suivant.

| Format montré | Utilisation |
| --- | --- |
| **Start / Stop / Continue** | Quoi commencer, arrêter et continuer. |
| **Starfish** (Patrick Kua) | Keep, More, Less, Stop, Start. Réflexion individuelle, regroupement, vote, puis une à trois actions. |
| **Sailboat** | Le vent aide, les ancres freinent, les rochers sont les risques et l’île est l’objectif. |
| **4L** | Ce qui a été aimé (*Liked*), appris (*Learned*), a manqué (*Lacked*) ou a été souhaité (*Longed for*). |

Les **5 pourquoi** remontent du symptôme à une cause systémique. Cinq est un ordre de grandeur. Dans l’exemple p. 101, les releases sont en retard car les régressions prennent trois jours. Elles sont manuelles car aucun test automatisé n’a été écrit. La DoD ne l’exige pas et l’équipe n’a pas été formée au TDD. Les actions illustrées sont d’ajouter les tests unitaires à la DoD (seuil d’exemple 70 %), puis d’organiser un atelier TDD en binôme de deux heures et d’automatiser dix scénarios critiques. Le seuil et le volume sont des choix de cet exemple. La démarche relie une mesure à une cause et à une action suivie.

### Repérer la dette technique et le Zombie Scrum

Pour **Ward Cunningham**, un raccourci technique est un emprunt. Les **intérêts** apparaissent quand chaque changement prend plus de temps. La dette peut rendre la transparence trompeuse lorsque le ticket semble terminé alors qu’il cache un travail futur. Prévenir par une DoD exigeante, rendre le travail visible dans le Product Backlog, refactorer régulièrement, appliquer la règle du boy-scout (laisser le code un peu plus propre), suivre des signaux avec un outil comme SonarQube et en parler en rétrospective. Le polycopié éclaire le diagnostic en distinguant la dette **délibérée ou involontaire** et **prudente ou imprudente**. Par exemple, accepter un raccourci identifié avec un remboursement prévu est un choix délibéré et prudent. [Complément sur la dette technique](docs/E-Learning/05-chapitre-5-pilotage-amelioration-continue.html)

| Symptôme du Zombie Scrum | Effet | Réponse possible |
| --- | --- | --- |
| Parties prenantes absentes des Reviews | L’équipe ignore si le produit répond au besoin. | Faire essayer un Increment et expliquer ce que ses retours changent. |
| Increment jamais livré | La valeur et les défauts restent invisibles en utilisation réelle. | Renforcer la DoD et livrer des tranches utilisables. |
| Rétrospectives sans actions | Les mêmes problèmes reviennent. | Choisir une action SMART, la rendre visible et vérifier son effet. |
| Décisions imposées | L’équipe perd la capacité d’adapter son travail. | Clarifier le cadre et redonner les décisions de réalisation aux Developers. |

[Le pilotage et l’amélioration continue, p. 93 à 103](docs/AG-Slides-du-cours-complet.pdf#page=93)

## Exercices de révision

### À résoudre avant de consulter le corrigé

1. **Approche.** Les règles de réservation sont connues et l’équipe ignore comment les étudiants vont utiliser les créneaux. Où se situe cette inconnue dans la matrice de Stacey ? Quel premier résultat permet d’apprendre ? Distinguer incrément et itération.
2. **Scrum.** Un manager demande le tableau de bord à mi-Sprint alors que la réservation est encore en cours. Qui ordonne cette demande ? Qui adapte le Sprint Backlog ? Dans quelles conditions ? Quand peut-on annuler le Sprint ?
3. **Équipe.** Une nouvelle équipe arrive en phase de tension. Deux personnes se disputent la décision technique et visent maintenant à avoir raison. Identifier un niveau de conflit possible et une posture du Scrum Master.
4. **Critères.** Écrire le scénario Gherkin de refus pour un créneau déjà réservé de 14 h à 16 h. Donner ensuite un exemple de règle de DoD qui s’applique même à d’autres stories.
5. **Priorisation.** La connexion a un coût du retard de 12 et une taille de 6. La réservation a un coût de 18 et une taille de 6. Le filtre a un coût de 9 et une taille de 3. Les deux derniers dépendent de la connexion. Calculer les scores et proposer un ordre si le but est de réserver.
6. **Prévision.** Il reste 85 points. Une équipe termine de 17 à 22 points par Sprint de deux semaines. Donner une fourchette. Quelle contribution pour une story de 8 points à 90 % ?
7. **Suivi.** Un Sprint commence à 30 points. Cinq points entrent et sept restent à la fin. Calculer le terminé si ces mouvements sont les seuls. Quel graphique permet de voir séparément les changements de portée ?
8. **Amélioration.** Les releases retardent régulièrement parce que les régressions durent trois jours. Proposer plusieurs « pourquoi » et une action de rétrospective que l’on peut suivre.

<details>
<summary>Afficher le corrigé</summary>

1. **Approche.** L’usage est complexe car il se découvre par l’observation. Livrer un parcours de réservation sur quelques salles et mesurer son usage. Le parcours utilisable ajoute un incrément. Modifier ensuite les filtres après retour constitue une itération.
2. **Scrum.** Le PO ordonne la demande dans le Product Backlog. Les Developers adaptent le Sprint Backlog et peuvent renégocier le périmètre avec le PO si le Sprint Goal reste protégé et que la qualité est maintenue. Seul le PO peut annuler le Sprint si le Sprint Goal devient obsolète.
3. **Équipe.** La tension correspond à une étape normale de Tuckman. La volonté de l’emporter peut relever de la compétition, niveau 3 de Speed Leas. Le SM peut faciliter ou médier en revenant aux faits et à l’objectif commun.
4. **Critères.** *Soit* TP-12 réservée de 14 h à 16 h, *quand* l’étudiant demande 15 h à 17 h, *alors* la réservation est refusée et le créneau est signalé indisponible. « Les tests automatisés de l’équipe passent dans la CI » illustre une règle commune de DoD.
5. **Priorisation.** Connexion = `12 ÷ 6 = 2`, réservation = `18 ÷ 6 = 3`, filtre = `9 ÷ 3 = 3`. Commencer par la connexion qui débloque les deux sujets, puis la réservation qui sert l’objectif, puis le filtre.
6. **Prévision.** `⌈85 ÷ 22⌉ = 4` au mieux et `⌈85 ÷ 17⌉ = 5` dans l’hypothèse prudente, soit **8 à 10 semaines**. Un élément qui n’atteint pas la DoD contribue pour **zéro**.
7. **Suivi.** `30 + 5 − 7 = 28 points terminés`. Le **burnup** trace séparément le périmètre et le travail terminé.
8. **Amélioration.** Demander pourquoi la régression dure, pourquoi elle reste manuelle et pourquoi la DoD ne demande pas de test automatisé. Exemple d’action : « Au Sprint suivant, la première paire automatise les deux scénarios critiques de réservation et présente leur exécution à la rétrospective. » Donner un responsable et vérifier que l’action réduit le délai.

</details>
