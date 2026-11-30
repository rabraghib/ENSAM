# Fiche express · ERP, BPMN et Odoo

## BPMN · De l’énoncé au tracé

**BPMN** (*Business Process Model and Notation*)

### Placer les acteurs et leurs échanges

- **Participant autonome** → Pool
  - **Responsabilité interne** → Lane dans ce pool
- **Ordre des étapes dans un pool** → Flux de séquence, flèche pleine
- **Échange entre deux pools** → Flux de message, flèche en tirets
- **Donnée lue ou produite** → Objet de données, relié par une association pointillée

### Distinguer événement et activité

- **Événement · Ce qui arrive**
  - **Début** → Cercle fin
  - **Intermédiaire** → Double cercle
  - **Fin** → Cercle épais
  - **Message** → Enveloppe dans le cercle
  - **Timer** → Horloge dans le cercle
- **Activité · Ce qu’on fait**
  - **Tâche** → Rectangle arrondi, libellé avec un verbe
  - **Tâche utilisateur** → Personne
  - **Tâche manuelle** → Main
  - **Tâche de service** → Engrenage
  - **Sous-processus replié** → Petit `+` dans le rectangle

### Choisir selon le comportement attendu

| Situation                          | À tracer                              | Comportement                                          |
| ---------------------------------- | ------------------------------------- | ----------------------------------------------------- |
| Résultat connu                     | XOR (*exclusive OR*), losange `X`     | Une seule sortie selon les conditions sur les flèches |
| Réunir des alternatives            | Réunion XOR                           | Chaque arrivée passe immédiatement                    |
| Lancer tous les travaux            | AND (ET), losange `+`                 | Toutes les branches partent                           |
| Attendre tous les travaux          | Réunion AND                           | La suite attend la dernière branche                   |
| Attendre une réponse ou un délai   | Passerelle événementielle             | Le premier événement détermine la branche             |
| Interrompre une tâche à l’échéance | Timer interruptif au bord de la tâche | L’expiration arrête la tâche                          |

### Dessiner puis simuler

1. **Cadrer**
   - Identifier les participants.
   - Attribuer les responsabilités aux lanes.
   - Repérer le déclencheur.
   - Repérer les issues.
2. **Tracer**
   - Dessiner le chemin nominal.
   - Ajouter les passerelles.
   - Placer les événements d’attente.
   - Tracer les flux de message entre pools.
3. **Vérifier**
   - **Refus** · Une issue explicite.
   - **Seuil exact** · Une seule sortie applicable.
   - **Délai** · Un chemin à l’expiration.
   - **Parallèle** · La suite attend la dernière branche.

## ERP · Relier les métiers

- **ERP / PGI** (*Enterprise Resource Planning* / *progiciel de gestion intégré*) · Modules métier autour d’une base commune.
  - **Paramétrage** · Adapter les règles et les accès aux rôles.
  - **Traçabilité** · Retrouver qui a effectué une opération.
  - **Aide à la décision** · Exploiter les indicateurs issus des données communes.

### Du contact au paiement

- **CRM** (*Customer Relationship Management*) · Suivre les opportunités par étape, commercial et prochaine activité.
- **Vente** · Devis → commande → livraison → facture → paiement.

### Du besoin en composants au suivi de l’atelier

1. **MRP** (*Material Requirements Planning*) · Calculer les besoins en composants.
2. **ERP** · Émettre l’ordre de fabrication.
3. **MES** (*Manufacturing Execution System*) · Suivre l’exécution en atelier.
   - Remonter les résultats de production à l’ERP.

## Odoo · Suivre une action

- **Architecture** · Client web → serveur Python → **ORM** (*Object-Relational Mapping*) → PostgreSQL.
- **Navigation** · Menu → action → vues du modèle.
  - **Filtre** · Sélectionner les lignes.
  - **Regroupement** · Classer les lignes.

## Odoo · Choisir le mécanisme selon le besoin

### Choisir où personnaliser

- **Studio** · Présentation et automatismes simples.
- **Module Python** · Règles complexes, tests et versionnement.

### Relier les fiches

| Lien recherché                             | Champ       | Repère                |
| ------------------------------------------ | ----------- | --------------------- |
| Une cible par fiche                        | `Many2one`  | Clé étrangère         |
| Fiches qui pointent vers la fiche courante | `One2many`  | Inverse du `Many2one` |
| Plusieurs liens de chaque côté             | `Many2many` | Table de liaison      |

### Obtenir une valeur ou contrôler son enregistrement

| Besoin                                   | Mécanisme                                    |
| ---------------------------------------- | -------------------------------------------- |
| Reprendre la valeur d’un champ lié       | `related`                                    |
| Dériver une valeur de ses dépendances    | `compute`                                    |
| Regrouper les fiches par valeur calculée | Calcul stocké                                |
| Proposer une valeur à la saisie          | `onchange`                                   |
| Refuser une valeur invalide à l’écriture | Contrainte serveur                           |
| Garantir l’unicité en base               | Contrainte SQL (*Structured Query Language*) |

### Déclencher une action

- **Transition d’état** · Le bouton appelle la méthode serveur qui vérifie la transition.
- **Automatisation** · Déclencheur → condition → action.

### Étendre l’existant

- **Extension d’un modèle** · `_inherit`.
- **Extension d’une vue**
  - **`inherit_id`** · Choisir la vue de base.
  - **XPath** · Cibler l’élément à modifier.

### Vérifier un accès

1. **Groupe** · Identifier le rôle.
2. **ACL** (*Access Control List*) · Vérifier l’opération sur le modèle.
3. **Règle d’enregistrement** · Vérifier les lignes accessibles.

**Visibilité dans une vue** · Présentation de l’interface.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
