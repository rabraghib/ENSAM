Fiche de Synthèse : Business Intelligence (BI) & Power BI

Document de révision exhaustif basé sur les annales d'examens et les cours.

1. Définitions et Concepts Clés (Questions de cours)

Concepts Généraux de la BI

BI (Business Intelligence) / SI Décisionnel : Ensemble de technologies, processus et compétences permettant d'extraire de la valeur, de collecter, consolider, modéliser et restituer les données pour faciliter la prise de décision (pilotage).

Self-Service BI (Intelligence d'affaires en libre-service) : Approche permettant aux utilisateurs métiers d'accéder, de créer et d'analyser des rapports de manière autonome, sans dépendre de l'IT.

ETL (Extract, Transform, Load) : Processus qui importe et traite les données.

Extraction : Récupération multi-sources (ERP, CRM...).

Transformation : Filtrer, trier, homogénéiser et nettoyer.

Chargement : Intégration dans l'entrepôt de données.

Data Warehouse (Entrepôt de données) : Base de données centralisée pour l'analyse. Selon Bill Inmon, il possède 4 caractéristiques : Orienté sujet (thématique), Intégré (sources unifiées), Non volatil (pas de suppression/mise à jour), et Historisé (daté, variant dans le temps).

Data Mart (Magasin de données) : Sous-ensemble d'un Data Warehouse destiné aux besoins spécifiques d'un secteur ou service (ex: DM Marketing, DM RH). Avantages : Moins volumineux, plus facile à manipuler, améliore le temps de réponse.

ODS (Operational Data Store) : Base de données intermédiaire pour intégrer et nettoyer les données opérationnelles avant le DW.

Datamining : Exploration poussée des données pour trouver des corrélations entre les événements du passé et en déduire des modèles ou solutions prédictives.

Drill-down (Forage de données) : Fonctionnalité d'analyse permettant d'avancer de plus en plus en profondeur dans les niveaux de détail d'une hiérarchie (ex: passer de l'Année au Mois).

Écosystème Microsoft Power BI

Power BI Desktop : Outil de Visualisation permettant de créer des rapports interactifs.

Power Query : L'outil (ou composante) responsable du processus ETL. Il connecte, importe, nettoie et transforme les données.

Power Pivot : Le moteur de Modélisation. Permet de créer les relations, hiérarchies et calculs (DAX).

Power BI Gateway : Outil de connexion sécurisée faisant le pont entre les bases de données locales (on-premise) et le cloud Power BI.

DAX (Data Analysis Expressions) : Langage d'expression de formules utilisé dans Power BI, Power Pivot et Analysis Services pour créer des calculs et requêtes avancées (mesures et colonnes calculées).

1. Architecture, Conception & Modélisation

A. Composants de la Modélisation

Table de Faits : Contient les mesures quantitatives (la plus petite information à analyser) et les clés étrangères pointant vers les dimensions.

Table de Dimension : Contient les axes d'analyse (qui, quand, où, quoi) et les attributs descriptifs.

Types de Faits :

Additif : Peut être additionné selon toutes les dimensions (ex: Bénéfice, Quantité vendue).

