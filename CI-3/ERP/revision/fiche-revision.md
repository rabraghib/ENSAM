# Fiche de révision · ERP, BPMN et Odoo

**Périmètre** · Chapitres C01 à C04 et notions générales des travaux pratiques (TP).

**Priorité** · Concepts du cours et exercice de modélisation BPMN sur papier.

## 1. BPMN · Passer de l’énoncé au diagramme

La **BPMN** (*Business Process Model and Notation*) représente le déroulement d’un processus métier, de son déclenchement à ses issues.

### Délimiter le processus · Qui intervient ?

- **Pool** · Participant autonome.
  - **Pool ouvert** (*white box*) · Montre les étapes internes du participant.
  - **Pool fermé** (*black box*) · Montre la frontière du participant et ses échanges.
  - **Lane** · Attribue les tâches à un rôle, un service ou un système au sein du pool.

### Tracer le déroulement · Que se passe-t-il ?

- **Événement** · Fait qui déclenche le processus, survient en cours de route ou marque une issue.
  - **Début** · Cercle fin.
  - **Intermédiaire** · Double cercle.
  - **Fin** · Cercle épais.
  - **Message** · Enveloppe dans le cercle.
  - **Délai** · Horloge dans le cercle.
  - **Libellé** · Fait survenu, par exemple « Demande reçue ».
- **Activité** · Rectangle arrondi nommé avec un verbe à l’infinitif.
  - **Tâche** · Activité indivisible au niveau de détail choisi.
  - **Sous-processus replié** · Activité décomposable, marquée par un petit `+` dans le rectangle.

| Qui exécute la tâche ?                                | Type        | Symbole   |
| ----------------------------------------------------- | ----------- | --------- |
| Une personne assistée par l’application               | Utilisateur | Personne  |
| Une personne qui travaille sans l’application         | Manuelle    | Main      |
| Un système qui effectue automatiquement le traitement | Service     | Engrenage |

### Relier les éléments · Qu’est-ce qui circule ?

- **Flux de séquence** · Ordonne les étapes au sein d’un même pool.
  - **Tracé** · Flèche pleine qui peut traverser les lanes.
- **Flux de message** · Représente un échange entre deux pools.
  - **Tracé** · Flèche en tirets avec un petit cercle à l’origine et une pointe ouverte.
  - **Libellé** · Nom de l’information échangée.
- **Objet de données** · Représente une donnée lue ou produite.
  - **Symbole** · Document à coin replié.
  - **Lien** · Association de données en pointillés vers l’élément concerné.

### Choisir une passerelle · Décision, parallèle ou attente ?

| Situation dans l’énoncé                    | Passerelle                                                    | À l’ouverture                             | À la réunion                       |
| ------------------------------------------ | ------------------------------------------------------------- | ----------------------------------------- | ---------------------------------- |
| Le résultat est déjà connu                 | XOR (*exclusive OR*, OU exclusif) · Losange `X`, parfois vide | Une sortie selon le résultat              | Chaque arrivée passe immédiatement |
| Toutes les branches doivent être exécutées | AND (ET parallèle) · Losange `+`                              | Toutes les sorties partent                | La suite attend toutes les entrées |
| La suite dépend d’un événement à venir     | Passerelle événementielle                                     | Le premier événement déclenche sa branche | —                                  |

- **XOR · Préparer la décision**
  - Placer une tâche avant le losange si le résultat reste à établir.
  - Écrire les conditions sur les flèches de sortie.
  - Vérifier qu’une seule condition peut s’appliquer à la fois.
  - Couvrir les cas restants par une sortie par défaut si nécessaire.
- **AND · Vérifier la synchronisation**
  - La branche la plus lente détermine quand la suite peut commencer.
  - Une réunion AND peut se bloquer après un XOR si une branche attendue n’a jamais été lancée.
- **Passerelle événementielle · Attendre une réponse ou une échéance**
  - Placer un événement intermédiaire de réception sur une sortie.
  - Placer un événement intermédiaire timer sur l’autre sortie.

### Gérer une échéance pendant une tâche

- **Timer interruptif** · Horloge à double contour continu attachée au bord de la tâche.
  - **Chemin normal** · Part de la tâche quand elle se termine.
  - **Chemin d’exception** · Part de l’horloge quand le délai expire et la tâche s’arrête.

### Tracer et vérifier sur papier

