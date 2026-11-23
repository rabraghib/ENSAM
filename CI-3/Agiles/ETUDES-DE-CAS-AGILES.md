# Méthodes agiles — Études de cas corrigées

Ces cinq cas couvrent le périmètre de révision jusqu’au Zombie Scrum. Les énoncés sont regroupés avant les corrigés pour permettre un entraînement en conditions d’examen. Pour les décisions, formulez un **constat** tiré du cas, la **règle** applicable et l’**action** que vous proposez. Pour les calculs, indiquez la formule, le résultat et sa conséquence sur la décision.

## Énoncés

### Cas 1 — Périmètre d’une release de prêt de matériel

Une médiathèque ouvre son service de prêt en ligne dans un mois. Le Product Owner confirme que trois fonctions sont indispensables au lancement. L’équipe prévoit de pouvoir terminer environ **34 points** avant l’ouverture. La taille de chaque élément est estimée en story points. Le coût du retard a déjà été calculé sur la même échelle pour tous les éléments.

| ID  | Élément                                  | MoSCoW | Taille | Coût du retard | Dépendance |
| --- | ---------------------------------------- | ------ | -----: | -------------: | ---------- |
| A   | Consulter les disponibilités             | Must   |      8 |             18 | Aucune     |
| B   | Réserver un appareil disponible          | Must   |     10 |             24 | A          |
| C   | Recevoir une confirmation de réservation | Must   |      6 |             30 | B          |
| D   | Gérer une liste d’attente                | Should |      8 |             28 | B          |
| E   | Exporter les prêts en CSV                | Could  |      4 |             12 | B          |
| F   | Personnaliser les notifications          | Could  |      4 |              8 | C          |

1. Calculez la part des Must dans le périmètre initial. Que devient-elle si le Product Owner reporte F à une prochaine release ? Interprétez ces deux résultats avec le repère de 60 % vu en cours.
2. Calculez les six scores WSJF et classez les éléments par score décroissant.
3. En tenant compte des dépendances, proposez un ordre de réalisation et un périmètre qui donne la priorité aux Must, puis au Should si possible. Calculez la marge par rapport à la prévision.
4. Au point de suivi suivant, l’équipe ramène sa prévision à **29 points** pour l’ensemble de la release. Quelle décision prendriez-vous sur D, E et F si D vaut toujours davantage pour le lancement que les deux Could ?

### Cas 2 — Capacité du Sprint et burndown

Une équipe prépare un Sprint de dix jours ouvrés avec quatre Developers. Le bureau ferme un jour férié. Lina est absente deux des neuf jours restants et Karim est disponible à mi-temps pendant ces neuf jours. Les deux autres Developers sont disponibles à temps plein. Sur ses Sprints comparables, cette même équipe termine en moyenne **24 points pour 40 jours-personnes**.

L’objectif du Sprint est de permettre à un étudiant de déposer un justificatif et de vérifier sa réception. Le dépôt (8 points) et l’accusé de réception (5 points) sont nécessaires à cet objectif. Le filtre de recherche côté administration (3 points) et l’export CSV (5 points) sont facultatifs et indépendants.

Pour les questions 3 et 4, l’équipe démarre avec **16 points**. En cours de Sprint, elle ajoute un contrôle de format de 5 points après avoir retiré le filtre de 3 points, avec l’accord du Product Owner. En fin de Sprint, le burndown affiche **5 points restants**. Ces 5 points correspondent au contrôle de format, dont un test exigé par la Definition of Done manque encore. Les autres éléments du périmètre final satisfont la DoD. Aucune estimation n’a changé.

1. Calculez la capacité du Sprint puis le volume que l’équipe peut prévoir dans des conditions comparables.
2. Proposez une sélection initiale et justifiez-la à partir du Sprint Goal et de la prévision.
3. Calculez le périmètre final en points et le nombre de points terminés. Coïncident-ils avec le périmètre initial ?
4. Que deviennent les 5 points restants, l’élément et sa présentation en Sprint Review ?

### Cas 3 — Découvrir pourquoi les usagers abandonnent

Un service municipal teste la réservation de créneaux pour des démarches administratives. Sur le pilote mobile, **500 personnes** ont consulté les créneaux et **200** ont commencé le formulaire. À la fin de leur session, **60** ont reçu une confirmation. Lors d’entretiens, certaines personnes disent avoir perdu leur saisie après une coupure réseau. D’autres disent avoir découvert trop tard que certaines démarches exigent un rendez-vous le matin. L’équipe sait déjà identifier l’étape où le formulaire est abandonné, mais elle ignore la cause à traiter en premier.

