# Fiche express Agile et Scrum

**Examen · PDF p. 1 à 103 · jusqu’à Zombie Scrum**

[Scrum](#scrum) · [Backlog](#backlog) · [Calculs](#calculs-et-pilotage) · [Fondements](#fondements-agiles) · [Équipes](#personnes-et-équipes)

## Scrum

**3 responsabilités · 5 événements · 3 artefacts, chacun avec un engagement**

### Équipe et responsabilités

La Scrum Team est autogérée et pluridisciplinaire. Elle compte généralement **10 personnes ou moins**.

| Qui ?             | Décision ou responsabilité                                                                               |
| ----------------- | -------------------------------------------------------------------------------------------------------- |
| **Product Owner** | Maximise la valeur. Porte le Product Goal et **ordonne** le Product Backlog.                             |
| **Developers**    | **Estiment, sélectionnent et planifient** le travail du Sprint. Adaptent leur plan et appliquent la DoD. |
| **Scrum Master**  | Établit Scrum, améliore l’efficacité de l’équipe, coache l’autogestion et fait lever les obstacles.      |

### Événements

```mermaid
flowchart LR
    P["Planning"] --> D["Travail et Daily"]
    D --> R["Review"]
    R --> T["Retrospective"]
    T --> P
```

| Événement         | Focus                                                                                      | Timebox                   |
| ----------------- | ------------------------------------------------------------------------------------------ | ------------------------- |
| **Sprint**        | Contient les autres événements. Durée fixe, suivant immédiat.                              | **≤ 1 mois**              |
| **Planning**      | Scrum Team. **Pourquoi, quoi, comment**. Produit le Sprint Backlog.                        | **8 h max.**              |
| **Daily**         | Developers. Inspecter la progression vers le Sprint Goal et adapter le plan. Format libre. | **15 min** par jour ouvré |
| **Review**        | Scrum Team + parties prenantes. Inspecter le **résultat produit** et ajuster la suite.     | **4 h max.**              |
| **Retrospective** | Scrum Team. Améliorer **la façon de travailler**. Clôt le Sprint.                          | **3 h max.**              |

- **Timeboxes** — Les maxima de Planning, Review et Retrospective valent pour un Sprint d’un mois.
- **Daily** — Le PO et le Scrum Master y participent comme Developers s’ils travaillent sur des éléments du Sprint Backlog.

### Artefacts et engagements

| Artefact            | Engagement                   | Contenu                                                            |
| ------------------- | ---------------------------- | ------------------------------------------------------------------ |
| **Product Backlog** | **Product Goal**             | Source unique du travail de l’équipe. Liste ordonnée et évolutive. |
| **Sprint Backlog**  | **Sprint Goal**              | Objectif unique + éléments sélectionnés + plan.                    |
| **Increment**       | **Definition of Done (DoD)** | Résultat utilisable, compatible avec les Increments précédents.    |

- **Definition of Done (DoD)** — Niveau de qualité commun.
- **Critères d’acceptation** — Conditions propres à une story.
- **Definition of Ready (DoR)** — Aide facultative pour préparer le travail.

### Adapter le Sprint

- **Renégocier le périmètre** — Les Developers et le PO peuvent l’ajuster en protégeant le Sprint Goal et la qualité.
- **Annuler le Sprint** — Seul le PO peut le faire si le Sprint Goal devient obsolète.
- **Story non conforme à la DoD** — Retour au Product Backlog et **0 point** de vélocité. Elle reste hors de l’Increment présenté ou livré.
- **Livrer l’Increment** — Un Increment utilisable peut être livré avant la Review.

## Backlog

### Vision et MVP

- **Vision** — Direction du produit.
- **Product Goal** — Cible mesurable.
- **MVP** — Plus petite version qui permet d’apprendre. Boucle **construire → mesurer → apprendre**.

### Rédiger et découper

- **User Story** — « En tant que [rôle], je veux [action] afin de [bénéfice]. »
- **3 C** — Carte, conversation, confirmation.
- **INVEST** — Une story est indépendante, négociable, porteuse de valeur, estimable, petite (*Small*) et testable.
- **DEEP** — Le backlog est détaillé au bon niveau, estimé, émergent et priorisé.
- **Découpage vertical** — Livrer un comportement vérifiable de bout en bout.
- **SPIDR** — Exploration (*Spike*), scénario (*Paths*), interface, données, règles.
- **Story Mapping** — Parcours en horizontal, priorité en vertical. La première tranche donne le MVP.

**Exemple Gherkin**

- **Soit** une salle déjà réservée de 14 h à 16 h.
- **Quand** je demande le créneau de 15 h à 17 h.
- **Alors** la demande est refusée.

### Estimer et prioriser

- **Refinement** — Activité continue. Le PO clarifie les éléments et les Developers les dimensionnent.
- **Story points** — Effort, complexité et incertitude, comparés à une story de référence. Échelle relative (1, 2, 3, 5, 8, 13, 20…).
- **Planning Poker** — Vote secret → révélation simultanée → explication des extrêmes → nouveau vote.

| Méthode             | À retenir                                                                                                                                                                          |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MoSCoW**          | Must indispensable, Should important, Could si capacité, Won’t hors de cette release. Repère **Must ≤ 60 %** de l’effort de la release.                                            |
| **Valeur / effort** | Prioriser les *quick wins* (valeur forte, effort faible). Découper les gros sujets utiles.                                                                                         |
| **WSJF**            | `(valeur métier + criticité temporelle + réduction du risque ou opportunité) ÷ taille`. Exemple `(5 + 3 + 2) ÷ 2 = 5`. Trier par score décroissant, puis vérifier les dépendances. |
| **Kano**            | Classe l’effet sur la satisfaction (basique, performance, enchantement).                                                                                                           |
| **Buy a Feature**   | Révèle les arbitrages avec un budget fictif.                                                                                                                                       |

## Calculs et pilotage

### Vélocité et capacité

- **Vélocité** — Points des stories conformes à la DoD par Sprint.
- **Points terminés d’après le burndown** — Avec des ajouts et des achèvements seulement, `terminé = initial + ajouté − restant`. Exemple `40 + 7 − 8 = 39`.
- **Prévision de release** — Pour 120 points à une vélocité de 18 à 22 points par Sprint, arrondir `120 ÷ 22` et `120 ÷ 18` au supérieur → **6 à 7 Sprints**.
- **Capacité** — Disponibilité en jours-personnes. Pour la même équipe dans des conditions comparables, `volume prévu = vélocité historique × capacité future ÷ capacité historique`.
- **Goodhart** — Une vélocité transformée en cible peut faire gonfler les points. Utiliser les données d’une même équipe pour prévoir et réviser la fourchette.

### Lire les graphiques

- **Burndown** — Travail **restant**. Un plateau invite à examiner les blocages, la taille des stories ou les tests tardifs. Une remontée invite à vérifier les ajouts.
- **Burnup** — **Terminé cumulé** et **périmètre total**. Les changements de portée sont visibles.

### Amélioration continue

- **Rétrospective** — Ouvrir → collecter → comprendre (*5 pourquoi*) → décider **1 à 3 actions SMART** → clore et suivre.
- **Formats**
  - **Starfish** — Keep, More, Less, Stop, Start.
  - **Sailboat** — Aides, freins, risques, but.
  - **4L** — Aimé, appris, manqué, souhaité.
- **Dette technique** — Les intérêts d’un raccourci ralentissent les changements. Rendre la dette visible, renforcer la DoD et refactorer.
- **Zombie Scrum** — Peu de retour utilisateur, peu de livraisons, rétrospectives sans effets, décisions imposées.

## Fondements agiles

### Choisir une approche

- **Stacey** — Simple → procédure. Compliqué → expertise. Complexe → essai et adaptation. Chaotique → stabilisation d’abord.
- **Cascade** — Périmètre fixé, coût et délai estimés, retour tardif.
- **Cycle en V** — Chaque niveau de conception prépare ses tests.
- **Adaptatif** — Équipe et cadence stables, périmètre révisé.
- **Incrémental** — Ajouter une capacité utilisable.
- **Itératif** — Affiner à partir des retours.

### Piliers et valeurs

- **Empirisme** — Transparence (rendre visible) → inspection (observer l’écart) → adaptation (ajuster).
- **Valeurs Scrum (CFORE)** — Courage, focus, ouverture, respect, engagement.

### Manifeste agile

| Priorité du Manifeste        | Autre élément utile       |
| ---------------------------- | ------------------------- |
| Individus et interactions    | Processus et outils       |
| Logiciel opérationnel        | Documentation exhaustive  |
| Collaboration avec le client | Négociation contractuelle |
| Adaptation au changement     | Suivi d’un plan           |

**Les 12 principes en quatre groupes**

- Livrer tôt, accueillir le changement, livrer souvent.
- Collaborer chaque jour, soutenir les personnes, parler directement.
- Mesurer par le logiciel opérationnel, tenir un rythme soutenable, soigner la technique.
- Simplifier, laisser l’équipe s’organiser, réfléchir et s’adapter régulièrement.

## Personnes et équipes

- **Autogestion** — L’équipe décide qui fait quoi, quand et comment.
- **Équipe feature** — Capacité de livrer de bout en bout.
- **Profil en T** — Spécialité profonde et compétences transversales.
- **Motivation** — Autonomie, maîtrise, sens.
- **Sécurité psychologique** — Pouvoir signaler un problème, poser une question ou contredire sans humiliation.
- **Délégation** — Dire, vendre, consulter, s’accorder, conseiller, s’enquérir, déléguer.
- **Accompagnement** — Le coach aide à trouver une solution. Le mentor partage son expérience. Le facilitateur structure l’échange.
- **Tuckman** — Formation, tension, normalisation, performance, dissolution.
- **Lencioni** — Manque de confiance → peur du conflit → manque d’engagement → évitement des responsabilités → inattention aux résultats.
- **Speed Leas** — Problème → désaccord → compétition → croisade → guerre totale. Dès la compétition, faciliter ou médier en revenant aux faits et au but commun.

Pour approfondir une notion ou refaire des exercices. [Fiche de révision](FICHE-DE-REVISION.md) · [Guide approfondi](GUIDE-APPROFONDI.md)