Semi-additif : Peut être additionné selon certaines dimensions mais pas toutes (ex: Solde bancaire, qui ne s'additionne pas dans le temps).

Non additif : Ne peut être additionné de manière logique (ex: Prix unitaire, Température, Pourcentage).

Clés de modélisation :

Clé Naturelle (Business Key) : Clé d'origine provenant du système opérationnel (ex: Matricule employé).

Clé de Substitution (Surrogate Key) : Clé artificielle (non intelligente/significative) générée dans le Data Warehouse (ex: ID entier auto-incrémenté) pour remplacer la clé naturelle et gérer l'historisation.

B. OLTP vs OLAP (Transactionnel vs Décisionnel)

|

| Caractéristique | Système de Production (OLTP) | Système Décisionnel (OLAP/DW) |
| Objectif | Gestion du quotidien (Saisie, sécurité, intégrité). | Pilotage et prise de décision (Analyse). |
| Données | Courantes, détaillées, à jour. Pas d'archives. | Historisées, consolidées, agrégées. |
| Opérations | Ajout, effacement, mise à jour (Insert/Update). | Lecture massive (Select). |
| Structure | Fortement normalisée (évite la duplication). | Dénormalisée pour la performance de lecture. |

C. Les Schémas de Modélisation et Problèmes Classiques

Schéma en Étoile (Star Schema) : Une table de faits centrale reliée directement aux dimensions (qui ne sont pas liées entre elles).

Avantages : Navigation facile, nombre de jointures limité, très performant pour la lecture.

Inconvénients : Redondance des données dans les tables de dimensions, alimentation parfois complexe.

Schéma en Flocon (Snowflake Schema) : Schéma en étoile + normalisation des dimensions.

Cas d'usage : Utilisé lorsqu'une dimension contient trop d'enregistrements (ex: extraire les régions de la table Agence pour faire une sous-table).

Avantages : Économise l'espace de stockage.

Solution alternative si l'outil l'interdit : Dénormaliser (garder en étoile et accepter la redondance).

Schéma en Constellation (Mixte) : Fusion de plusieurs schémas en étoile partageant des dimensions communes (plusieurs tables de faits).

Problème : Dimensions à évolution rapide (attributs démographiques comme l'âge ou le revenu qui changent souvent).

Solution : La Catégorisation et la Mini-dimension (Outrigger). On remplace les valeurs exactes par des tranches (ex: "Tranche

$$18-25$$

") et on sépare ces attributs volatils dans un profil démographique distinct.

Gestion de l'évolution (SCD - Slowly Changing Dimensions) :

Type 1 : Écraser l'ancienne valeur (perte d'historique).

Type 2 : Créer une nouvelle ligne avec dates de validité (historique complet).

Type 3 : Ajouter une colonne "Ancienne valeur" (historique partiel).

3. Restitution et Power BI

A. Rapport vs Tableau de bord

Rapport : Fichier interactif contenant plusieurs pages de visuels, basé sur un seul jeu de données. Objectif : Suivre et évaluer la performance en profondeur.

Tableau de bord (Dashboard) : Résumé visuel d'une seule page regroupant des visuels clés issus de plusieurs rapports. Objectif : Pilotage global et prise de décision rapide. (C'est souvent le client métier qui impose les indicateurs à y faire figurer).

B. Création d'un Tableau de Bord MS Power BI (Phases de montage)

Connexion / Extraction : Obtenir les données depuis les sources.

Transformation : Nettoyer et mettre en forme via Power Query.

Modélisation : Créer relations et mesures DAX via Power Pivot.

Visualisation : Construire le rapport sur Power BI Desktop.

Publication : Publier sur le Service Power BI (Cloud) et épingler sur un Tableau de bord.

C. Fonctionnalités Spécifiques Power BI

Gestion des rôles (RLS - Row Level Security) : Restreindre l'accès aux données au niveau des lignes selon l'utilisateur (ex: un commercial ne voit que ses ventes).

Fusionner (Merge) : Jointure de colonnes entre deux tables basée sur une clé commune.

Concaténer (Append) : Empiler les lignes de fichiers ayant la même structure.

D. Indicateurs (KPI) et Visuels

| Domaine | Indicateurs de Pilotage (KPIs) | Exemple de Visuel & Interprétation |
| Maintenance | MTBF (Temps moyen entre pannes), MTTR, Coût, Disponibilité. | Courbe (MTBF dans le temps) : Pour voir si la fiabilité s'améliore. |
| Ressources Humaines | Taux de turnover, Absentéisme, Coût recrutement. | Anneau (Secteurs) : Montre la répartition de l'absentéisme par département. |
| Commercial/Vente | Chiffre d'Affaires, Marge Nette, Nombre de ventes. | Cascade (Waterfall) : Explique l'évolution du CA d'une année sur l'autre. |

4. Langage DAX & Intelligence Temporelle (Time Intelligence)

(Mesure de base pour les exemples : [CA] pour Chiffre d'Affaires, ou [NHT])

A. Savoir lire et expliquer une formule DAX :

CA1 = CALCULATE([CA]; SAMEPERIODLASTYEAR('date'[Date]))
Explication : Calcule le Chiffre d'Affaires pour la même période exacte de l'année précédente (N-1).

CA2 = CALCULATE([CA]; DATESMTD('date'[Date]))
Explication : Calcule le CA cumulé depuis le 1er jour du mois en cours jusqu'à la date actuelle (Month-To-Date).

CA3 = CALCULATE([CA]; DATESBETWEEN('date'[Date]; MAX('date'[Date]) - 30; MAX('date'[Date])))
Explication : Calcule le CA glissant sur les 30 derniers jours (entre la date la plus récente et cette même date moins 30 jours).

CA4 = CALCULATE([CA3]; SAMEPERIODLASTYEAR('date'[Date]))
Explication : Calcule la valeur des 30 derniers jours (mesure [CA3]), mais transposée à l'année précédente.

B. Savoir rédiger une mesure DAX spécifique :

Valeur pour une année spécifique (ex: 2021) :

Valeur_2021 = CALCULATE( [Mesure] ; 'Date'[Année] = 2021 )

Valeur pour le Trimestre 1 de l'année 2022 :

Valeur_T1_2022 = CALCULATE( [Mesure] ; 'Date'[Année] = 2022 ; 'Date'[Trimestre] = 1 )

Valeur des 90 derniers jours :

Valeur_90J = CALCULATE(
[Mesure] ;
DATESBETWEEN('Date'[Date] ; MAX('Date'[Date]) - 90 ; MAX('Date'[Date]))
)

Valeur des 90 derniers jours de la même période l'année dernière :

Valeur_90J_AnneePrec = CALCULATE( [Valeur_90J] ; SAMEPERIODLASTYEAR('Date'[Date]) )

Cumul au cours du mois (MTD) :

Valeur_Cumul_Mois = CALCULATE( [Mesure] ; DATESMTD('Date'[Date]) )