1. Calculez le taux d’abandon parmi les personnes qui ont commencé le formulaire. Que permettent de conclure les chiffres et les entretiens ?
2. Le Product Owner choisit de tester d’abord l’effet du moment où la règle des rendez-vous le matin est affichée. Formulez une hypothèse, un petit Increment utilisable et une comparaison qui permette de vérifier l’hypothèse.
3. Rédigez la User Story correspondante et deux critères d’acceptation au format **Soit / Quand / Alors**, l’un pour une démarche réservée au matin et l’autre pour une démarche sans cette restriction.
4. À la Sprint Review, le groupe test affiche moins d’abandons à l’étape de choix du créneau. Le taux de confirmation global reste inchangé et les erreurs après coupure réseau restent fréquentes. Que proposez-vous pour la suite ?

### Cas 4 — Des cérémonies Scrum sans amélioration

Une équipe de six personnes développe un portail d’aide au logement. Depuis quatre Sprints, elle tient tous ses événements Scrum, mais elle n’a mis aucun Increment utilisable à disposition. Les agents qui traiteront les dossiers sont absents des Sprint Reviews. Chaque matin, le Scrum Master attribue les tâches. Les rétrospectives mentionnent toujours la même attente en revue de code, avec une durée médiane de **trois jours ouvrés** au dernier Sprint. Aucune action n’a été suivie.

L’équipe observe aussi que plusieurs tickets sont marqués terminés avant le passage des tests d’intégration exigés par la DoD. Un ancien raccourci a dupliqué les règles d’éligibilité dans deux modules. Chaque mise à jour impose de modifier les deux modules et de refaire des vérifications manuelles.

1. Identifiez quatre indices de Zombie Scrum et proposez une action liée à chacun.
2. Que faut-il faire des tickets marqués terminés alors que les tests exigés manquent ? Quelle conséquence pour le suivi et la Sprint Review ?
3. Proposez une action SMART pour réduire l’attente en revue, avec un responsable, une échéance et une mesure de résultat.
4. Quel élément relève de la dette technique ? Identifiez ses intérêts et proposez une façon de traiter la dette dans les prochains Sprints.

### Cas 5 — Migration avec une exigence de conformité

Un assureur migre un outil de traitement des sinistres vers une nouvelle plateforme. Avant la mise en service, l’audit exige, pour chaque opération qui modifie un dossier, une preuve qui identifie l’auteur, l’heure et la modification. La nouvelle API du fournisseur est peu connue. L’équipe ignore notamment si elle conserve l’identité de l’auteur lors d’une nouvelle tentative après un échec.

Le Sprint Goal actuel est de permettre à un gestionnaire pilote de consulter un dossier migré dans un environnement d’essai. Au milieu du Sprint, un responsable demande d’ajouter immédiatement un export complet des preuves d’audit. L’objectif de consultation reste utile et l’équipe dispose d’un environnement d’essai distinct de la production.

1. Proposez une approche qui réduise le risque lié à l’API tout en préservant la preuve exigée pour la mise en service.
2. Décrivez le premier Increment de la migration qui exerce une modification de dossier de bout en bout. Donnez deux critères d’acceptation observables.
3. Comment traiter la demande d’export pendant le Sprint ? Précisez les décisions du Product Owner et des Developers. Dans quelle situation une annulation du Sprint serait-elle envisageable ?
4. Le fournisseur corrige l’API. La preuve est conforme en test sur une modification pilote, mais les autres opérations restent à vérifier. Quelle information communiqueriez-vous à l’auditeur et quelle décision prendriez-vous pour la mise en service ?

## Corrigés

### Corrigé 1 — Périmètre de release et WSJF

