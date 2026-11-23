# Fiche express Agile et Scrum

**Examen · Support de cours p. 1 à 102 · Jusqu’à la dette technique**

[Scrum](#scrum) · [Product Backlog](#product-backlog) · [Pilotage](#pilotage-et-amélioration-continue) · [Fondements](#fondements-agiles) · [Équipes](#personnes-et-équipes)

## Scrum

**3 responsabilités · 5 événements · 3 artefacts et 3 engagements**

- **Cadre** — Léger et incomplet par choix. Valeur en contexte complexe, empirisme et pensée Lean.
- **CFORE** — Courage, Focus, Ouverture, Respect, Engagement.
- **Scrum Team** — Autogérée, pluridisciplinaire, généralement **≤ 10 personnes**. Une seule équipe, sans sous-équipes ni hiérarchie interne. Responsable du travail lié au produit.
- **Plusieurs équipes, un produit** — Product Goal, Product Backlog et Product Owner partagés.

### Responsabilités

| Qui                    | Responsabilités                                                                                                                                                                              |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PO — Product Owner** | Valeur du produit, communication du Product Goal, clarté, visibilité et ordre du Product Backlog. Une personne mandatée. Responsabilité conservée en cas de délégation.                      |
| **Developers**         | Estimation, sélection, planification et adaptation du travail. Qualité selon la **DoD — Definition of Done**. Responsabilité mutuelle. Toutes les compétences qui contribuent à l’Increment. |
| **SM — Scrum Master**  | Mise en place de Scrum, efficacité de l’équipe, coaching de l’autogestion, aide à lever les obstacles. Événements productifs dans leur timebox, soutien au PO et à l’organisation.           |

### Événements

```mermaid
flowchart LR
    P["Sprint Planning"] --> D["Travail et Daily Scrum"]
    D --> R["Sprint Review"]
    R --> T["Sprint Retrospective"]
    T --> P
```

| Événement                | Participants                    | But et résultat                                                                                                          | Durée                     |
| ------------------------ | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------- |
| **Sprint**               | Scrum Team                      | Conteneur des quatre autres événements. Un ou plusieurs Increments utilisables. Sprint suivant immédiat.                 | Fixe, **≤ 1 mois**        |
| **Sprint Planning**      | Scrum Team, invités possibles   | **Pourquoi** → objectif. **Quoi** → éléments choisis par les Developers. **Comment** → plan. Résultat → Sprint Backlog.  | **8 h max.**              |
| **Daily Scrum**          | Developers                      | Progression vers le Sprint Goal → adaptation du plan.                                                                    | **15 min** par jour ouvré |
| **Sprint Review**        | Scrum Team et parties prenantes | Inspection du résultat, du contexte et de la progression vers le Product Goal → adaptation du backlog et des prévisions. | **4 h max.**              |
| **Sprint Retrospective** | Scrum Team                      | Inspection des interactions, processus, outils et DoD → améliorations de qualité et d’efficacité. Clôture du Sprint.     | **3 h max.**              |

- **Timeboxes** — Maxima pour un Sprint d’un mois. Repères à deux semaines (Planning **4 h**, Review **2 h**, Retrospective **1 h 30**).
- **Entrées du Planning** — Backlog ordonné, dernier Increment, capacité, résultats passés, DoD. Tâches souvent **≤ 1 jour**.
- **Daily** — Même heure, même lieu, format libre. PO et SM présents comme Developers s’ils travaillent sur le Sprint Backlog. Discussions détaillées après.
- **Changement** — Nouvelles demandes → PO. Périmètre ajustable avec les Developers, Sprint Goal et qualité préservés.
- **Annulation** — Sprint Goal obsolète → décision du **PO seul**.

### Artefacts et engagements

| Artefact            | Engagement                   | À retenir                                                                                                                                                                                                               |
| ------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Product Backlog** | **Product Goal**             | Source unique du travail de l’équipe. Liste ordonnée et émergente (fonctionnalités, corrections, exigences non fonctionnelles, dette, explorations). Atteindre ou abandonner l’objectif avant d’en poursuivre un autre. |
| **Sprint Backlog**  | **Sprint Goal**              | Objectif métier unique, mesurable et atteignable + éléments sélectionnés + plan. Mise à jour par les Developers.                                                                                                        |
| **Increment**       | **DoD — Definition of Done** | Progrès utilisable vers le Product Goal. Compatible avec les Increments précédents. Plusieurs possibles par Sprint. Livraison possible avant la Review.                                                                 |

- **DoD — Definition of Done** — Qualité commune obligatoire, standard de l’organisation s’il existe. Élément non conforme → retour au Product Backlog, hors Increment, **0 point de vélocité**.
- **DoR — Definition of Ready** — Aide facultative à l’affinage. Clarté, taille, critères, estimation, dépendances.
- **Critères d’acceptation** — Conditions vérifiables propres à une story.
- **Now / Next / Future** — DoD actuelle → améliorations proches → investissements. Suivi en rétrospective.
- **Refinement** — Clarifier → découper → estimer → ordonner. Activité continue. PO → besoin et arbitrage. Developers → taille. Repères **1–2 h par semaine** ou **≈ 10 % de la capacité**.

[Diapositives Scrum · p. 27 à 54](docs/AG-Slides-du-cours-complet.pdf#page=27)

## Product Backlog

### Vision et apprentissage

- **Vision** — Cap à long terme. *Elevator pitch* → cible, problème, solution, bénéfice, différenciation. Outils → Product Vision Board, Lean Canvas, Impact Mapping.
- **Product Goal** — Étape mesurable vers la vision.
- **MVP — Minimum Viable Product** — Version minimale pour tester une hypothèse et apprendre.
- **Lean Startup** — Construire → mesurer (usage, conversion) → apprendre → persévérer ou pivoter.
- **Hiérarchie** — Vision et objectif → epics → features → stories → tâches. Thèmes, epics et features = conventions. Story sélectionnée → taille compatible avec le Sprint.

### Rédaction et découpage

| Notion                                      | Repère                                                                                                                                                              |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **User Story**                              | Rôle → action → bénéfice.                                                                                                                                           |
| **3 C — Carte, Conversation, Confirmation** | Rappel du besoin → échange → vérification.                                                                                                                          |
| **Gherkin**                                 | Soit (contexte) → Quand (action) → Alors (résultat vérifiable). Critères rédigés avec Developers et testeurs avant ou pendant le Planning. Automatisation possible. |
| **INVEST**                                  | **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.                                                                              |
| **DEEP**                                    | **D**etailed appropriately, **E**stimated, **E**mergent, **P**rioritized. Plus de détail en haut du backlog.                                                        |
| **Découpage vertical**                      | Toutes les couches nécessaires à un comportement utilisable et testable. Repère **1 à 3 jours de travail pour l’équipe**.                                           |
| **SPIDR**                                   | **S**pike (exploration), **P**aths (scénarios), **I**nterfaces, **D**ata (données), **R**ules (règles).                                                             |
| **Story Mapping**                           | Horizontal → parcours. Vertical → priorité. Première tranche horizontale → MVP.                                                                                     |

### Estimation

- **Story points** — Effort + complexité + incertitude. Comparaison à une story de référence. Estimation par les Developers.
- **Fibonacci modifiée** — 0, ½, 1, 2, 3, 5, 8, 13, 20, 40, 100. Intervalle croissant avec la taille. Au-delà de 13 ou 20 → envisager de découper. « ? » → information manquante. Tasse → pause.
- **Planning Poker** — Présentation par le PO → vote secret → révélation simultanée → explication des extrêmes → discussion → nouveau vote. Effet d’ancrage limité. Repère **2 à 3 tours**.
- **T-shirt sizing** — Extra Small (XS) à Extra Large (XL). Epics et roadmap.
- **Affinity Estimation** — Regrouper par taille proche → estimer les groupes.
- **Magic Estimation** — Placement et déplacement silencieux → repérer les cartes souvent déplacées → discussion avec le PO.
- **#NoEstimates** — Éléments de taille comparable → prévision par le débit.

### Priorisation

- **MoSCoW — Must have, Should have, Could have, Won’t have this time**
  - Must → indispensable. Should → important avec contournement. Could → si capacité. Won’t → hors de cette release.
  - Repère **Must ≤ 60 % de l’effort de la release**. Ordre à définir dans chaque catégorie.
- **Valeur / effort** — Valeur estimée par le PO et les parties prenantes. Effort estimé par les Developers.
  - Valeur forte, effort faible → *quick win*. Valeur forte, effort fort → planifier ou découper.
  - Valeur faible, effort faible → capacité restante. Valeur faible, effort fort → réexaminer ou écarter.
- **WSJF — Weighted Shortest Job First**
  - `Coût du retard = valeur métier + criticité temporelle + réduction du risque ou opportunité`
  - `WSJF = coût du retard ÷ taille`
  - Échelles relatives comparables. Score décroissant.
- **Kano** — Basique (déception si absent), performance (satisfaction croissante), enchantement (surprise qui peut devenir un attendu).
- **Buy a Feature** — Prix selon l’effort → budget fictif limité → achats seuls ou collectifs → discussion des arbitrages.
- **Contrat agile** — Budget et délai fixes, périmètre ajustable selon priorités et retours.

[Diapositives Product Backlog · p. 67 à 92](docs/AG-Slides-du-cours-complet.pdf#page=67)

## Pilotage et amélioration continue

### Suivi

- **Tableau Scrum** — Sprint Backlog visible. Mise à jour par les Developers.
- **Burndown** — Travail **restant** en points ou tâches.
  - Au-dessus de la tendance → retard possible. En dessous → avance possible. Vérifier au Daily.
  - Plateau ou chute tardive → blocage, stories trop grosses ou tests tardifs. Découper, limiter le travail simultané, tester en continu.
  - Remontée → vérifier les ajouts avec le PO, protéger le Sprint Goal.
  - Zéro atteint tôt → capacité sous-estimée ou stories surestimées à vérifier.
- **Burnup** — **Terminé cumulé** et **périmètre total**. Évolution du périmètre visible. Intersection → périmètre achevé.

### Prévision

- **Vélocité** — Somme des points conformes à la DoD par Sprint. Éléments partiels → **0 point**.
- **Nombre de Sprints** — `points restants ÷ vélocité haute` (optimiste) à `points restants ÷ vélocité basse` (prudente). Arrondi au supérieur.
- **Délai** — `nombre de Sprints × durée d’un Sprint`.
- **Cône d’incertitude** — Jusqu’à un facteur quatre dans les deux sens au départ. Révision en Review. Fourchette ou probabilité.
- **Goodhart** — Vélocité comme cible → risque d’inflation des points. Prévoir et examiner les variations au sein de la même équipe.

### Rétrospective et dette

1. **Ouvrir** — Climat de confiance.
2. **Collecter** — Faits et ressentis.
3. **Comprendre** — Causes systémiques. **5 pourquoi** → remonter du symptôme à une cause actionnable. Nombre indicatif.
4. **Décider** — **1 à 3 actions SMART**. **S**pécifiques, **M**esurables, **A**tteignables, **R**éalistes, **T**emporellement définies.
5. **Clore** — Retour sur la rétrospective et suivi au prochain Sprint.

| Format                                      | Repère                                                                    |
| ------------------------------------------- | ------------------------------------------------------------------------- |
| **Start / Stop / Continue**                 | Commencer, arrêter, continuer.                                            |
| **Starfish**                                | Keep, More, Less, Stop, Start. Réflexion → regroupement → vote → actions. |
| **Sailboat**                                | Vent → aides. Ancres → freins. Rochers → risques. Île → objectif.         |
| **4L — Liked, Learned, Lacked, Longed for** | Aimé, appris, manqué, souhaité.                                           |

- **Dette technique** — Raccourci → travail caché et changements plus lents.
- **Maîtrise** — DoD exigeante, dette visible et mesurée, discussion en rétrospective. Refactoring continu + règle du boy-scout (laisser le code plus propre).

[Diapositives Pilotage · p. 93 à 102](docs/AG-Slides-du-cours-complet.pdf#page=93)

## Fondements agiles

### Choix d’approche

- **Logiciel** — Immatériel, changeant, complexe, créatif. Défaut tardif → correction plus chère. Maintenance importante → livrer tôt, tester tôt, garder le code modifiable.
- **SDLC — Software Development Life Cycle** — Besoins → conception → implémentation → tests → déploiement → maintenance.

| Approche         | Repère                                                                                                                             |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| **Cascade**      | Phases successives et validées. Besoins et technique stables. Périmètre fixe, coût et délai estimés. Retour tardif → effet tunnel. |
| **Cycle en V**   | Besoins ↔ acceptation. Spécifications ↔ tests système. Conception générale ↔ intégration. Conception détaillée ↔ tests unitaires.  |
| **Adaptative**   | Équipe et cadence stables. Coût et délai maîtrisés, périmètre révisable, qualité préservée.                                        |
| **Incrémentale** | Ajout progressif de capacités utilisables.                                                                                         |
| **Itérative**    | Raffinement par cycles et retours.                                                                                                 |

**Matrice de Stacey** — Accord sur les exigences × certitude technique.

| Situation      | Réponse                          |
| -------------- | -------------------------------- |
| **Simple**     | Procédure.                       |
| **Compliquée** | Analyse par des experts.         |
| **Complexe**   | Essai → inspection → adaptation. |
| **Chaotique**  | Stabilisation d’abord.           |

### Empirisme et état d’esprit

- **Processus défini** — Entrées comparables → résultats prévisibles.
- **Empirisme** — Décisions à partir de l’expérience.
  - **Transparence** → travail et résultats visibles.
  - **Inspection** → repérage des écarts.
  - **Adaptation** → ajustement rapide.
- **Oignon agile** — Outils → pratiques → processus → principes → valeurs → état d’esprit.
- **État d’esprit** — Fixe → capacités vues comme innées. Croissance → capacités développables, erreurs utiles pour apprendre.

### Manifeste agile

| Priorité                  | Autre élément utile       |
| ------------------------- | ------------------------- |
| Individus et interactions | Processus et outils       |
| Logiciel opérationnel     | Documentation exhaustive  |
| Collaboration client      | Négociation contractuelle |
| Adaptation au changement  | Suivi d’un plan           |

1. Valeur utile, tôt et régulièrement.
2. Changements bienvenus, même tardifs.
3. Livraisons fréquentes, cycles courts.
4. Collaboration métier et développement chaque jour.
5. Confiance et soutien aux personnes motivées.
6. Conversation directe.
7. Logiciel opérationnel comme mesure d’avancement.
8. Rythme soutenable.
9. Excellence technique et bonne conception.
10. Simplicité et travail inutile évité.
11. Conception et exigences issues d’équipes auto-organisées.
12. Réflexion et adaptation régulières.

### Autres approches

| Approche                                      | Accent principal                                        |
| --------------------------------------------- | ------------------------------------------------------- |
| **XP — Extreme Programming**                  | Tests, binôme, intégration continue, qualité technique. |
| **DSDM — Dynamic Systems Development Method** | Coût et délai fixés, timeboxes, MoSCoW.                 |
| **FDD — Feature-Driven Development**          | Fonctionnalités métier.                                 |
| **Crystal**                                   | Pratiques adaptées à la taille et à la criticité.       |
| **Lean Software Development**                 | Valeur, réduction du gaspillage.                        |
| **Kanban**                                    | Flux visible et régulé.                                 |

[Diapositives Fondements · p. 6 à 26](docs/AG-Slides-du-cours-complet.pdf#page=6)

## Personnes et équipes

### Organisation et motivation

- **Autogestion** — Management → cap et contraintes. Équipe → qui, quoi, quand, comment.
- **Équipe feature** — Livraison de bout en bout. **Équipe composant** — Une couche, transferts entre couches.
- **Profil en T** — Expertise approfondie + compétences transversales.
- **Motivation** — Autonomie, maîtrise, sens. Récompenses externes → surtout tâches mécaniques.
- **Multitâche** — Changements de contexte → moins de temps par projet. Équipe stable et objectif commun → meilleur focus.
- **Rythme soutenable** — Heures supplémentaires prolongées → fatigue et défauts. Repère XP → 40 h par semaine, éviter deux semaines de suite en heures supplémentaires.
- **Sécurité psychologique** — Poser une question, signaler une erreur, exprimer un désaccord sans humiliation. Favorise la transparence.
- **Accords de travail** — Définis par l’équipe, revus en rétrospective.

### Délégation et accompagnement

| Niveau            | Décideur                             |
| ----------------- | ------------------------------------ |
| **1. Dire**       | Manager, puis annonce.               |
| **2. Vendre**     | Manager, puis explication.           |
| **3. Consulter**  | Manager après avis.                  |
| **4. S’accorder** | Manager et équipe.                   |
| **5. Conseiller** | Équipe après conseil.                |
| **6. S’enquérir** | Équipe, puis information du manager. |
| **7. Déléguer**   | Équipe autonome.                     |

Niveau par domaine de décision, évolutif selon maturité et confiance.

**Postures du Scrum Master**

- **Leader au service** → besoins de l’équipe.
- **Facilitateur** → échanges productifs.
- **Coach** → découverte d’une solution par l’équipe.
- **Enseignant** → transmission des connaissances.
- **Mentor** → partage d’expérience.
- **Leveur d’obstacles** → déblocage du travail.
- **Agent du changement** → évolution de l’organisation.
- **Manager** → culture et cadre d’autogestion.

### Dynamique et conflits

| Tuckman           | Accompagnement                    |
| ----------------- | --------------------------------- |
| **Formation**     | Enseigner, clarifier le but.      |
| **Tension**       | Coacher, traiter les désaccords.  |
| **Normalisation** | Faciliter les accords de travail. |
| **Performance**   | Donner plus d’autonomie.          |
| **Dissolution**   | Capitaliser, transmettre.         |

- **Stabilité** — Changement de composition → retour possible à la formation.
- **Lencioni** — Absence de confiance → peur du conflit → manque d’engagement → évitement des responsabilités → inattention aux résultats.
- **Speed Leas** — Problème → désaccord → compétition → croisade → guerre totale. Niveaux 1–2 → débat productif possible. Dès 3 → faits, intérêt commun, facilitation ou médiation.
- **Thomas-Kilmann** — Compétition, collaboration, compromis, évitement, accommodation.

[Diapositives Personnes et équipes · p. 55 à 66](docs/AG-Slides-du-cours-complet.pdf#page=55)
