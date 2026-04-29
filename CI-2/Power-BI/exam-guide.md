## 📌 MÉTHODE DE RÉVISION RECOMMANDÉE

1. Mémorise les **définitions clés** (Partie 1)

2. Maîtrise les **schémas DW** - tu seras forcément interrogé dessus

3. Entraîne-toi à **construire un schéma en étoile** depuis un énoncé

4. Apprends les **formules DAX** par catégorie (time intelligence surtout)

5. Utilise le QCM pour tester tes connaissances

---

## PARTIE 1 - DÉFINITIONS À MÉMORISER ABSOLUMENT

Ces définitions reviennent dans **tous les examens**. Apprends-les mot pour mot.

### BI (Business Intelligence)

Ensemble de moyens, outils et méthodes qui interviennent dans les processus de **prise de décision**, visant à extraire de la valeur à partir de l'analyse des données d'une entreprise.

### Data Warehouse (DW)

Entrepôt de données décisionnel qui **regroupe et historise** les données issues des systèmes sources (OLTP) afin d'en faciliter l'analyse stratégique. Ses 4 caractéristiques (Inmon) : **orienté sujet, intégré, non volatile, historisé**.

### ETL (Extract, Transform, Load)

Processus qui alimente le DW en **extrayant** les données des sources, les **transformant** (nettoyage, harmonisation) et les **chargeant** dans l'entrepôt. Dans Power BI → **Power Query**.

### Table de Fait

Table centrale du modèle dimensionnel, stockant les **mesures quantitatives** (KPIs) issues d'un processus métier. Ex : montant des ventes, durée de location, km parcourus.

### Table de Dimension

Table contenant les **données descriptives** (qualitatives) servant à filtrer et contextualiser les mesures. Ex : Client, Produit, Date, Géographie.

### Fait Non Additif

Mesure numérique qui **ne peut pas être additionnée** de manière cohérente sur toutes les dimensions. Ex : taux, ratio, prix unitaire.

### OLTP (Online Transactional Processing)

Système informatique gérant les **transactions quotidiennes** d'une entreprise. Données courantes, mises à jour fréquentes, nombreux utilisateurs opérationnels.

### OLAP (Online Analytical Processing)

Système optimisé pour l'**analyse multidimensionnelle** et l'aide à la décision. Permet le drill-down, roll-up, slice & dice sur les données.

### ODS (Operational Data Store)

Zone de stockage **intermédiaire** entre les sources OLTP et le Data Warehouse. Permet une consolidation quasi temps-réel avant chargement dans le DW.

### Power BI

Outil de **Business Intelligence** de Microsoft permettant de connecter, transformer, modéliser et visualiser les données pour créer des rapports et tableaux de bord interactifs.

### Power Query

Composant ETL de Power BI (et Excel) permettant de **préparer et transformer** les données avant leur utilisation dans les rapports.

### DAX (Data Analysis Expressions)

Langage de formules de Microsoft utilisé dans Power BI pour créer des **calculs personnalisés** (mesures, colonnes calculées). Travaille sur des colonnes entières et gère les contextes de filtres.

### RLS (Row-Level Security)

Mécanisme de **sécurité au niveau des lignes** dans Power BI permettant de restreindre l'accès aux données selon le profil de l'utilisateur, sans créer plusieurs rapports distincts.

### Cube OLAP

Représentation multidimensionnelle des données permettant l'analyse selon plusieurs axes (dimensions) et niveaux de granularité simultanément.

---

## PARTIE 2 - SCHÉMAS DE DATA WAREHOUSE (QUESTIONS FRÉQUENTES)

### Schéma en Étoile - à maîtriser parfaitement

```

           [Dim_Date]

               |

[Dim_Client]-[TABLE_FAIT]-[Dim_Produit]

               |

          [Dim_Geo]

```

**Règle :** La table de fait est au centre, entourée directement des dimensions.

### Comment construire un schéma depuis un énoncé ?