1. Les Must pèsent **24 points** sur **40**, soit `24 ÷ 40 = 60 %`. Reporter F retire 4 points du périmètre. La part passe à `24 ÷ 36 ≈ 66,7 %`. Le dépassement du repère indique que la part d’effort flexible dans ce périmètre a diminué. Les trois Must restent indispensables et leur charge reste de 24 points.
2. Le score WSJF vaut `coût du retard ÷ taille`. Le classement par score seul est le suivant.

   | Rang | Élément | Calcul  | WSJF |
   | ---: | ------- | ------- | ---: |
   |    1 | C       | 30 ÷ 6  |    5 |
   |    2 | D       | 28 ÷ 8  |  3,5 |
   |    3 | E       | 12 ÷ 4  |    3 |
   |    4 | B       | 24 ÷ 10 |  2,4 |
   |    5 | A       | 18 ÷ 8  | 2,25 |
   |    6 | F       | 8 ÷ 4   |    2 |

3. L’ordre **A → B → C → D** respecte les dépendances et livre d’abord les trois Must. Il représente `8 + 10 + 6 + 8 = 32 points`, soit **2 points de marge** sur la prévision de 34. Chaque Could coûte 4 points. Le Product Owner peut donc prévoir les quatre premiers éléments et reporter E et F.
4. Il reste `29 − 24 = 5 points` après les Must. D exige 8 points. Le Product Owner garde D prioritaire pour la suite et peut envisager de le découper si une tranche autonome de 5 points au plus apporte déjà de la valeur au lancement. Si aucun découpage utile ne tient, il peut conserver la marge ou sélectionner un seul Could. Dans ce dernier cas, E passe devant F au WSJF et sa dépendance B est couverte.

### Corrigé 2 — Capacité et travail terminé

1. Après le férié commun, la base vaut `4 × 9 = 36 jours-personnes`. L’absence de Lina enlève 2 jours et le mi-temps de Karim en enlève 4,5. La capacité est donc de **29,5 jours-personnes**. Le rythme historique est de `24 ÷ 40 = 0,6 point par jour-personne`. La prévision vaut `29,5 × 0,6 = 17,7 points`, soit environ **18 points**.
2. Les Developers peuvent sélectionner le dépôt et l’accusé de réception, soit `8 + 5 = 13 points`, puis ajouter le filtre de 3 points pour atteindre **16 points**. Ils couvrent ainsi le Sprint Goal et conservent une petite marge par rapport à la prévision. Le Sprint Planning leur permet d’ajuster cette sélection selon les risques qu’ils identifient.
3. Le périmètre final vaut `16 + 5 − 3 = 18 points`. Avec 5 points restants, le travail terminé vaut `18 − 5 = 13 points`. Le périmètre initial était de 16 points. La somme des ajouts et des retraits explique pourquoi une simple soustraction à partir du périmètre initial donnerait un résultat erroné.
4. Le contrôle de format échoue à la DoD. Ses **5 points restent hors de la vélocité** et l’élément retourne au Product Backlog pour que le Product Owner puisse en réexaminer l’ordre. La Sprint Review peut aborder ce travail restant, tandis que l’Increment présenté comme utilisable comprend le dépôt et l’accusé de réception.

### Corrigé 3 — Pilotage d’une expérience produit

1. Parmi les 200 personnes qui ont commencé le formulaire, `200 − 60 = 140` ont quitté leur session sans confirmation. Le taux d’abandon est de `140 ÷ 200 = 70 %`. Les entretiens donnent deux causes possibles. Il faudrait relier les traces de chaque session à l’étape d’abandon et aux incidents signalés pour estimer leur fréquence.
2. **Hypothèse.** Afficher la contrainte horaire avant la saisie aide davantage d’usagers à choisir un créneau compatible. L’Increment affiche la règle et les créneaux compatibles dès le choix d’une démarche réservée au matin. Au moment où un usager sélectionne une telle démarche, on l’affecte aléatoirement à l’affichage anticipé ou à l’affichage habituel. Pour chaque groupe, on mesure la proportion des usagers affectés qui choisissent un créneau et celle qui reçoivent une confirmation. L’étape de sortie indique aussi si certains abandons se déplacent vers le début du parcours.
3. **User Story.** Comme usager qui prépare une démarche, je veux voir les contraintes horaires dès que je choisis la démarche afin de savoir si je peux prendre rendez-vous avant de saisir mes informations.

   - **Soit** une démarche réservée au matin et des créneaux disponibles à 9 h et 15 h, **quand** l’usager choisit la démarche, **alors** la règle est affichée avant la saisie et seul le créneau de 9 h est proposé.
   - **Soit** une démarche sans restriction et des créneaux disponibles à 9 h et 15 h, **quand** l’usager choisit la démarche, **alors** les deux créneaux sont proposés et aucune restriction au matin n’est affichée.