1. **Cadrer**
   - Repérer le déclencheur.
   - Repérer chaque issue distincte.
   - Identifier les participants autonomes.
   - Répartir les responsabilités internes en lanes.
2. **Dessiner**
   - Partir d’un événement de début par processus dans les exercices du cours.
   - Tracer d’abord le chemin nominal dans les lanes concernées.
   - Dessiner une fin pour chaque issue distincte.
   - Ajouter les passerelles.
   - Ajouter les événements d’attente.
   - Tracer les échanges entre pools.
   - Relier chaque réponse attendue à la tâche ou à l’événement de réception.
3. **Simuler**
   - **Refus** · Suivre la branche jusqu’à sa fin.
   - **Seuil exact** · Vérifier qu’une seule sortie s’applique à la valeur du seuil.
   - **Délai** · Suivre le chemin déclenché par l’expiration du timer.
   - **Parallèle** · Vérifier que la suite attend la branche la plus lente.

### Entraînement court · Décider puis synchroniser

#### Énoncé

- Un service reçoit une demande d’un usager.
- Si la demande est irrecevable, le service informe l’usager du refus.
- Si la demande est recevable, deux équipes effectuent des contrôles indépendants.
- Le service envoie sa réponse lorsque les deux contrôles sont terminés.

#### Corrigé

```text
○ Demande reçue
↓
Examiner la demande
↓
◇X Recevable ?
├─ [Non] → Notifier le refus → ● Demande refusée
└─ [Oui] → ◇+
           ├→ Contrôler les pièces ───────┐
           └→ Vérifier les informations ──┴→ ◇+ → Envoyer la réponse → ● Dossier traité
```

- **Pool Service** · Une lane pour la gestion du dossier et une par équipe de contrôle.
- **Pool Usager** · Participant externe.
- **Messages entre les pools**
  - **Demande** · Du pool Usager vers le début marqué d’une enveloppe.
  - **Refus** · De « Notifier le refus » vers le pool Usager.
  - **Réponse** · De « Envoyer la réponse » vers le pool Usager.

[TD BPMN · Autres énoncés](../Docs/TD%2001%20-%20Analyse%20des%20processus%20avec%20BPMN%20-%20EnsamienHub.pdf)

## 2. ERP · Suivre les données d’un métier à l’autre

### Du système d’information à la base commune

- **Système d’information (SI)** · Ensemble des acteurs, applications, données et flux de l’organisation.
- **ERP / PGI** (*Enterprise Resource Planning* / *progiciel de gestion intégré*) · Coordonne les fonctions métier autour d’une base commune.
  - **Modules métier** · Ventes, achats, stock, production, comptabilité, projets, ressources humaines et maintenance.
  - **Interfaces d’intégration** · Permettent aux applications du SI d’échanger des données avec l’ERP.
  - **Évolution du SI** · L’intégration permet d’ajouter des fonctions aux applications existantes.

### Ce que permet une base commune

- **Réutiliser les données** · La vente, le stock et la comptabilité peuvent partager la même référence.
  - **Qualité des données** · Moins de ressaisies et d’erreurs.
  - **Réactivité des services** · Les équipes se coordonnent en suivant la même commande.
  - **Planification** · Les données partagées facilitent les approvisionnements.
  - **Aide à la décision** · Les indicateurs s’appuient sur les données communes.
- **Adapter l’ERP aux métiers** · Le paramétrage ajuste les règles, les autorisations et l’espace de travail selon les rôles.
  - **Traçabilité** · Retrouver l’auteur d’une opération.
- **Évaluer le projet** · Le retour sur investissement (ROI, *Return on Investment*) compare gains et coûts sur la même période.
  - **Coûts à inclure** · Installation, licences, formation et support.

### Des relations commerciales aux opérations de stock

| Fonction             | Outil                                    | Rôle                                                                                 |
| -------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------ |
| Relation client      | CRM (*Customer Relationship Management*) | Suivre les opportunités dans un pipeline par étape, commercial et prochaine activité |
| Relation fournisseur | SRM (*Supplier Relationship Management*) | Gérer les relations avec les fournisseurs                                            |
| Entrepôt             | WMS (*Warehouse Management System*)      | Gérer les opérations de l’entrepôt                                                   |

- **Flux de vente** · Devis → commande confirmée → livraison et mouvement de stock → facture → paiement → rapprochement comptable.
- **Flux d’achat** · Demande → approbation → commande fournisseur → réception et entrée en stock → contrôle de la facture → comptabilisation.

