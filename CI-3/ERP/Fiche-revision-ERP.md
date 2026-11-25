# Fiche de révision ERP, BPMN et Odoo

**Priorité examen** · Savoir dessiner et justifier un BPMN, expliquer l’intégration d’un ERP et choisir le bon mécanisme dans Odoo. Les commandes sont regroupées en fin de fiche.

[BPMN et exercices](#1-bpmn--dessiner-un-processus) · [ERP et flux métier](#2-erp--intégrer-les-flux-métier) · [Odoo et Studio](#3-odoo--architecture-studio-et-crm) · [Logique et sécurité](#4-module-odoo--modèles-logique-et-sécurité) · [Commandes et formules](#5-commandes-formules-et-repères)

## 1. BPMN — Dessiner un processus

**BPMN** (*Business Process Model and Notation*) représente l’enchaînement des activités, les événements, les décisions, les responsabilités et les échanges d’un processus métier.

### Symboles à savoir tracer

| Symbole                                          | Signification et usage                                                                                                                                                                                                                                              |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cercle fin **○**                                 | **Début**. Événement déclencheur, sans flux de séquence entrant. Pour les exercices du cours, partir d’un début par processus représenté.                                                                                                                           |
| Cercle double **◎**                              | **Intermédiaire**. Réception d’un message (enveloppe), échéance (horloge), etc. Un timer interruptif attaché au bord d’une tâche a une bordure continue et interrompt cette tâche lorsqu’il se déclenche.                                                           |
| Cercle épais **◯**                               | **Fin**. Résultat du chemin, sans flux de séquence sortant. Plusieurs fins sont possibles, par exemple « Commande expédiée » et « Commande refusée ».                                                                                                               |
| Rectangle arrondi                                | **Activité**, nommée avec un verbe à l’infinitif. **Tâche** = unité indivisible au niveau de détail choisi. **Sous-processus** = activité décomposable, marquée d’un petit `+` en bas quand son détail est masqué. Une flèche circulaire marque une boucle.         |
| Rectangle arrondi + personne ou engrenage        | **Tâche utilisateur** (personne assistée par l’application, ex. « Saisir la facture ») ou **tâche de service** (traitement automatique, ex. « Mettre à jour le stock »). Une tâche manuelle se fait sans assistance de l’application.                               |
| Losange **X**                                    | **XOR** (exclusive). À l’ouverture, une seule sortie est suivie selon les données. Nommer les conditions sur les flèches et prévoir un cas par défaut si nécessaire (petit trait oblique sur le flux). À la réunion, le passage continue dès qu’une branche arrive. |
| Losange **+**                                    | **AND** (parallèle). À l’ouverture, toutes les sorties sont lancées. À la réunion, la suite attend toutes les entrées. Une branche inachevée bloque la suite au point de synchronisation.                                                                           |
| Grand cadre et bandes                            | **Pool** = participant autonome, par exemple Entreprise ou Fournisseur. Une *white box* montre son processus, une *black box* montre seulement sa frontière. **Lane** = rôle, service ou système interne responsable d’activités dans ce pool.                      |
| Trait plein, pointe pleine                       | **Flux de séquence**. Il ordonne les étapes dans un même pool et peut traverser ses lanes.                                                                                                                                                                          |
| Tirets, petit cercle au départ et pointe ouverte | **Flux de message**. Échange nommé entre deux pools, par exemple « Demande de paiement ». Pour une *black box*, la flèche peut toucher le bord du pool.                                                                                                             |
| Document à coin replié et association pointillée | **Objet de données**, par exemple devis, facture ou OF. Indique une donnée lue, produite ou transmise par une activité. Le flux de séquence porte l’ordre des activités.                                                                                            |

**Reconnaître le cas à l’énoncé**

- **« Si… sinon… »** → XOR après l’activité qui fournit le résultat. Écrire, par exemple, `< 5 000 MAD` et `≥ 5 000 MAD` sur les sorties.
- **« En parallèle… quand tout est terminé… »** → AND pour ouvrir les branches, AND pour les synchroniser. Une réunion XOR laisse passer les arrivées séparément.
- **« Confirmation ou expiration après 48 h »** → réception de message avec timer interruptif attaché, ou passerelle événementielle suivie de deux événements d’attente (message et timer). Le premier événement qui survient détermine la suite.
- **« Envoyer au fournisseur / au prestataire »** → pool externe et flux de message portant le nom de l’information échangée.

### Méthode de dessin sur papier

1. Souligner le **déclencheur** et les **résultats possibles**. Lister les participants externes puis les responsabilités internes.
2. Dessiner les pools et les lanes. Tracer le scénario normal de gauche à droite avec les tâches dans le bon couloir.
3. Ajouter les alternatives, les travaux parallèles et les délais. Vérifier où les branches se rejoignent et lesquelles doivent être attendues.
4. Ajouter les messages aux frontières. Nommer les tâches, les messages et chaque condition utile. Ajouter les documents si l’énoncé les demande.
5. Suivre chaque chemin du doigt. Vérifier un cas nominal, chaque refus, la valeur au seuil, la branche parallèle lente et le délai expiré selon l’énoncé.

**Exemple du cours** · Dans la pizzeria, saisir la commande → **AND** [préparer la commande ∥ émettre la facture] → **AND** → livrer → encaisser. Gestionnaire, pizzaïolo et livreur occupent trois lanes du même pool. Pour une réduction conditionnée à la carte de fidélité, utiliser un **XOR** et réunir les branches avant l’encaissement.

### Exercice corrigé — Commande en ligne avec paiement (TD, ex. 5)

**À dessiner** · Le client soumet une commande. L’ERP vérifie le stock. S’il est insuffisant, l’ERP crée une demande de réapprovisionnement. Sinon, il demande le paiement à un prestataire externe. Un paiement accepté déclenche la préparation et l’expédition. En cas de refus, le client est informé.

**Corrigé** · Dessiner **Client** et **Prestataire de paiement** en pools externes *black box*. Dans **Entreprise**, placer « Préparer la commande » et « Expédier la commande » dans la lane **Magasin**, et les autres étapes dans la lane **ERP**.

```mermaid
flowchart TB
    C["Client"]
    P["Prestataire de paiement"]
    subgraph E["Entreprise"]
        S(("Commande reçue")) --> O("Créer la commande")
        O --> V("Vérifier le stock")
        V --> X{"X"}
        X -->|Stock insuffisant| R("Demander le réapprovisionnement")
        R --> FR(("Réapprovisionnement demandé"))
        X -->|Stock suffisant| D("Demander le paiement")
        D --> M((("Résultat reçu")))
        M --> Y{"X"}
        Y -->|Accepté| A("Préparer la commande")
        A --> B("Expédier la commande")
        B --> FE(("Commande expédiée"))
        Y -->|Refusé| I("Informer le client")
        I --> FI(("Paiement refusé"))
    end
    C -. Commande .-> S
    D -. Demande de paiement .-> P
    P -. Résultat du paiement .-> M
    I -. Avis de refus .-> C
    classDef fin stroke-width:4px
    class FR,FE,FI fin
```

**Sur papier**, dessiner l’enveloppe dans le début et dans l’événement intermédiaire de réception. Marquer « Vérifier le stock » comme tâche de service. Pour les messages, utiliser tirets, cercle de départ et pointe ouverte. Le chemin de stock insuffisant se termine à la création de la demande. La réception physique de la commande peut être détaillée dans le pool Client si l’on ouvre son processus.

### Exercice corrigé — Traitement parallèle (TD, ex. 7)

**À dessiner** · Après validation d’une commande, préparer les produits, les documents et le transport. Expédier seulement quand les trois préparations sont terminées.

```mermaid
flowchart LR
    S((" ")) --> V("Valider la commande")
    V --> A{"+"}
    A --> P("Préparer les produits")
    A --> D("Préparer les documents")
    A --> T("Préparer le transport")
    P --> J{"+"}
    D --> J
    T --> J
    J --> X("Expédier la commande")
    X --> F((" "))
    classDef fin stroke-width:4px
    class F fin
```

**Sur papier**, nommer le début « Commande à traiter » et la fin « Commande expédiée ». Le premier losange lance les trois travaux. Le second attend les trois arrivées. Si le transport tarde, l’expédition attend.

### Les autres cas du TD

| Cas                        | Points à retrouver de mémoire                                                                                                                                                                                                                                                                                                                                                                                                                             |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Commande client**     | Pool Entreprise avec Commercial, ERP et Magasin. Saisir → vérifier le stock → **XOR**. Disponible → valider → préparer → organiser l’enlèvement et la livraison → générer la facture. Indisponible → informer le client → fin. Si les échanges avec le client ou le transporteur externe sont dessinés, les placer dans des pools distincts.                                                                                                              |
| **2. Achat**               | Stock bas → demande → analyse → **XOR**. `< 5 000 MAD` → approbation automatique. `≥ 5 000 MAD` → approbation du directeur. Après approbation → rechercher un fournisseur → demander des devis → choisir → envoyer le bon de commande → réceptionner → mettre le stock à jour (service ERP) → enregistrer la facture. Au moins trois lanes côté entreprise, par exemple Demandeur, Direction, Achats, Magasin et ERP. Fournisseur en pool externe.        |
| **3. Facture fournisseur** | Facture reçue → saisie (utilisateur) → recherche et comparaison avec la commande (service ERP) → **XOR** « Écart ? ». Si conforme, valider. En cas d’écart, les Achats vérifient, corrigent et acceptent, ou demandent une facture corrigée au fournisseur. **3-way matching** = bon de commande + bon de réception + facture fournisseur. Contrôler fournisseur, articles, quantités et prix.                                                            |
| **4. Recrutement**         | Demande → contrôle RH → décision de la direction (**XOR**). Refus → fin. Accord → publication → réception de CV → filtrage automatisable → convocation → entretiens. **AND** possible si les entretiens technique et RH sont indépendants, avec réunion avant décision. **XOR** pour la sélection puis pour l’acceptation du candidat. En cas d’accord, transférer identité, coordonnées et informations d’embauche utiles pour créer le dossier salarié. |
| **6. Délai transporteur**  | Envoyer la demande de prise en charge au pool Transporteur → tâche « Recevoir la confirmation » avec un **timer interruptif de 48 h** attaché. Confirmation reçue → continuer la livraison. Timer → générer une alerte (ERP) → choisir un autre transporteur (responsable logistique) → renvoyer la demande si le scénario prévoit une relance. L’horloge expire automatiquement et retire l’attente de la confirmation initiale.                         |

## 2. ERP — Intégrer les flux métier

**ERP / PGI** (*Enterprise Resource Planning* / *Progiciel de gestion intégré*) = applications métier modulaires qui coordonnent les processus autour d’une **base de données commune**. Un client, un produit ou une commande sert de référence aux services concernés. Les opérations d’un service déclenchent celles d’autres services sans ressaisie systématique.

| Notion                        | À retenir                                                                                                                                                                                                                                                                                                                                                             |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Système d’information**     | Acteurs, données, outils et flux entre services (production, commercial, magasin, achats, finance, RH, SAV) et partenaires externes. L’évolution du SI repose sur l’interdépendance des applications, les interfaces adaptées aux métiers et l’intégration de nouvelles fonctions (mobilité, IoT, analytique).                                                        |
| **Caractéristiques de l’ERP** | Base partagée, couverture de la gestion, modularité, paramétrage, aide à la décision et architecture ouverte aux intégrations.                                                                                                                                                                                                                                        |
| **Paramétrage**               | Adapter la base aux pratiques métier, les autorisations aux rôles et l’interface au poste de travail. La traçabilité permet de retrouver qui a fait quoi. Dans Odoo, l’administrateur gère la base et les accès, le développeur personnalise, l’utilisateur effectue les opérations autorisées.                                                                       |
| **Modules**                   | CRM et ventes, achats et SRM, stocks et inventaires, production et nomenclatures (*BOM*), comptabilité générale et analytique, projets, RH, maintenance (GMAO), SAV. **CRM** = gestion de la relation client. **SRM** = gestion de la relation fournisseur. **WMS** = gestion opérationnelle de l’entrepôt. **GPAO** = gestion de production assistée par ordinateur. |
| **Bénéfices**                 | Moins de ressaisies, d’erreurs et de tâches répétitives. Meilleure traçabilité, réactivité, relation client, capacité de vente et optimisation des prix et des approvisionnements.                                                                                                                                                                                    |
| **Coûts et ROI**              | Achat/licences, installation et formation, puis support. **ROI** = retour sur investissement, à comparer sur une période donnée avec les économies et bénéfices attendus.                                                                                                                                                                                             |
| **Offres**                    | Le cours cite SAP, Oracle et Microsoft Dynamics côté commercial, ainsi qu’Odoo Community, Openbravo et ERP5 côté libre. Odoo possède aussi une édition Enterprise.                                                                                                                                                                                                    |

**De la planification à l’intégration**

| Repère du cours                                            | Question résolue                                                                                                                                                                                         |
| ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1965 — MRP** (*Material Requirements Planning*, Orlicky) | Quels composants et matières faut-il, et quand ? Les produits finis répondent généralement à une demande indépendante. Les besoins des composants dépendent de la nomenclature et du plan de production. |
| **1971 — CRP** (*Capacity Requirements Planning*)          | Les postes peuvent-ils absorber la charge ? Calcul des charges et des besoins en capacité, en lien avec le **MPS** (*Master Production Schedule*, plan directeur de production).                         |
| **1979 — MRP II** (*Manufacturing Resource Planning*)      | Comment planifier l’ensemble des ressources de fabrication ?                                                                                                                                             |
| **À partir des années 1990 — ERP**                         | Comment intégrer la fabrication, les achats, les ventes, la finance et les autres fonctions ? Le cours cite aussi PRP (besoins des projets), NRP (ressources en réseau) et MRP III (besoins financiers). |

**Flux intégrés typiques**

- **Vente** · Opportunité CRM → devis → confirmation en commande client → bon de livraison → livraison → facture → paiement puis rapprochement comptable. La commande, le mouvement de stock et la facture restent liés dans la base.
- **Achat** · Demande → approbation → commande fournisseur → réception et stock → facture fournisseur → contrôle et comptabilisation.
- **Production** · L’ERP planifie et émet l’**OF** (ordre de fabrication). Le **MES** (*Manufacturing Execution System*) suit l’exécution en atelier et renvoie les états, quantités, temps, incidents ou résultats qualité. Exemple de tracé · Émettre l’OF → préparer matière et ressources → fabriquer → contrôler → déclarer la production ou corriger l’écart.
- **Maintenance** · Machine en panne → alerte enregistrée dans le MES → affecter un technicien → intervenir et déclarer le résultat → clôturer et reprendre la production. Le suivi alimente la traçabilité, la planification et les indicateurs.

**Cartographier une digitalisation** · Pour chaque opération, noter **donnée collectée → moyen d’acquisition → stockage actuel → proposition → impact attendu**. Exemples · Devis dans le CRM/ERP → moins d’erreurs et de délai. Stock vérifié à la main → intégration WMS/MES/ERP pour une disponibilité à jour. Température relevée à la main → capteur relié au MES pour une surveillance continue. Lecteurs code-barres/RFID, automates, capteurs et terminaux alimentent la base qui collecte, structure, stocke et restitue les données.

## 3. Odoo — Architecture, Studio et CRM

### Architecture et choix de personnalisation

**Navigateur (client OWL, JavaScript) → serveur Odoo (Python, HTTP/JSON-RPC, logique, sécurité) → ORM → PostgreSQL.** L’ORM fait correspondre objets et tables, contrôle les accès et traduit les opérations en SQL. PostgreSQL conserve les données métier et techniques (vues, menus, droits). Exemple · « Enregistrer » → appel RPC → contrôles et traitement ORM → résultat renvoyé au client → vue rafraîchie.

| Choix                             | À retenir                                                                                                                                                                                                                                                                                                                                                   |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Community / Enterprise**        | Community = édition libre LGPLv3 avec le socle. Enterprise = modules et services complémentaires sous licence commerciale, dont **Studio**.                                                                                                                                                                                                                 |
| **Online / Odoo.sh / on-premise** | **Online** = SaaS géré, Studio disponible selon l’édition, modules Python personnalisés indisponibles. **Odoo.sh** = plateforme gérée avec le code Git et des bases de développement/recette/production. **On-premise** = hébergement et exploitation sous la responsabilité de l’organisation. Odoo.sh et on-premise permettent les modules personnalisés. |
| **Studio**                        | Éditeur visuel **Enterprise**. Adaptation rapide de formulaires, vues, champs, rapports, approbations et automatisations. Personnalisations en base, modèles `x_…`, champs `x_studio_…`, vues héritées. Export/import ZIP `studio_customization`.                                                                                                           |
| **Module Python**                 | Modèles et logique dans les fichiers Python, vues et données en XML/CSV. Dépendances déclarées, suivi Git, revue, tests et réutilisation. Adapté aux règles métier complexes, API et interfaces sur mesure.                                                                                                                                                 |
| **Approche hybride**              | Code pour le cœur métier, Studio pour les ajustements de présentation. Inventorier les personnalisations, préserver les points d’héritage des vues, migrer les données lors d’un passage de Studio au code et tester sur une copie.                                                                                                                         |

### Studio et CRM — Refaire les TP

- **Préparer la base du TP** · Odoo Education → compte institutionnel et base Online → activer les applications demandées (CRM, Ventes, Facturation, Comptabilité, Inventaire, Achats, Fabrication et Studio) → valider le compte → activer le mode développeur dans Paramètres ou avec `?debug=1`. Charger les données de démonstration sur une base d’exercice.
- **Contacts et CRM** · Contact de type personne ou société, avec adresses de livraison et de facturation. Un **filtre** sélectionne des enregistrements, un **regroupement** les classe (pays, société, secteur, commercial). Le **pipeline** visualise les opportunités par étape. Exemple du TP · Créer une opportunité de 10 000, lui affecter un commercial puis planifier le rendez-vous. Dans Ventes, suivre le passage devis → commande confirmée → livraison → facture → paiement et contrôler les états.
- **Monter une application Studio** · Nouvelle application → premier modèle et menu → ajouter les champs, relations et vues → définir le cycle de vie → automatiser → ajouter un rapport et la sécurité → tester avec deux profils puis exporter le ZIP. Le mode développeur donne accès à **Paramètres → Technique** pour lire les noms et enregistrements techniques.
- **Adapter l’affichage** · Formulaire pour saisir une fiche, liste pour comparer les lignes ou les éditer directement, kanban pour suivre les étapes, recherche pour filtrer/regrouper, calendrier et Gantt pour les dates, pivot et graphique pour agréger, carte pour la localisation. Un **widget** modifie le rendu (badge, étiquettes, étoiles, image). `required`, `readonly` et `invisible` peuvent dépendre de l’état. Le **chatter** conserve messages, activités et historique. L’archivage rend l’enregistrement inactif.
- **Automatiser** · **Modèle → déclencheur → condition (domaine) → action(s)**. Une création, une modification, un changement d’étape, une date, une saisie dans l’interface ou un webhook entrant peuvent déclencher une règle. Actions possibles · Créer ou mettre à jour un enregistrement, planifier une activité, envoyer un e-mail, appeler un webhook ou exécuter du Python restreint. Une action contextuelle s’applique à la sélection de la liste. Une approbation conditionne un bouton à une ou plusieurs validations, tracées dans le chatter.
- **Rapport** · Rapport PDF Studio = template **QWeb** + action de rapport. Exemple · Bon de prêt avec emprunteur, dates, tableau du matériel, caution et signature, accessible via **Imprimer**. Tester les droits et le PDF avant d’exporter ou de déployer.

**Cas Prêts Matériel**

| Élément                | Exemple du TP                                                                                                                                                                                                                                                                                                                                                             |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Données**            | Équipement → Catégorie (`Many2one`) et référents techniques (`Many2many` vers utilisateurs). Prêt → Emprunteur (Contact), Responsable (Utilisateur). Chaque Ligne de prêt pointe vers un prêt et un équipement (`Many2one`). Les listes de lignes et l’historique sur l’équipement sont les `One2many` inverses. Numéro de série sur la ligne = champ lié à l’équipement. |
| **États et interface** | Brouillon → Validé → En cours → Retourné, avec issue Annulé. Date de retour effective visible et requise si Retourné. Motif requis si Annulé. Caution modifiable en Brouillon.                                                                                                                                                                                            |
| **Automatismes**       | Validé → activité « Préparer le matériel » à J+1. En cours → e-mail + matériel indisponible. Retourné → rendre disponible le matériel conforme et signaler le matériel perdu/endommagé. Retour prévu + 1 jour et prêt toujours en cours → relance. À la création, générer la référence `INV-` + identifiant sur cinq chiffres.                                            |
| **Accès**              | L’emprunteur peut lire Équipement/Catégorie et lire, créer ou modifier Prêt/Ligne, avec une règle sur **Prêt** `Responsable = utilisateur connecté`. Le gestionnaire dispose de tous les droits CRUD. Si son groupe hérite du premier, ajouter une règle de groupe autorisant tous les prêts s’il doit tous les gérer. Tester avec les deux comptes.                      |

## 4. Module Odoo — Modèles, logique et sécurité

### Relier les concepts et les fichiers

| Élément                 | Rôle                                                                                                                                                                                                                                                                                                        |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Module (addon)**      | Unité installable. `__manifest__.py` décrit notamment `name`, `version`, `depends`, `data`, `demo`, `assets`, `application` et `license`. Les `__init__.py` importent les dossiers ou fichiers Python. Charger les dépendances puis les fichiers de `data` dans l’ordre des références.                     |
| **Modèle et champ**     | Un `models.Model` persistant représente un objet métier. `_name` identifie le modèle (`stage.offre` → table `stage_offre` par convention). `_description` = libellé, `_order` = tri par défaut, `_rec_name` = champ d’affichage. Un champ est une donnée typée.                                             |
| **Vue → action → menu** | La **vue** (`ir.ui.view`) décrit l’affichage XML. Une **action de fenêtre** (`ir.actions.act_window`) définit le modèle à ouvrir, les modes de vue, le domaine et le contexte éventuels. Le **menu** (`ir.ui.menu`) déclenche l’action. La déclarer avant le menu qui la référence.                         |
| **Identifiant externe** | `module.identifiant` (XML ID) désigne un record de façon stable entre bases, indépendamment de son numéro SQL. Ex. `base.view_partner_form`. `env.ref(...)` le résout.                                                                                                                                      |
| **Domaine et contexte** | Un **domaine** sélectionne des enregistrements selon des conditions. Il sert aux recherches, aux choix relationnels et aux règles. Le **contexte** véhicule des options (langue, fuseau, valeurs et filtres par défaut). Ex. `search_default_publiees` active un filtre, `group_by` regroupe les résultats. |

**Types usuels** · `Char` (court), `Text/Html` (long), `Integer/Float`, `Monetary` (avec devise), `Boolean`, `Date/Datetime`, `Selection` (clé stockée et libellé affiché), `Binary/Image`. Paramètres fréquents · `string`, `help`, `default`, `required`, `readonly`, `index`, `tracking`. Choisir le type selon la donnée et la relation selon la cardinalité.

| Relation               | Où se trouve la donnée ?                                                                                                                                                                        | Exemple                                                                         |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| **Many2one** (`_id`)   | Clé étrangère sur le modèle qui porte le champ. Quand on supprime la **cible**, `set null` vide la référence si permis, `restrict` bloque et `cascade` supprime les enregistrements dépendants. | Candidature → Offre. Une candidature porte une seule offre.                     |
| **One2many** (`_ids`)  | Vue inverse du `Many2one`. Déclarer d’abord le champ inverse sur le modèle cible. Aucune colonne supplémentaire côté `One2many`.                                                                | Offre → toutes ses candidatures via `offre_id`.                                 |
| **Many2many** (`_ids`) | Table de liaison avec deux clés. Plusieurs objets possibles de chaque côté.                                                                                                                     | Une offre exige plusieurs compétences. Une compétence sert à plusieurs offres.  |
| **Related**            | Valeur lue en suivant une relation. Peut être stockée si nécessaire.                                                                                                                            | `offre_id.entreprise_id` affiche sur une candidature l’entreprise de son offre. |

**ORM et CRUD** · Un **recordset** est un ensemble ordonné de 0, 1 ou plusieurs enregistrements d’un même modèle. `self` est le recordset courant. `self.env` donne accès aux modèles, à l’utilisateur, à la société et au contexte. `create` crée, `search` recherche, `browse` référence par ID, `search_count` compte, `write` modifie et `unlink` supprime. `write` et `unlink` s’appliquent au recordset entier. `mapped` extrait les valeurs ou relations, `filtered` filtre en mémoire et `ensure_one` exige un seul record.

### Choisir le bon mécanisme métier

| Besoin                              | Mécanisme                                                                 | Exemple ou piège                                                                                                                                                                                                                       |
| ----------------------------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Recalculer une valeur dérivée       | `compute` + `@api.depends`                                                | Déclarer les dépendances et affecter chaque record. `store=True` rend un champ calculé ordinaire filtrable, triable et groupable. Une méthode `search` spécifique permet de filtrer un calcul non stocké.                              |
| Proposer une valeur à l’écran       | `@api.onchange`                                                           | Quand l’entreprise change, proposer sa ville si le lieu est vide. Se déclenche pendant la saisie dans le formulaire. Un import ou un `write` direct ne déclenche pas cet onchange.                                                     |
| Garantir la validité métier         | `@api.constrains` → `ValidationError`                                     | À la création/modification ORM quand les champs surveillés sont touchés, y compris par import ou console. Ex. durée de 1 à 6 mois et gratification ≥ 0.                                                                                |
| Garantir une unicité en concurrence | Contrainte SQL                                                            | Ex. unicité de la paire (offre, étudiant). PostgreSQL applique la règle même si deux requêtes arrivent ensemble.                                                                                                                       |
| Contrôler une transition            | Bouton `type="object"` → méthode → vérifications → nouvel état            | Vérifier côté serveur l’état de départ et les prérequis, lever `UserError` si l’action est impossible. La barre d’état et la visibilité des boutons guident l’utilisateur.                                                             |
| Étendre le standard                 | `_inherit` et `super()` pour le modèle, `inherit_id` et XPath pour la vue | `_inherit` seul étend le modèle existant. Avec un nouveau `_name`, il crée un autre modèle. `_inherits` délègue l’accès aux champs via une relation. En XML, XPath cible un élément pour insérer, remplacer ou modifier ses attributs. |

### Sécurité — Qui peut faire quoi, sur quelles lignes ?

1. **Groupe** (`res.groups`) = rôle. Ex. `base.group_user` (interne), `base.group_portal` (portail), groupe métier Responsable des stages. `implied_ids` permet d’hériter de groupes.
2. **ACL** (`ir.model.access.csv)) = droits sur **tout le modèle** par opération. Ordre du CSV · lecture, écriture, création, suppression. `1` accorde le droit, `0` ne l’accorde pas. Les autorisations des groupes se cumulent. Charger le groupe XML avant l’ACL qui le référence.
3. **Règle d’enregistrement** (`ir.rule`) = domaine d’accès aux **lignes** pour une opération déjà accordée par ACL. Exemple · Un emprunteur peut lire les prêts dont il est responsable. Les règles globales se cumulent par intersection, les règles de groupe applicables par union, dans les limites des règles globales.
4. **Interface et données** · Un menu masqué, un bouton invisible ou un domaine sur un choix relationnel agit sur l’interface. Protéger les enregistrements par ACL/règles et restreindre les champs sensibles via `groups` sur le champ du modèle. Tester avec chacun des profils réels.

**Cas Gestion des stages**

- **Modèles** · `stage.offre`, `stage.domaine`, `stage.competence`, `stage.candidature`. Réutiliser `res.partner` pour entreprises et étudiants, `res.users` pour le responsable pédagogique. Un domaine utilisé est protégé par `restrict`. Les candidatures dépendent de l’offre avec `cascade`.
- **Cycle** · Offre **Brouillon → Publiée** si entreprise et date sont renseignées. **Brouillon/Publiée → Annulée → Brouillon**. Candidature **En attente → Acceptée ou Refusée**. Dans le scénario à une place, accepter exige une offre publiée, la passe à **Pourvue** et refuse les autres candidatures en attente. Le bonus à plusieurs places attend que le quota soit atteint.
- **Données dérivées** · Date de fin = date de début + durée en mois calendaires. Compter les candidatures via la relation inverse et stocker le compteur si le regroupement est demandé. Sur la candidature, afficher l’entreprise par champ lié. Un filtre « Publiées » peut être activé par défaut dans le contexte de l’action. Bonus du TP · La date limite précède le début du stage et bloque les candidatures tardives. Le filtre « Encore ouvertes » conserve les offres publiées avant expiration du délai.
- **Droits** · Les internes lisent les offres, domaines et compétences. Ils lisent, créent et modifient les candidatures. Les responsables ont tous les droits sur ces modèles. Un interne peut voir le bouton « Accepter » selon l’état. Lors de l’action, l’ACL interdit la mise à jour de l’offre. Restreindre le menu Configuration améliore la navigation.

### Fonctions avancées de C03

**Cas Bibliothèque** · Un prêt référence un livre et un membre (`res.partner`). Exemples du cours · Compter les prêts, vérifier que la date de retour suit le début, imposer l’unicité de l’ISBN, réserver les prêts aux membres concernés et planifier la relance des retards.

| Besoin                             | Outil ou bonne pratique                                                                                                                                                                                                                                                                                 |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Saisie guidée / impression         | Assistant `TransientModel` pour les données temporaires et rapport `ir.actions.report` avec template QWeb pour l’impression.                                                                                                                                                                            |
| Automatisation / collaboration     | `ir.cron` exécute périodiquement une méthode. `mail.thread` fournit le chatter, `mail.activity.mixin` les activités et `mail.template` les modèles d’e-mail.                                                                                                                                            |
| Extension web                      | Contrôleur HTTP pour une route ou intégration, composant OWL pour une interface client personnalisée.                                                                                                                                                                                                   |
| Données / références / traductions | `data` à l’installation et à la mise à niveau, `demo` si les données de démo sont activées. `noupdate="1"` préserve les réglages existants lors des mises à niveau. `ir.sequence` produit des références. `_()` et `i18n/*.po` servent aux traductions.                                                 |
| Qualité / performance              | Étendre le standard, conserver `super()` et les droits de l’utilisateur. Tests Odoo et CI pour les règles métier. Travailler en lot, éviter une requête par enregistrement, agréger côté base et mesurer avant d’optimiser.                                                                             |
| Migration / exploitation           | Tester les migrations du schéma, du code et des données sur une copie. Scripts `pre` avant mise à niveau, `post` après. En production, versions épinglées, secrets hors Git, HTTPS, base sur réseau privé, sauvegardes **base + filestore**, restauration testée et surveillance des tâches planifiées. |

## 5. Commandes, formules et repères

### Docker et maintenance du module

**Image** = logiciel et dépendances prêts à exécuter. **Conteneur** = instance isolée de l’image. **Volume nommé** = données persistantes. **Montage de dossier** = code local disponible dans le conteneur. Dans le TP Stages, `compose.yaml` associe `web` (Odoo 19, port 8069), `db` (PostgreSQL 16), `./addons:/mnt/extra-addons`, `db-data` (base) et `odoo-data` (filestore, sessions). Dans C03, le service Odoo s’appelle `odoo`.

| Besoin                               | Commande ou opération                                                                                                                                                                                                                                                                              |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Démarrer, suivre les journaux        | `docker compose up -d` puis `docker compose logs -f web`. Ouvrir `http://localhost:8069` et créer la base `ecole` au premier lancement.                                                                                                                                                            |
| Arrêter et comprendre la persistance | `docker compose down` conserve les volumes nommés. Avec `-v`, Compose les supprime également.                                                                                                                                                                                                      |
| Créer le squelette                   | `docker compose exec web odoo scaffold gestion_stages /mnt/extra-addons`. Pour détecter un nouvel addon, redémarrer puis actualiser la liste des applications en mode développeur.                                                                                                                 |
| Installer / mettre à niveau          | Dans **Applications**, Activer / Mettre à niveau. Exemple CLI · `docker compose run --rm web odoo -d ecole -u gestion_stages --stop-after-init`. `-d` sélectionne la base, `-u` met à niveau, `-i` installe et `--stop-after-init` quitte après le chargement.                                     |
| Après une modification               | Corps d’une méthode Python → `docker compose restart web`. Nouveau champ/modèle → redémarrer et mettre à niveau. XML, CSV, droits ou manifeste → mettre à niveau. Un rechargement de développement ne remplace pas la mise à niveau du schéma ou des droits.                                       |
| Tester l’ORM                         | `docker compose run --rm web odoo shell -d ecole`. La variable `env` est fournie. Les écritures de cette console sont annulées à la sortie sans `env.cr.commit()`. Odoo gère lui-même les transactions du code métier.                                                                             |
| Reconnaître un domaine               | Triplet `(champ, opérateur, valeur)`. Exemple · `[('duree', '>=', 4), ('name', 'ilike', 'web')]` signifie durée ≥ 4 **ET** intitulé contenant « web » sans distinction de casse. `['\|', A, B]` = OU, `['&', A, B]` = ET, `['!', A]` = NON. `[]` sélectionne tous les enregistrements accessibles. |

**Repères de version** · C03 s’appuie sur Odoo 18, C04 et le TP Stages sur Odoo 19. Dès 17, les expressions directes `invisible`, `readonly`, `required` remplacent `attrs/states` dans les vues. En 18+, la vue liste utilise `<list>`. Le cours présente `_sql_constraints` jusqu’à 18 et `models.Constraint` en 19.

### Formules à reconnaître

| Calcul                             | Relation                                                                                                              |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| ROI simple                         | `(gains − coûts) / coûts × 100 %`, sur la même période et pour les mêmes postes.                                      |
| Durée prévue du prêt               | `date de retour prévue − date de début`, en jours. Nombre d’équipements du prêt = nombre de lignes.                   |
| Fin de garantie ou de stage        | `date d’achat + garantie en mois` ou `date de début + durée en mois`. Ajouter des mois calendaires (`relativedelta`). |
| Places restantes (bonus Stages)    | `nombre de places − nombre de candidatures acceptées`.                                                                |
| Workers en production (repère C03) | `≈ 2 × nombre de CPU + 1`, estimation de départ à adapter à la charge et à la mémoire.                                |

### Dernier contrôle avant l’examen

- [ ] Je peux dessiner de mémoire les symboles BPMN, les deux types de flux et un couple **AND / AND**.
- [ ] Je peux expliquer pourquoi le prestataire de paiement est un pool et placer correctement le timer transporteur de 48 h.
- [ ] Je peux relier un devis, une commande, une livraison, une facture et un paiement, et expliquer les rôles respectifs de MRP, MES et ERP.
- [ ] Je peux justifier Studio ou module Python, identifier quelle relation crée une colonne et expliquer la différence entre `onchange`, contrainte, ACL et règle d’enregistrement.

### Supports du cours

[C01 — Introduction aux ERP](Docs/C01%20-%20Introduction%20aux%20ERP%20-%20EnsamienHub.pdf) · [C02 — Les processus métiers BPMN](Docs/C02%20-%20Les%20processus%20m%C3%A9tiers%20BPMN%20-%20EnsamienHub.pdf) · [TD 01 — Analyse des processus avec BPMN](Docs/TD%2001%20-%20Analyse%20des%20processus%20avec%20BPMN%20-%20EnsamienHub.pdf)

[C03 — Développement avec Odoo](Docs/C03%20-%20D%C3%A9veloppement%20avec%20Odoo%20-%20EnsamienHub.pdf) · [C04 — Développement Odoo avec Python](Docs/C04%20-%20D%C3%A9veloppement%20Odoo%20avec%20Python%20-%20EnsamienHub.pdf)

[Installation de Studio](Docs/Activit%C3%A9%2001%20-%20Odoo%20Studio%20installation%20-%20EnsamienHub.pdf) · [CRM](Docs/Activit%C3%A9%2002%20-%20CRM%20-%20EnsamienHub.pdf) · [Prêts Matériel dans Studio](Docs/Activit%C3%A9%2002%20-%20Odoo%20Studio%20-%20EnsamienHub.pdf) · [Gestion des stages avec Python](Docs/Activit%C3%A9%2003%20-%20Odoo%20avec%20Python%20%28Gestion%20des%20stages%29%20-%20EnsamienHub.pdf)