4. L’équipe compare les effectifs et la répartition des abandons à toutes les étapes. La baisse au choix du créneau pourrait s’expliquer par des sorties plus tôt dans le parcours ou être compensée par des abandons plus tardifs. L’équipe peut ensuite tester la reprise de saisie après une coupure et mesurer à la fois le taux de reprise réussie et le taux de confirmation de bout en bout.

### Corrigé 4 — Zombie Scrum, amélioration et dette

1. Les quatre indices relient chacun un symptôme à une action possible.

   | Constat                                                            | Action                                                                                                            |
   | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
   | Aucun Increment utilisable mis à disposition depuis quatre Sprints | Découper une démarche de bout en bout et terminer une tranche utilisable qui satisfait la DoD.                    |
   | Agents absents des Sprint Reviews                                  | Inviter des agents à essayer le parcours et intégrer leurs retours au Product Backlog.                            |
   | Tâches attribuées par le Scrum Master                              | Laisser les Developers répartir le travail et adapter leur plan. Le Scrum Master facilite la levée des obstacles. |
   | Même problème cité à chaque rétrospective                          | Choisir une action mesurable, la suivre pendant le Sprint et examiner son effet à la rétrospective suivante.      |

2. Les Developers corrigent l’état des tickets et recalculent le nombre de points terminés selon la DoD. Les éléments incomplets reviennent au Product Backlog à la fin du Sprint. En Sprint Review, l’équipe explique le travail restant et inspecte les Increments utilisables disponibles.
3. **Action possible.** Au prochain Sprint, les Developers réservent chaque matin un créneau de revue avant de commencer une nouvelle tâche. Une personne désignée par les Developers relève, pour chaque demande de revue terminée, le délai entre sa disponibilité et la première revue. À la prochaine rétrospective, l’équipe compare la médiane à la référence de trois jours ouvrés, avec un objectif de deux jours au plus. Elle examine aussi le nombre de revues mesurées et les demandes encore en attente.
4. La duplication des règles d’éligibilité est la dette. Les modifications en double et les vérifications répétées en sont les intérêts. L’équipe rend visible dans le Product Backlog une tranche de refactoring qui regroupe une première règle commune et ajoute des tests d’intégration sur les deux parcours concernés. Elle peut profiter du prochain changement de cette règle pour traiter la tranche et observer si les modifications suivantes demandent moins de travail.

### Corrigé 5 — Approche adaptative et conformité

1. L’exigence de preuve est connue, tandis que le comportement de l’API en cas de nouvelle tentative doit être vérifié. L’équipe peut mener une courte exploration en environnement d’essai, provoquer un échec suivi d’une nouvelle tentative et comparer la trace obtenue à la preuve attendue. Elle conserve la traçabilité comme condition de qualité des opérations de modification qu’elle développe.
2. Une tranche utilisable consiste à faire changer le statut d’un dossier pilote par un gestionnaire, puis à permettre à un auditeur autorisé de consulter la preuve de ce changement.

   - **Soit** un gestionnaire authentifié et un dossier au statut « En cours », **quand** le gestionnaire passe le dossier à « En vérification », **alors** le nouveau statut apparaît et la preuve affiche l’identité du gestionnaire, l’heure et les deux statuts.
   - **Soit** une première tentative qui a échoué avant l’enregistrement du changement, **quand** la demande est relancée puis réussit, **alors** le changement enregistré produit une seule preuve de modification réussie, attribuée au gestionnaire d’origine.

3. Le Product Owner clarifie l’urgence de l’export et décide de son ordre dans le Product Backlog. Les Developers évaluent l’impact sur leur plan. Ils peuvent renégocier le périmètre avec le Product Owner si l’ajout préserve le Sprint Goal. Ici, l’objectif de consultation reste utile, donc l’équipe poursuit le Sprint. Si cet objectif devenait obsolète, le Product Owner pourrait annuler le Sprint.
4. Le résultat de test prouve le comportement sur une opération pilote dans les conditions vérifiées. L’équipe transmet cette preuve à l’auditeur en précisant les opérations et les scénarios qui restent à couvrir. Elle conditionne la mise en service du périmètre complet à la vérification de la preuve sur chaque opération qui modifie un dossier.

Les règles et méthodes mobilisées sont détaillées dans le [Guide approfondi des méthodes agiles](GUIDE-APPROFONDI.md).