### De la demande à la production réalisée

1. **Calculer les besoins en articles · MRP** (*Material Requirements Planning*)
   - **Demande indépendante** · Besoin en produits finis exprimé par le marché ou le client.
   - **Besoin dépendant** · Besoin en composants déduit des quantités à fabriquer et de la nomenclature.
   - **Stock disponible** · Quantité à prendre en compte avant de proposer un approvisionnement.
   - **Résultat** · Articles à approvisionner ou fabriquer, quantités et dates.
2. **Vérifier la capacité · CRP** (*Capacity Requirements Planning*)
   - Le CRP compare la charge à la capacité disponible.
3. **Lancer la production · Ordre de fabrication (OF)**
   - L’ERP planifie et transmet l’ordre à l’atelier.
4. **Suivre l’exécution · MES** (*Manufacturing Execution System*)
   - Le MES suit la production réelle en atelier.
   - Il remonte les quantités produites, les temps, les incidents et les résultats qualité.

**Périmètre de planification** · Le **MRP II** (*Manufacturing Resource Planning*) étend la planification à l’ensemble des ressources de fabrication.

### Cartographier les données d’une opération

- **Décrire la situation actuelle**
  - Quelle donnée est collectée ?
  - Comment est-elle acquise ?
  - Où est-elle stockée ?
- **Préparer la digitalisation**
  - Quelle évolution proposer ?
  - Quel impact en attendre ?

## 3. Odoo · De l’action de l’utilisateur aux données

### Ce que fait chaque couche

**Client web ⇄ serveur Python (logique métier et ORM) ⇄ PostgreSQL**

1. **Client web** · Envoie une requête à partir de l’action de l’utilisateur.
2. **Serveur Python** · Exécute la logique métier.
   - **ORM** (*Object-Relational Mapping*, correspondance objet-relationnel) · Traduit les opérations sur les modèles en accès à la base.
   - **Droits** · Le serveur les contrôle lors des opérations sur les enregistrements.
3. **PostgreSQL** · Stocke les données métier et les objets techniques, comme les vues et les menus.
4. **Réponse** · Le serveur renvoie le résultat au client web.

### Ouvrir et consulter les données

**Menu → action → vues du modèle**

- **Menu** · Lance l’action choisie par l’utilisateur.
- **Action** · Indique le modèle à ouvrir, les vues et les paramètres initiaux éventuels.

| Besoin                                           | Vue        |
| ------------------------------------------------ | ---------- |
| Consulter ou modifier une fiche                  | Formulaire |
| Comparer des fiches ligne par ligne              | Liste      |
| Suivre des fiches par étape sous forme de cartes | Kanban     |
| Proposer des filtres et des regroupements        | Recherche  |
| Situer des événements à leurs dates              | Calendrier |
| Visualiser des périodes et leur chevauchement    | Gantt      |
| Agréger des mesures dans un tableau              | Pivot      |
| Visualiser des mesures agrégées                  | Graphique  |

- **Dans la vue de recherche**
  - **Filtre** · Sélectionne les enregistrements qui répondent à un critère.
  - **Regroupement** · Classe les enregistrements selon la valeur d’un champ.
- **Dans la présentation d’un champ**
- **Widget** · Adapte l’affichage ou la saisie du champ.
- **Mode développeur** · Permet d’inspecter les noms techniques et les vues héritées.

### Déclencher un traitement

- **Règle d’automatisation** · Modèle → déclencheur → condition → action.
  - **Déclencheur** · Lance la règle lors d’un événement comme un changement d’étape ou une échéance.
  - **Condition** · Détermine les fiches concernées.
  - **Action automatisée** · Exécute le traitement prévu, comme mettre à jour une fiche, envoyer un e-mail ou créer une activité.
- **Action contextuelle** · Traite les fiches sélectionnées par l’utilisateur.
- **Approbation** · Soumet l’exécution d’un bouton à une validation.

### Suivre ou restituer les informations

- **Chatter** · Regroupe les messages, les activités et les changements suivis.
- **Rapport imprimable** · Une action de rapport produit le document à partir d’un gabarit **QWeb**.

### Choisir comment personnaliser Odoo