**Étape 1 :** Identifier les **mesures** (ce qu'on veut analyser) → Table de Fait **Étape 2 :** Identifier les **axes d'analyse** (comment on veut analyser) → Tables de Dimension **Étape 3 :** Relier chaque dimension à la table de fait avec une clé étrangère

**Exemple typique - Société "Avis" (location de voitures) :**

- **Table de Fait (Location) :** montant relatif, durée de location, km parcourus

- **Dimensions :** Agence, Véhicule, Client, Commercial, Date

### Schéma en Flocon - quand l'utiliser ?

Quand une dimension contient **beaucoup d'enregistrements** et des attributs redondants. → **Solution :** Normaliser la dimension en la décomposant en sous-tables.

**Exemple :** La table Commercial a trop d'enregistrements

```

[Commercial_Base] (code, nom, prénom, service)

      ↓

[Démographie] (code_dem, Age, Sexe, Revenu, NbEnfant, Niveau_étude)

```

### Question pièges sur l'évolution rapide des dimensions

**Question :** "La solution (flocon) peut ne pas apporter de grande amélioration si une petite différence dans les attributs démographiques entraîne l'ajout d'un nouvel enregistrement. Que faire ?"

**Réponse :** Utiliser une **table de correspondance avec horodatage** (SCD Type 2) : chaque changement crée un nouvel enregistrement avec `date_début`, `date_fin` et un indicateur `is_current`. Ainsi, on regroupe des plages de valeurs plutôt que des valeurs exactes.

**Alternative :** Regrouper les valeurs en **tranches** (ex : âge → tranche d'âge : 20-30, 30-40…)

### Question : Si l'outil n'autorise pas le schéma flocon ?

**Réponse :** Dénormaliser - ramener tous les attributs de la sous-dimension dans la dimension principale (revenir à un schéma en étoile).

---

## PARTIE 3 - COMPARAISON OLTP vs DATA WAREHOUSE

|**Caractéristique**|**OLTP**|**Data Warehouse**|

|---|---|---|

|Mise à jour|Interactive (utilisateurs)|Lecture seule (ETL par lots)|

|Orientation|Application|Sujet (Ventes, Clients…)|

|Actualité|Données courantes|Données historisées|

|Granularité|Données détaillées|Données résumées / agrégées|

|Utilisateurs|Nombreux, opérationnels|Décideurs, analystes|

|Temps d'exécution|Court|Long (requêtes complexes)|

|Structure|Statique, contenu variable|Contenu stable, orientée analyse|

---

## PARTIE 4 - POWER BI : PHASES ET CONCEPTS

### Les 5 phases du tableau de bord Power BI

|Phase|Outil|Action|

|---|---|---|

|1. Connexion|Get Data|Importer depuis Excel, SQL, Web…|

|2. Transformation|Power Query (ETL)|Nettoyer, filtrer, restructurer|

|3. Modélisation|Power BI Desktop|Relations entre tables, mesures DAX|

|4. Visualisation|Power BI Desktop|Graphiques, rapports interactifs|

|5. Publication|Service Power BI|Partage, tableau de bord, RLS|

### Rapport vs Tableau de Bord - différences clés

|Rapport|Tableau de Bord|

|---|---|

|Multi-pages|1 seule page|

|1 seul dataset|Plusieurs datasets/rapports|

|Filtrage poussé|Filtrage limité|

|Desktop ou Service|Service uniquement|

### Fusionner 2 feuilles Excel (étapes)

1. `Obtenir les données` → `Excel` → sélectionner les 2 feuilles → `Transformer`

2. Sélectionner table principale → `Accueil` → `Ajouter des requêtes`

3. Choisir la 2ème table → `OK`

4. Vérifier que les **noms de colonnes sont identiques** dans les 2 feuilles

5. `Fermer et appliquer`

---

## PARTIE 5 - DAX : FORMULES À MÉMORISER

### Structure de base

```dax

NomMesure = CALCULATE(Expression, Filtre1, Filtre2, ...)

```

### Catégorie 1 : Mesures simples

```dax

Total = SUM('Table'[Colonne])

Moyenne = AVERAGE('Table'[Colonne])

NbLignes = COUNTROWS('Table')

```

### Catégorie 2 : Time Intelligence (★ LES PLUS DEMANDÉES)

| Besoin                       | Formule DAX                                                                          |

| ---------------------------- | ------------------------------------------------------------------------------------ |

| Même période, année dernière | `CALCULATE([M], SAMEPERIODLASTYEAR('date'[Date]))`                                   |

| Cumul du mois (MTD)          | `CALCULATE([M], DATESMTD('date'[Date]))`                                             |

| Cumul de l'année (YTD)       | `CALCULATE([M], DATESYTD('date'[Date]))`                                             |

| Cumul du trimestre (QTD)     | `CALCULATE([M], DATESQTD('date'[Date]))`                                             |

| Trimestre précédent          | `CALCULATE([M], PREVIOUSQUARTER('date'[Date]))`                                      |

| Année précédente             | `CALCULATE([M], PREVIOUSYEAR('date'[Date]))`                                         |

| N derniers jours             | `CALCULATE([M], DATESBETWEEN('date'[Date], MAX('date'[Date])-N, MAX('date'[Date])))` |

| N derniers jours vs N-1      | `CALCULATE([Mesure_N_jours], SAMEPERIODLASTYEAR('date'[Date]))`                      |

| Filtre sur une année         | `CALCULATE([M], 'date'[Année] = 2021)`                                               |

| Filtre sur un trimestre      | `CALCULATE([M], 'date'[Trimestre] = 1, 'date'[Année] = 2022)`                        |

### Catégorie 3 : Pattern pour les questions d'examen

**Q : Écrire une mesure pour les 90 derniers jours (MTL_90J)**

```dax

MTL_90J = CALCULATE([MTL], DATESBETWEEN('date'[Date], MAX('date'[Date])-90, MAX('date'[Date])))

```

**Q : Écrire une mesure pour les 90 derniers jours de la même période l'année dernière**

```dax

MTL_90J_N1 = CALCULATE([MTL_90J], SAMEPERIODLASTYEAR('date'[Date]))

```

**Q : Écrire une mesure pour le NHT de l'année 2021**

```dax

NHT_2021 = CALCULATE([NHT], 'date'[Année] = 2021)

```

**Q : Écrire une mesure pour le NHT du trimestre 1 de 2022**

```dax

NHT_T1_2022 = CALCULATE([NHT], 'date'[Trimestre] = 1, 'date'[Année] = 2022)

```

**Q : Écrire une mesure pour le cumul au cours du mois**

```dax

NHT_MTD = CALCULATE([NHT], DATESMTD('date'[Date]))

```

### Comprendre SAMEPERIODLASTYEAR vs PREVIOUSYEAR

- `SAMEPERIODLASTYEAR` : même période (même plage de dates) mais l'année d'avant

- `PREVIOUSYEAR` : toute l'année précédente complète

---

## PARTIE 6 - QUESTIONS FRÉQUENTES & RÉPONSES TYPES

### Q1 : Donner les définitions de BI, DW, ETL, fait, table de dimension, fait non additif

→ Voir Partie 1 de ce guide

### Q2 : Tracer le schéma en étoile

→ Identifier les mesures = table de fait centrale. Identifier les axes = dimensions autour.

### Q3 : Si une table de dimension est très grande, quelle solution ?

→ **Normalisation** : extraire les attributs redondants dans une sous-table (→ schéma flocon)

### Q4 : Quel est le nom du schéma obtenu après normalisation d'une dimension ?

→ **Schéma en flocon (Snowflake Schema)**

### Q5 : Qu'est-ce que la gestion des rôles sous Power BI ?

→ **RLS (Row-Level Security)** : restreindre l'accès aux données par utilisateur sans créer plusieurs rapports. Exemple : chaque commercial ne voit que les données de sa région.

### Q6 : Différence entre rapport et tableau de bord ?

→ Voir tableau Partie 4

### Q7 : À quoi sert Power Query ?

→ C'est l'**outil ETL** de Power BI : il permet d'extraire, nettoyer, transformer et charger les données avant modélisation.

### Q8 : Qu'est-ce que DAX ?

→ **Data Analysis Expressions** : langage de formules de Power BI pour créer des mesures et colonnes calculées. Travaille sur des colonnes entières et gère les contextes de filtres.

### Q9 : Caractéristiques du DW selon Inmon ?

→ Orienté sujet, Intégré, Non volatile, Historisé

### Q10 : Qu'est-ce qu'un fait non additif ? Donner un exemple.

→ Mesure numérique qui ne peut être additionnée sur aucune dimension de façon cohérente. Ex : taux de satisfaction, prix unitaire, ratio stock/commande.

### Q11 : Hiérarchie de granularité - exemples

- Temps : Année ← Semestre ← Trimestre ← Mois ← Semaine ← Jour

- Géographie : Pays ← Région ← Province/Département ← Ville ← Quartier

- Produit : Gamme ← Famille ← Sous-famille ← Produit

### Q12 : Décrire les formules DAX suivantes

```

CA1 = CALCULATE([CA]; SAMEPERIODLASTYEAR('date'[Date]))

→ CA de la même période l'année dernière



CA2 = CALCULATE([CA]; DATESMTD('date'[Date]))

→ CA cumulé depuis le début du mois en cours



CA3 = CALCULATE([CA]; DATESBETWEEN('date'[Date]; MAX('date'[Date])-30; MAX('date'[Date])))

→ CA des 30 derniers jours



CA4 = CALCULATE(CA3; SAMEPERIODLASTYEAR('date'[Date]))

→ CA des 30 derniers jours de la même période l'année dernière

```

---

## PARTIE 7 - CONSEILS POUR L'EXAMEN

### Ce qui revient dans CHAQUE examen ENSAM :

1. ✅ Définitions : BI, DW, ETL, table de fait, table de dimension, fait non additif

2. ✅ Schéma en étoile à tracer depuis un énoncé

3. ✅ Question sur la normalisation d'une dimension volumineuse (flocon)

4. ✅ Question sur l'évolution rapide d'une dimension (SCD)

5. ✅ Différence Rapport vs Tableau de bord

6. ✅ Phases du tableau de bord Power BI

7. ✅ Formules DAX (time intelligence : SAMEPERIODLASTYEAR, MTD, YTD, DATESBETWEEN)

8. ✅ Comparaison OLTP vs DW (compléter le tableau)

### Pièges classiques à éviter :

- ⚠️ Le tableau de bord est **limité à une seule page** (contrairement au rapport)

- ⚠️ Le tableau de bord n'est accessible que sur le **Service Power BI** (pas sur Desktop)

- ⚠️ `SAMEPERIODLASTYEAR` ≠ `PREVIOUSYEAR` (même période vs année entière)

- ⚠️ Un fait non additif ne peut être additionné sur **aucune** dimension

- ⚠️ Dans un schéma flocon, les dimensions sont **normalisées**, pas la table de fait

- ⚠️ ETL dans Power BI = **Power Query** (pas "Power Query Editor" seul)