- **Studio · Adapter visuellement l’application**
  - Personnaliser les champs, les vues, les rapports et les automatismes simples.
  - Enregistrer les personnalisations dans la base.
  - Exporter les personnalisations pour les transférer vers une autre base.
- **Module Python · Développer des règles complexes ou des intégrations réutilisables**
  - Versionner le code, les dépendances et les fichiers de configuration.
  - Vérifier les règles métier avec des tests automatisés.
- **Approche hybride · Combiner les deux**
  - Confier le cœur métier au module Python.
  - Confier les ajustements de présentation à Studio.
- **Passage de Studio à un module**
  - Inventorier les personnalisations existantes.
  - Transférer les données vers les champs du module.

#### Vérifier la compatibilité de l’édition et de l’hébergement

| Édition    | Ce qu’elle fournit                        |
| ---------- | ----------------------------------------- |
| Community  | Socle libre                               |
| Enterprise | Applications supplémentaires, dont Studio |

| Hébergement | Gestion                                       | Personnalisation             |
| ----------- | --------------------------------------------- | ---------------------------- |
| Odoo Online | Service hébergé                               | Studio selon l’offre         |
| Odoo.sh     | Plateforme gérée reliée à Git                 | Modules Python personnalisés |
| On-premise  | Infrastructure administrée par l’organisation | Modules Python personnalisés |

## 4. Module Odoo · Définir les objets métier

### Du module aux objets qu’il installe

- **Module** · Unité d’installation et de mise à niveau.
  - **Manifeste** · Déclare les dépendances et les fichiers à charger.
  - **Fichiers d’initialisation** · Importent les modèles Python.
  - **Fichiers déclaratifs** · Décrivent les vues, actions, menus et droits, principalement en XML ou CSV.
- **Identifiant externe** (`module.identifiant`) · Permet à un objet d’en référencer un autre entre fichiers ou modules.
  - **Ordre de chargement** · Chaque objet doit être défini avant son utilisation.
    - Charger le groupe avant les droits qui le référencent.
    - Charger l’action avant le menu qui la lance.

### Du modèle aux fiches manipulées par l’ORM

- **Modèle** · Définit la structure et le comportement d’un objet métier.
  - **Enregistrement** · Fiche individuelle créée à partir du modèle.
  - **Champ** · Propriété typée de la fiche, comme un texte, un nombre, une date, un booléen, un choix ou une relation.
  - **Recordset** · Ensemble de zéro, un ou plusieurs enregistrements du même modèle.
- **Environnement** · Donne accès aux modèles, à l’utilisateur et au contexte.
  - **Contexte** · Transmet des paramètres d’exécution, par exemple une valeur par défaut ou un filtre initial.

Les opérations **CRUD** (*Create, Read, Update, Delete*) servent à créer, lire, modifier et supprimer des enregistrements.

| Opération ORM | Usage                         |
| ------------- | ----------------------------- |
| `create`      | Créer des enregistrements     |
| `search`      | Chercher par critères         |
| `browse`      | Cibler par identifiants       |
| `write`       | Modifier des enregistrements  |
| `unlink`      | Supprimer des enregistrements |

- **Domaine** · Définit les critères de sélection des enregistrements.
  - **Critère** · Champ / opérateur / valeur.
  - **Combinaison** · ET, OU ou NON.

### Relier les fiches de deux modèles

| Relation    | Enregistrements liés                                    | Stockage                                      |
| ----------- | ------------------------------------------------------- | --------------------------------------------- |
| `Many2one`  | Au plus une cible par fiche                             | Clé étrangère dans le modèle portant le champ |
| `One2many`  | Fiches dont le `Many2one` pointe vers la fiche courante | Clé étrangère du `Many2one` inverse           |
| `Many2many` | Plusieurs liens de chaque côté                          | Table de liaison                              |

- **Suppression de la cible d’un `Many2one`**
  - **`set null`** · Efface la référence si le champ l’autorise.
  - **`restrict`** · Bloque la suppression de la cible.
  - **`cascade`** · Supprime les enregistrements qui référencent la cible.

### Étendre un modèle ou une vue existante

- **Héritage de modèle**
  - **`_inherit` seul** · Étend un modèle en place.
  - **`_inherit` avec un nouveau `_name`** · Crée un modèle distinct qui reprend le modèle hérité.
  - **`_inherits`** · Expose par délégation les champs d’un modèle lié.
  - **`super()`** · Réutilise le comportement de la méthode parente.
- **Héritage de vue**
  - **`inherit_id`** · Désigne la vue de base.
  - **XPath** · Cible l’élément de la vue à modifier.

## 5. Odoo · Appliquer les règles métier et les droits

### D’où vient la valeur d’un champ ?

- **Valeur d’une fiche liée · `related`**
  - Suit une relation pour récupérer la valeur.
- **Valeur calculée à partir de dépendances · `compute`**
  - **`@api.depends`** · Déclare les champs qui déclenchent le recalcul.
  - **`store=True`** · Stocke le résultat pour permettre le tri et le regroupement en base.
- **Valeur suggérée pendant la saisie · `onchange`**
  - Propose une valeur modifiable dans le formulaire.
  - L’aide à la saisie est réservée au formulaire.

### À quel niveau valider les données ?

- **Contrainte Python · `@api.constrains`**
  - Vérifie les règles métier lors des écritures ORM sur les champs surveillés.
  - Lève une `ValidationError` pour bloquer une donnée invalide.
  - Couvre les écritures directes et les imports qui touchent les champs surveillés.
- **Contrainte SQL** (*Structured Query Language*)
  - Protège un invariant directement dans la base.
  - Garantit l’unicité même lors d’écritures concurrentes.

### Comment contrôler un changement d’état ?

- **État** · Étape courante de l’enregistrement.
  - **Barre d’état** · Affiche cette étape dans le formulaire.
- **Bouton de transition** · Appelle une méthode serveur.
  - Vérifier que la transition est permise depuis l’état courant.
  - Vérifier que les prérequis métier sont satisfaits.
  - Signaler une action impossible avec `UserError`.

### Qui peut effectuer quelle opération sur quelles données ?

- **Groupes · Quel est le rôle de l’utilisateur ?**
  - Un groupe peut impliquer l’appartenance à d’autres groupes.
- **Droits d’accès (ACL, *Access Control List*) · Quelles opérations sur le modèle ?**
  - Les opérations CRUD accordées par les groupes s’ajoutent.
  - Le serveur refuse une opération si aucune ACL applicable ne l’autorise.
- **Règles d’enregistrement · Quelles lignes pour l’opération autorisée ?**
  - Toutes les règles globales applicables doivent être satisfaites.
  - Parmi les règles de groupe applicables, une règle satisfaite suffit si les règles globales sont respectées.
- **Sécurité des champs · Quels champs ?**
  - Restreindre l’accès dans la définition du champ au niveau du modèle.
- **Visibilité de l’interface · Que voit l’utilisateur dans les vues ?**
  - Le masquage agit sur la présentation des menus, des boutons et des champs.
  - Une action déclenchée par un bouton passe aussi par les contrôles serveur.

## 6. Odoo · Développer et mettre en service un module

### Où tournent le code et la base ?

- **Docker Compose** · Orchestre les services Odoo et PostgreSQL.
  - **Image** · Fournit le logiciel prêt à exécuter.
  - **Conteneur** · Exécute une instance de l’image.
  - **Volume** · Conserve les données du service.
  - **Montage de dossier** · Rend le code local accessible dans le conteneur.

### Comment appliquer une modification ?

| Modification                              | Action                    | Effet                             |
| ----------------------------------------- | ------------------------- | --------------------------------- |
| Code Python                               | Redémarrer Odoo           | Recharger le code                 |
| Schéma, vues, données déclarées ou droits | Mettre à niveau le module | Appliquer les changements en base |

Un changement Python qui modifie le schéma demande un redémarrage suivi d’une mise à niveau.

### Quelles fonctions ajouter au module ?

| Besoin                                      | Fonction Odoo   |
| ------------------------------------------- | --------------- |
| Guider une saisie temporaire                | Assistant       |
| Répéter un traitement à intervalle régulier | Tâche planifiée |
| Générer des références                      | Séquence        |
| Exposer une route                           | Contrôleur HTTP |
| Personnaliser l’interface web               | Composant OWL   |

### Que vérifier avant la mise en service ?

- **Règles métier** · Tester les validations et les transitions d’état.
- **Accès** · Tester les opérations permises à chaque rôle.
- **Performance** · Traiter les enregistrements par lots pour réduire les requêtes.
- **Migration** · Vérifier la mise à niveau sur une copie.
- **Restauration** · Restaurer ensemble la base et le *filestore* des pièces jointes.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
