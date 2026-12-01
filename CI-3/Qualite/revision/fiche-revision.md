# Qualité logicielle — Fiche de révision

[Fiche express](fiche-express.md)

| Pour réviser…                                | Aller à…                                                                                                                                        |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Définir la qualité                           | [Assurance qualité](#1-fondements-et-assurance-qualité) · [ISO/IEC 25010](#2-modèles-de-qualité-et-exigences-mesurables)                        |
| Examiner le code et concevoir les cas        | [Refactoring et métriques](#3-qualité-du-code-refactoring-et-métriques) · [Techniques de test](#4-fondamentaux-du-test-et-conception-de-cas)    |
| Écrire les tests et mesurer la couverture    | [JUnit 5 et JaCoCo](#5-junit-5-et-jacoco) · [Mockito et intégration](#6-doubles-de-test-mockito-et-intégration)                                 |
| Interpréter les résultats avant la livraison | [SonarQube](#7-sonarqube-et-intégration-continue) · [Selenium](#8-selenium--tests-fonctionnels-web) · [JMeter](#9-jmeter--tests-de-performance) |

## Épreuve écrite

- **Durée** — 2 h sur le cours et les travaux dirigés (TD).
- **Questions de cours** — notions et définitions du module.
- **Exercice de qualité** — [classer une exigence](#2-modèles-de-qualité-et-exigences-mesurables) ou [interpréter une métrique](#3-qualité-du-code-refactoring-et-métriques).
- **Exercice de test** — [concevoir des cas de test](#4-fondamentaux-du-test-et-conception-de-cas).
- **Exercice de code** — écrire ou corriger des tests [JUnit 5](#5-junit-5-et-jacoco) ou [Mockito](#6-doubles-de-test-mockito-et-intégration).

[Synthèse du module, diapositive 141](../docs/Cours/QL-Slides-10-Synthese-TD-TP-evaluation-bibliographie.pdf)

## 1. Fondements et assurance qualité

### Ce qu’on évalue

- **Logiciel** — programmes, documentation, configuration, données et tests livrés.
- **Qualité logicielle** — aptitude à satisfaire les besoins exprimés ou implicites dans l’usage prévu.
- **Difficulté de l’évaluation** — interdépendances, combinatoire et défauts difficiles à observer.
- **Détection précoce** — réduction du coût de correction et des risques économiques, humains et opérationnels.
- **Qualité des systèmes d’intelligence artificielle (IA)** — robustesse aux données bruitées, équité, explicabilité, traçabilité et dérive en production.

### Comment le projet organise la qualité

- **Génie logiciel** — analyser, spécifier, concevoir, coder, intégrer et maintenir sous contraintes de coût et de délai.
- **Plan de développement** — livrables, moyens, responsabilités et jalons.
- **Plan d’assurance qualité logiciel (PAQL)** — objectifs, revues, tests et métriques.

### Classer une activité qualité

Une même activité se classe selon son but, sa référence et sa méthode.

| Axe       | Notion                             | Question ou objectif                                                                |
| --------- | ---------------------------------- | ----------------------------------------------------------------------------------- |
| But       | Assurance qualité logicielle (AQL) | Prévenir les défauts par des actions planifiées sur le processus                    |
| But       | Contrôle qualité (CQ)              | Détecter les écarts sur le produit par des inspections, des tests ou des mesures    |
| Référence | Vérification                       | Le produit respecte-t-il la spécification ou les exigences de la phase précédente ? |
| Référence | Validation                         | Le produit répond-il aux besoins réels des utilisateurs ?                           |
| Méthode   | Analyse statique                   | Examiner un artefact sans exécuter le logiciel                                      |
| Méthode   | Test dynamique                     | Exécuter le logiciel et vérifier le résultat                                        |

- **Appliquer l’assurance qualité logicielle (AQL)**
  1. Suivre le processus actuel.
  2. Définir le processus attendu.
  3. Mesurer l’écart.
- **Classement d’une activité** — un test fondé sur la spécification relève à la fois du contrôle et de la vérification.
- **Recette** — valider le produit par rapport aux besoins des utilisateurs.

### Quand préparer chaque test dans le cycle en V

Chaque niveau est préparé pendant la phase qui en définit les attendus.

| Phase                | Niveau de test associé |
| -------------------- | ---------------------- |
| Besoins              | Acceptation ou recette |
| Spécification        | Système                |
| Conception générale  | Intégration            |
| Conception détaillée | Unitaire               |

Une fois la cible définie, choisir les scénarios à partir de la [spécification ou du code](#4-fondamentaux-du-test-et-conception-de-cas).

[Diapositives sur les fondements](../docs/Cours/QL-Slides-Chapitre-01-Introduction-et-enjeux.pdf)

## 2. Modèles de qualité et exigences mesurables

Une caractéristique identifie ce qui compte pour la qualité du produit.

Une exigence mesurable fixe ensuite le critère à vérifier.

### Choisir le modèle de qualité dans la famille SQuaRE

*SQuaRE* signifie *Software product Quality Requirements and Evaluation*.

| Référence     | Objet du modèle                              |
| ------------- | -------------------------------------------- |
| ISO/IEC 25010 | Qualité du produit                           |
| ISO/IEC 25019 | Qualité d’utilisation dans un contexte donné |
| ISO/IEC 25012 | Qualité des données                          |

- **Dimensions de la qualité d’utilisation dans le cours** — efficacité, efficience, satisfaction, absence de risques et couverture du contexte.
- **Efficacité** — atteinte des objectifs.
- **Efficience** — ressources mobilisées, dont le temps et l’effort.

### Identifier la caractéristique du produit avec ISO/IEC 25010:2023

| Caractéristique           | Question à poser                                                                        | Sous-caractéristiques                                                                                                                 |
| ------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Adéquation fonctionnelle  | Les fonctions couvrent-elles les besoins et donnent-elles les bons résultats ?          | Complétude, exactitude, pertinence                                                                                                    |
| Efficacité de performance | Le produit répond-il assez vite avec les ressources disponibles sous la charge prévue ? | Comportement temporel, utilisation des ressources, capacité                                                                           |
| Compatibilité             | Le produit peut-il coexister et échanger avec d’autres systèmes ?                       | Coexistence, interopérabilité                                                                                                         |
| Capacité d’interaction    | Le produit est-il accessible et facile à utiliser ?                                     | Reconnaissabilité, apprenabilité, opérabilité, protection contre les erreurs, engagement, inclusivité, assistance, auto-descriptivité |
| Fiabilité                 | Le produit reste-t-il disponible et se rétablit-il après une panne ?                    | Absence de défauts, disponibilité, tolérance aux pannes, récupérabilité                                                               |
| Sécurité                  | Les données et les accès sont-ils protégés ?                                            | Confidentialité, intégrité, non-répudiation, imputabilité, authenticité, résistance                                                   |
| Maintenabilité            | Le produit est-il facile à comprendre, à modifier et à tester ?                         | Modularité, réutilisabilité, analysabilité, modifiabilité, testabilité                                                                |
| Flexibilité               | Le produit peut-il s’adapter, être installé, passer à l’échelle ou être remplacé ?      | Adaptabilité, scalabilité, installabilité, remplaçabilité                                                                             |
| Sûreté (*safety*)         | Le produit protège-t-il les personnes, les biens et l’environnement des dangers ?       | Contraintes opérationnelles, identification des risques, sécurité intégrée (*fail-safe*), avertissement de danger, intégration sûre   |

- **Capacité** — charge que le système peut traiter avec les ressources disponibles.
- **Scalabilité** — aptitude à augmenter cette capacité.
  - Les [essais par paliers](#9-jmeter--tests-de-performance) permettent de comparer la capacité avant et après un ajout de ressources.

### Passer de la caractéristique à une exigence mesurable

1. Prioriser les caractéristiques selon le risque et le contexte du système.
2. Justifier le choix de chaque caractéristique prioritaire.
3. Formuler une exigence par propriété avec une grandeur, un seuil et des conditions de mesure.

**Exemple** — sous 300 connexions simultanées, 95 % des demandes d’affichage d’un cours répondent en moins de 2 s.

### Relier facteur et mesure avec le modèle de McCall

- **Structure** — facteur → critères → métriques.
- **Exploitation** — exactitude, fiabilité, efficacité, intégrité et utilisabilité.
- **Évolution** — maintenabilité, flexibilité et testabilité.
- **Transfert** — portabilité, réutilisabilité et interopérabilité.

[Modèles de qualité](../docs/Cours/QL-Slides-Chapitre-02-Modeles-de-qualite-logicielle.pdf) · [Travail dirigé sur ISO/IEC 25010](../docs/Cours/QL-TD1-Sans-correction-Qualite-logicielle-modele-ISO-IEC-25010-et-as.pdf)

## 3. Qualité du code, refactoring et métriques

Le nommage facilite la lecture du code.

Les problèmes détectés guident les refactorings à vérifier par les tests de non-régression.

### Nommer les éléments Java

| Élément                        | Convention                            |
| ------------------------------ | ------------------------------------- |
| Classe, interface, énumération | Nom en `UpperCamelCase`               |
| Méthode                        | Verbe en `lowerCamelCase`             |
| Variable, attribut, paramètre  | `lowerCamelCase`                      |
| Constante `static final`       | `MAJUSCULES_AVEC_SOULIGNES`           |
| Package                        | Minuscules sans soulignement          |
| Classe de test                 | `NomClasseTesteeTest`                 |
| Méthode de test                | Nom décrivant le comportement attendu |

### Refactoriser sans changer le comportement

1. Écrire les tests de non-régression avant de modifier le code.
2. Avancer par petits changements.
3. Rejouer les tests après chaque changement.

#### Choisir la correction d’après le problème repéré

| Mauvaise odeur (*code smell*)          | Correction typique                                    |
| -------------------------------------- | ----------------------------------------------------- |
| Méthode longue ou plusieurs intentions | Extraire des méthodes nommées                         |
| Duplication                            | Extraire le traitement commun                         |
| Nombre magique                         | Introduire une constante nommée                       |
| Trop de paramètres                     | Introduire un objet paramètre                         |
| Classe Dieu                            | Répartir les responsabilités                          |
| `if` ou `switch` répété par type       | Introduire un polymorphisme, une stratégie ou un état |
| Commentaire compensant un code obscur  | Renommer ou simplifier le code                        |

### Guider les choix de conception

- **Limiter le code à entretenir**
  - **DRY** (*Don’t Repeat Yourself*) — éviter les répétitions.
  - **KISS** (*Keep It Simple, Stupid*) — privilégier la simplicité.
  - **YAGNI** (*You Aren’t Gonna Need It*) — éviter le code ajouté pour un besoin hypothétique.
- **Distribuer les responsabilités et faciliter les extensions**
  - **Responsabilité unique (SRP, *Single Responsibility Principle*)** — une seule raison de changer par classe.
  - **Ouvert/fermé (OCP, *Open/Closed Principle*)** — ajouter des comportements par extension.
    - **Lecteur multimédia** — ajouter un lecteur par format derrière une interface commune.
  - **Inversion des dépendances (DIP, *Dependency Inversion Principle*)** — faire dépendre le haut niveau d’une abstraction.
    - **Interrupteur** — injecter un `Switchable` pour pouvoir utiliser une ampoule, un ventilateur ou un [double de test](#6-doubles-de-test-mockito-et-intégration).

### Choisir la métrique qui répond à la question

#### Taille et structure

| Métrique                                                                 | Mesure                                          | Repère du cours |
| ------------------------------------------------------------------------ | ----------------------------------------------- | --------------- |
| Lignes de code (LOC, *Lines of Code*)                                    | Taille du code                                  |                 |
| Lignes de code hors commentaires (NCLOC, *Non-Commenting Lines of Code*) | Lignes hors commentaires et lignes vides        |                 |
| Duplication                                                              | Pourcentage de lignes dupliquées                | < 3 %           |
| Couplage (CBO, *Coupling Between Objects*)                               | Dépendances entre classes                       | Faible          |
| Manque de cohésion (LCOM, *Lack of Cohesion in Methods*)                 | Manque d’unité des responsabilités d’une classe | Faible          |

#### Flot de contrôle et couverture

| Métrique                | Mesure                                                        | Repère du cours              |
| ----------------------- | ------------------------------------------------------------- | ---------------------------- |
| Complexité cyclomatique | Nombre de chemins indépendants                                | ≤ 10 par méthode             |
| Complexité cognitive    | Difficulté de lecture du flot, notamment due aux imbrications | ≤ 15 par méthode             |
| Couverture              | `100 × éléments exécutés / éléments mesurables`               | 70–80 % sur le code critique |

#### Effort de correction

| Métrique        | Mesure                                                       | Repère du cours      |
| --------------- | ------------------------------------------------------------ | -------------------- |
| Dette technique | Temps estimé pour corriger les problèmes de maintenabilité   |                      |
| Ratio de dette  | `100 × effort de remédiation / coût de développement estimé` | < 5 % pour la note A |

### Calculer la complexité de McCabe

1. Construire le graphe avec un nœud par bloc ou décision, des arcs pour les issues et une sortie commune.
2. Calculer `V(G) = E − N + 2` avec `E` arcs et `N` nœuds.
   - **Raccourci pour les décisions binaires** — `V(G) = nombre de décisions + 1`.
3. Choisir les chemins indépendants.
   - Chaque nouveau chemin doit contenir au moins un arc absent des chemins déjà retenus.

**Triangle du TD 2**

- **Graphe au niveau des `if`** — quatre décisions donnent `V = 5`.
- **Graphe avec court-circuit décomposé** — onze décisions élémentaires donnent `V = 12`.

[Diapositives sur la qualité du code et les métriques](../docs/Cours/QL-Slides-Chapitre-03-Assurance-qualite-qualite-du-code-et-metriques.pdf) · [Travail dirigé sur le refactoring](../docs/Cours/QL-TD3-Sans-correction-Qualite-du-code-nommage-code-smells-et-refact.pdf)

## 4. Fondamentaux du test et conception de cas

### Relier la cause à l’écart observé

Une erreur peut introduire un défaut qui provoque une défaillance à l’exécution.

- **Erreur** — action humaine incorrecte.
- **Défaut** — imperfection introduite dans un artefact.
  - **Défaut dormant** — défaut que les conditions d’exécution n’activent pas.
- **Défaillance** — écart observable lorsque le défaut est activé à l’exécution.

### Organiser une campagne de test

1. **Planifier** — fixer le périmètre, les risques et les critères d’arrêt.
2. **Analyser** — déterminer quoi tester.
3. **Concevoir** — dériver les cas de test.
4. **Implémenter** — préparer les données et scripts.
5. **Exécuter** — relever les verdicts et signaler les anomalies.
6. **Clôturer** — présenter les métriques et le bilan.

#### Après la correction d’un défaut

- **Confirmation d’une correction** — rejouer le cas qui a révélé le défaut.
- **Non-régression** — rejouer les tests pertinents pour détecter des effets de bord.

### Choisir la cible du test

Le [cycle en V](#1-fondements-et-assurance-qualité) relie les niveaux aux phases de développement.

La pyramide répartit surtout l’effort entre tests unitaires, d’intégration et de bout en bout.

| Niveau                           | Cible                     | Pyramide indicative |
| -------------------------------- | ------------------------- | ------------------- |
| Unitaire                         | Méthode ou classe isolée  | ≈ 70 %              |
| Intégration                      | Contrats entre composants | ≈ 20 %              |
| Système                          | Produit complet           |                     |
| Acceptation                      | Besoins du client         |                     |
| Bout en bout (E2E, *end-to-end*) | Parcours complet          | ≈ 10 %              |

- **Types transversaux** — fonctionnel, non fonctionnel, structurel et non-régression.

### Les sept principes de l’ISTQB

*ISTQB* signifie *International Software Testing Qualifications Board*.

1. **Présence de défauts** — les tests révèlent des défauts sans exclure les risques résiduels.
2. **Exhaustivité impossible** — sélectionner les cas selon les risques et priorités.
3. **Tester tôt** — réduire le coût de correction.
4. **Regroupement des défauts** — une minorité de modules concentre souvent les défauts.
5. **Paradoxe du pesticide** — renouveler les cas pour trouver d’autres défauts.
6. **Dépendance au contexte** — adapter les tests au produit et à ses risques.
7. **Illusion d’absence de défauts** — des tests réussis peuvent laisser des besoins insatisfaits.

### Décrire le cas et son verdict

- **Cas de test** — description, préconditions éventuelles, entrées et résultat attendu.
- **Oracle** — règle qui établit le verdict en comparant l’attendu et l’obtenu.
  - Un oracle automatisé rend le verdict à chaque exécution de non-régression.

### Choisir les entrées à partir de la spécification

En **boîte noire**, la forme de la règle indique la technique de conception.

- **Partitions d’équivalence** — choisir un représentant par classe de comportement valide ou invalide.
  - **Valeurs limites** — tester juste en dessous, à la borne et juste au-dessus.
  - **Bornes de `[0, 59]`** — `−1, 0, 1, 58, 59, 60`.
- **Table de décision** — représenter chaque combinaison faisable dans une colonne avec son action attendue.
  - **Taille maximale** — `2^n` combinaisons pour `n` conditions booléennes.
  - **Fusion de règles** — fusionner les colonnes pour lesquelles une condition est indifférente.
  - Deux règles peuvent produire le même résultat tout en exerçant des conditions différentes.
- **Transitions d’états** — partir d’un état initial, appliquer un événement et vérifier l’état ou la sortie attendue.
  - **Transition interdite** — vérifier la réaction à un événement invalide dans l’état courant.

En **boîte grise**, une connaissance partielle du système, par exemple son architecture, aide aussi à choisir les cas.

### Choisir les cas à partir de la structure du code

En **boîte blanche**, l’objectif de couverture indique quels cas ajouter.

| Objectif     | Élément à exercer                                         |
| ------------ | --------------------------------------------------------- |
| Instructions | Chaque instruction                                        |
| Branches     | Chaque issue de décision, y compris les cas d’un `switch` |
| Conditions   | Chaque condition élémentaire à vrai et à faux             |
| Chemins      | Parcours faisables dans le graphe de contrôle             |

#### Effet du court-circuit sur les cas à prévoir

- **Branches d’un `if (A && B)`** — prévoir un résultat vrai et un résultat faux.
- **Conditions de `A && B`** — couvrir `A=false`, `A=true, B=false` et `A=true, B=true`.
  - `B` est ignorée quand `A` est fausse.
- **Court-circuit de `A || B`** — `B` est ignorée quand `A` est vraie.

Les [rapports JaCoCo](#5-junit-5-et-jacoco) aident à repérer les branches qui restent à exercer.

### Passer du cas au test unitaire

- **Développement dirigé par les tests (TDD, *Test-Driven Development*)** — rouge (test en échec) → vert (code minimal) → refactoring (tests verts).
- **Arrange–Act–Assert (AAA)** — préparer données et doubles → appeler le comportement → vérifier le résultat ou l’interaction.

| F.I.R.S.T.        | Critère                           |
| ----------------- | --------------------------------- |
| *Fast*            | Rapide                            |
| *Isolated*        | Indépendant des autres tests      |
| *Repeatable*      | Déterministe                      |
| *Self-validating* | Verdict automatique               |
| *Thorough*        | Cas positifs, négatifs et limites |

[Diapositives sur les fondamentaux du test](../docs/Cours/QL-Slides-Chapitre-04-Fondamentaux-du-test.pdf) · [Travail dirigé sur la conception de cas](../docs/Cours/QL-TD2-Sans-correction-Conception-de-cas-de-test-et-metriques.pdf)

## 5. JUnit 5 et JaCoCo

JUnit exécute les cas et rend le verdict à partir des assertions.

JaCoCo mesure le code exercé pendant ces mêmes exécutions.

### Comprendre ce qui exécute les tests

- **Platform** — découvre et lance les tests sur la machine virtuelle Java (JVM).
- **Jupiter** — fournit les annotations, assertions et extensions.
- **Vintage** — exécute les tests JUnit 3 et JUnit 4.

### Placer et lancer les tests dans Maven

| Élément             | Emplacement ou commande           |
| ------------------- | --------------------------------- |
| Code de production  | `src/main/java`                   |
| Code de test        | `src/test/java`                   |
| Ressources de test  | `src/test/resources`              |
| Dépendance de test  | `org.junit.jupiter:junit-jupiter` |
| Plugin d’exécution  | Maven Surefire                    |
| Lancement des tests | `mvn test`                        |

#### Lire le résultat de l’exécution

- **Failure** — une assertion échoue.
- **Error** — une exception inattendue ou un problème d’exécution interrompt le test.

### Déclarer un test JUnit

| Élément              | Import                                              |
| -------------------- | --------------------------------------------------- |
| Annotations de base  | `org.junit.jupiter.api`                             |
| Assertions           | `import static org.junit.jupiter.api.Assertions.*;` |
| `@ParameterizedTest` | `org.junit.jupiter.params`                          |
| Sources d’arguments  | `org.junit.jupiter.params.provider`                 |

#### Préparer et nettoyer les données

- **Cycle de vie** — `@BeforeAll` → ( `@BeforeEach` → test → `@AfterEach` ) → `@AfterAll`.
- **Méthodes `*All`** — statiques avec le cycle de vie par défaut.
- **Méthodes `*Each`** — exécutées pour chaque invocation.

#### Nommer, organiser ou filtrer les tests

- **`@Test`** — test ordinaire, généralement `void` et sans paramètre.
- **`@DisplayName`** — nom lisible dans le rapport.
- **`@Nested`** — regroupement des tests par contexte.
- **`@Disabled("raison")`** — désactivation d’un test.
- **`@Order`** — ordre explicite avec `@TestMethodOrder(OrderAnnotation.class)`.
- **`@EnabledOnOs`** — exécution conditionnée au système.
- **`@EnabledOnJre` et `@EnabledForJreRange`** — exécution conditionnée à la version de Java.

### Traduire l’attendu en assertion

| Assertion                                            | Usage                                                          |
| ---------------------------------------------------- | -------------------------------------------------------------- |
| `assertEquals(attendu, obtenu)` ou `assertNotEquals` | Égalité des valeurs, via `equals()` pour les objets            |
| `assertEquals(attendu, obtenu, delta)`               | Écart maximal absolu pour les flottants                        |
| `assertSame` ou `assertNotSame`                      | Identité des références                                        |
| `assertTrue` ou `assertFalse`                        | Valeur d’une condition                                         |
| `assertNull` ou `assertNotNull`                      | Nullité d’une référence                                        |
| `assertArrayEquals`                                  | Contenu des tableaux                                           |
| `assertThrows(Type.class, () -> appel())`            | Récupération d’une exception du type attendu ou d’un sous-type |
| `assertDoesNotThrow(() -> appel())`                  | Appel sans exception                                           |
| `assertTimeout`                                      | Vérification du délai à la fin de l’appel                      |
| `assertTimeoutPreemptively`                          | Interruption de l’appel au dépassement du délai                |
| `assertAll(() -> …, () -> …)`                        | Regroupement des échecs de plusieurs assertions                |
| `fail("…")`                                          | Échec explicite                                                |

#### Vérifier la précision et le contrat d’égalité

- **Égalité métier** — redéfinir `hashCode()` de façon cohérente avec `equals()`.
- **Choix du `delta`** — suivre la précision attendue du résultat.

### Fournir les données des tests paramétrés

- **`@ParameterizedTest`** — une invocation par jeu d’arguments.
- **Signature du test** — faire correspondre le nombre, l’ordre et les types des paramètres à la source.

| Source                                                                        | Usage                                                                                       |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| `@ValueSource(ints = {0, 59})`                                                | Un littéral d’un seul type par invocation, sans `null`                                      |
| `@NullSource`                                                                 | `null` pour un paramètre de type référence                                                  |
| `@EmptySource`                                                                | Chaîne, tableau ou collection vide                                                          |
| `@NullAndEmptySource`                                                         | Cas nul et cas vide                                                                         |
| `@EnumSource(MonEnum.class)`                                                  | Constantes d’une énumération, avec filtre `names` facultatif                                |
| `@CsvSource({"1,2,3,01:02:03"})`                                              | Plusieurs colonnes par cas, y compris l’attendu                                             |
| `@CsvFileSource(resources = "/duree_comparer_tests.csv", numLinesToSkip = 1)` | Fichier de valeurs séparées par des virgules (CSV) dans les ressources, avec en-tête ignoré |
| `@MethodSource("casEgalite")`                                                 | Fabrique usuelle `static Stream<Arguments>` pour objets, combinaisons ou `null`             |

**Exemple de valeurs limites** — une invocation pour chaque seconde invalide.

```java
@ParameterizedTest
@ValueSource(ints = {-1, 60})
void refuseLesSecondesHorsBornes(int secondes) {
    Duree duree = new Duree(0, 0, 0);
    assertThrows(IllegalArgumentException.class, () -> duree.setSecondes(secondes));
}
```

#### Répéter un scénario ou générer des tests

- **`@RepeatedTest(n)`** — répétition du même scénario.
- **`@TestFactory`** — création d’un flux ou d’une collection de `DynamicTest` à l’exécution.

### Mesurer la couverture avec JaCoCo

#### Produire la mesure pendant les tests

- **JaCoCo** (*Java Code Coverage*) — collecte les données de couverture à l’exécution des tests.
- **`prepare-agent`** — attache l’agent qui instrumente le bytecode.
- **`report`** — génère un rapport à la phase définie dans le `pom.xml`.
- **`mvn clean test`** — suffit si l’objectif `report` est lié à la phase `test`.
- **`mvn clean verify`** — passe aussi par les phases `package` et `verify`.

#### Choisir le rapport selon le destinataire

- **Rapport HTML** — `target/site/jacoco/index.html`.
  - **Code couleur** — vert couvert, rouge non couvert, jaune partiel.
- **Import [SonarQube](#7-sonarqube-et-intégration-continue)** — `target/site/jacoco/jacoco.xml`.

#### Utiliser la mesure pour compléter les cas

- **Couverture des branches** — une ligne exécutée peut contenir une branche encore non couverte.
- **Verdict du test** — les assertions vérifient le comportement attendu.

### Application à `Duree`

#### Mesurer puis compléter la suite de tests

1. Générer `DureeTest` dans IntelliJ via *Generate > Test*.
2. Initialiser les tests avec `fail("Not yet implemented")`.
3. Mesurer la couverture initiale avec *Run with Coverage*.
4. Remplacer les tests provisoires par des cas nommés portant chacun sur un comportement.
5. Relancer les tests et viser une couverture proche de 100 % dans cet exercice.

#### Déduire les vérifications du contrat

- **Entrées**
  - **Heures** — valeurs positives ou nulles.
  - **Minutes et secondes** — valeurs dans `[0, 59]`.
  - **Entrée valide** — vérifier la valeur relue avec le getter.
  - **Entrée invalide** — vérifier l’`IllegalArgumentException`.
- **Format et affichage**
  - **`formatDuree()`** — `hh:mm:ss` avec au moins deux chiffres par champ.
  - **Cas à vérifier** — `00:00:00`, `01:02:03` et `23:59:59`.
  - **`afficherDuree()`** — capturer `System.out` dans un `ByteArrayOutputStream` pour vérifier le texte.
  - **Nettoyage** — restaurer `System.out` après la capture.
- **Ordre et égalité**
  - **`comparer(autre)`** — renvoie `−1`, `0` ou `1` selon l’ordre des durées.
  - **Cas de comparaison** — tester les deux sens pour la première unité qui diffère, puis l’égalité.
  - **`isEquals(autre)`** — comparer les trois champs de deux objets distincts.
  - **Cas d’égalité** — prévoir deux durées égales et une différence par unité.
- **Incrément et report**
  - **`nextSeconde()` et `nextMinute()`** — couvrir l’incrément ordinaire et le report de `59` à `0`.
  - **Défaut au report** — le code fourni passe `60` au setter avant le report, ce qui lève une exception.

#### Associer chaque série de cas à sa source JUnit

| Source             | Cas de test                                            |
| ------------------ | ------------------------------------------------------ |
| `@ValueSource`     | Les 60 secondes valides, avec valeur acceptée et relue |
| `@CsvSource`       | `h,m,s,formatAttendu` pour `formatDuree()`             |
| `@CsvFileSource`   | `h1,m1,s1,h2,m2,s2,resultatAttendu` pour `comparer()`  |
| `@MethodSource`    | Paires d’objets égaux ou différents pour `isEquals()`  |
| `@RepeatedTest(5)` | Cinq répétitions du scénario de comparaison            |

- **Fichier de comparaison** — `duree_comparer_tests.csv` dans `src/test/resources`.
- **Résultat enregistré** — 89 exécutions (60 + 8 + 9 + 7 + 5).

[Diapositives JUnit 5](../docs/Cours/QL-Slides-Chapitre-05-Tests-unitaires-avec-JUnit-5.pdf) · [Exercices JUnit](<../docs/TP N° 7 Qualité Logicielle JUnit.pdf>) · [Fichier Duree.java](../docs/Duree.java) · [Exercices de paramétrage](<../docs/TP N° 10 Qualité Logicielle JUnit Test Paramétré.pdf>) · [Code des tests paramétrés](../TP-10/project/src/test/java/DureeTest.java) · [Résultats des tests paramétrés](../TP-10/report/TP10_Qualite_Logicielle_Rabya_RAGHIB.pdf)

## 6. Doubles de test, Mockito et intégration

Un double isole la classe pour vérifier son résultat ou ses interactions.

Un test d’intégration exerce la collaboration entre composants réels.

### Choisir le double selon le besoin

| Double           | Rôle                                                                            |
| ---------------- | ------------------------------------------------------------------------------- |
| Dummy            | Remplit un paramètre inutilisé                                                  |
| Stub (bouchon)   | Fournit une réponse prédéfinie                                                  |
| Fake             | Fournit une implémentation simplifiée, par exemple un dépôt en mémoire          |
| Spy (espion)     | Observe les appels d’un objet réel dont il garde habituellement le comportement |
| Mock (simulacre) | Permet de programmer des réponses et de vérifier les interactions attendues     |

### Préparer la classe réelle et ses doubles

- **Classe testée** — instancier la classe réelle.
- **Choix des doubles** — simuler les dépendances externes et garder les objets valeur réels.
- **Injection** — fournir les doubles de ses dépendances, de préférence par constructeur.
- **Création du mock** — `mock(Interface.class)` ou `@Mock`.
- **Extension JUnit** — `@ExtendWith(MockitoExtension.class)` initialise les annotations avec `mockito-junit-jupiter`.
- **`@InjectMocks`** — construit ou réutilise l’objet testé et lui injecte les doubles disponibles.
- **`@Captor`** — déclare un captor que l’extension initialise.

### Programmer le comportement des doubles

| Besoin                           | Syntaxe                                        |
| -------------------------------- | ---------------------------------------------- |
| Renvoyer une valeur              | `when(mock.methode(...)).thenReturn(valeur)`   |
| Lever une exception              | `when(mock.methode(...)).thenThrow(exception)` |
| Faire échouer une méthode `void` | `doThrow(exception).when(mock).methode(...)`   |

### Vérifier les interactions après l’appel

Vérifier les appels qui font partie du comportement attendu en plus des assertions sur le résultat.

| Besoin                                                     | Syntaxe                               |
| ---------------------------------------------------------- | ------------------------------------- |
| Vérifier un appel                                          | `verify(mock).methode(...)`           |
| Vérifier exactement `n` appels                             | `verify(mock, times(n)).methode(...)` |
| Vérifier zéro appel à une méthode                          | `verify(mock, never()).methode(...)`  |
| Fixer un minimum ou un maximum                             | `atLeastOnce()` ou `atMost(n)`        |
| Vérifier zéro interaction avec le double                   | `verifyNoInteractions(mock)`          |
| Vérifier zéro interaction restante après les vérifications | `verifyNoMoreInteractions(mock)`      |

- **Ordre des interactions** — créer `InOrder ordre = inOrder(mockA, mockB)` puis appeler `ordre.verify(...)` dans l’ordre attendu.

#### Spécifier les arguments avec des matchers

- **Matchers usuels** — `anyInt()`, `anyString()` et `eq(valeur)`.
- **Règle des matchers** — si un argument utilise un matcher, tous les arguments de l’appel en utilisent un.

#### Inspecter un argument transmis à la dépendance

1. Créer un captor avec `ArgumentCaptor.forClass(Type.class)`.
2. Passer `captor.capture()` dans `verify`.
3. Lire l’argument avec `captor.getValue()`.
4. Vérifier les propriétés de l’argument capturé.

### Appliquer les deux types de vérification

#### Additionner des aires

- **Aires réelles** — tester `CalculatriceAire.aire(List<IForme>)` avec un cercle et un rectangle.
- **Carré simulé** — créer un `mock(IForme.class)` et programmer `aire()` pour renvoyer `4.0`.
- **Total des aires** — comparer avec un `delta` de `0.01`.
- **Interaction du carré** — vérifier un appel à `aire()`.

#### Vérifier la délégation au service d’addition

```java
Iaddition addition = mock(Iaddition.class);
Calculatrice calculatrice = new Calculatrice(addition);
when(addition.add(10, 20)).thenReturn(30);

int obtenu = calculatrice.calCSomme(10, 20);

assertEquals(30, obtenu);
verify(addition, times(1)).add(10, 20);
```

Le test combine une **assertion sur la somme** et une **vérification de la délégation à `add`**.

Avec `new additionneur()`, le test conserve l’assertion sur une somme calculée par le vrai service.

### Passer des doubles à l’intégration

- **Objectif** — vérifier les formats, les contrats et l’ordre des appels entre composants réels.

#### Choisir une stratégie d’assemblage

- **Approche descendante** — remplacer les modules de bas niveau par des bouchons.
- **Approche ascendante** — appeler les modules de bas niveau avec des pilotes.
- **Intégration incrémentale** — assembler et tester progressivement.
- **Assemblage `big bang`** — intégration de tous les modules en une fois, difficile à diagnostiquer.

#### Exécuter l’intégration dans la chaîne de livraison

En intégration continue (CI, *Continuous Integration*), Testcontainers peut démarrer une vraie base de données en conteneur pour les tests.

[Diapositives Mockito et intégration](../docs/Cours/QL-Slides-Chapitre-06-Doubles-de-test-et-tests-dintegration.pdf) · [Exercices Mockito](<../docs/ENSAM TD N° 7 MQL Mockito Enoncée.pdf>) · [Résultats des tests Mockito](../TP-Mockito/report/TP_Mockito_Qualite_Logicielle_Rabya_RAGHIB.pdf)

## 7. SonarQube et intégration continue

La porte qualité combine les résultats de l’analyse statique avec des mesures issues des tests, comme la couverture JaCoCo.

### Suivre le rapport dans la chaîne de livraison

1. Compiler le code.
2. Exécuter les tests pour produire les mesures JaCoCo.
3. Envoyer le rapport d’analyse au serveur avec SonarScanner.
4. Laisser le *Compute Engine* traiter le rapport.
   - Le tableau de bord affiche les problèmes, leurs mesures et le verdict de la porte qualité.
   - **Indicateurs** — notes A–E, dette technique, taille, complexité cyclomatique et complexité cognitive.
5. Poursuivre les tests d’intégration, fonctionnels et de performance si la porte est franchie.
6. Déployer après validation des contrôles prévus.

### Distinguer les règles du verdict

- **Profil qualité** — règles d’analyse actives pour un langage.
- **Quality Gate** — conditions qui déterminent le verdict `passed` ou `failed`.
- **Clean as You Code** — donner la priorité à la qualité du nouveau code.
- **Porte personnalisée** — possibilité de définir des conditions sur le code global.

#### Seuils de la porte par défaut

| Conditions de *Sonar way* sur le nouveau code | Exigence               |
| --------------------------------------------- | ---------------------- |
| Problèmes                                     | Aucun nouveau problème |
| Points chauds de sécurité                     | Tous examinés          |
| Couverture                                    | ≥ 80 %                 |
| Duplication                                   | ≤ 3 %                  |

### Comprendre et traiter les problèmes signalés

| Type de problème   | Sens                       |
| ------------------ | -------------------------- |
| Bug                | Problème de fiabilité      |
| Vulnérabilité      | Faille de sécurité         |
| *Code smell*       | Problème de maintenabilité |
| *Security hotspot* | Code sensible à examiner   |

- **Sévérités du cours** — `Blocker` → `Critical` → `Major` → `Minor` → `Info`.
- **Décision après examen** — confirmer, corriger, accepter ou classer en faux positif.
- **Impacts** — un même problème peut toucher plusieurs dimensions de qualité.

### Application à GestionComptes

#### Préparer et lancer l’analyse

1. Démarrer SonarQube en local.
2. Créer le projet `ExempleGestionComptes`.
3. Générer un jeton de projet.
4. Exécuter les tests et générer le XML JaCoCo avant l’analyse.

```text
mvn clean verify sonar:sonar -Dsonar.projectKey=ExempleGestionComptes -Dsonar.host.url=http://localhost:9000
```

- **`mvn clean`** — supprime `target`.
- **`mvn install`** — reconstruit et installe le JAR localement après les tests et rapports configurés.
- **`-Dsonar.qualitygate.wait=true`** — attend le verdict pour le répercuter sur le build.

#### Appliquer la même logique à l’analyse Python

- **Analyse Python** — utiliser le scanner du projet Python.
- **Couverture de l’exemple Python** — le tableau de bord affichait 0 % sans rapport de couverture importé.

#### Corriger le code signalé et rejouer les tests

- **Package** — `System` → `system`.
- **Encapsulation** — rendre les attributs privés et fournir des accesseurs.
- **Nommage** — appliquer le camelCase.
- **Code inutilisé** — supprimer le code commenté.
- **Génériques** — utiliser l’opérateur diamant dans `new ArrayList<>()`.
- **Journalisation** — utiliser un `Logger` et un `FileHandler` pour écrire dans `app.log`.
  - **Nettoyage** — fermer le handler après utilisation.
- **Tests de correction** — couvrir les opérations acceptées ou refusées, les accesseurs et le journal.

#### Expliquer le verdict de la porte personnalisée

- **`SchoolQualityGates`** — 12 conditions évaluées sur le code global.
- **Règle de verdict** — une seule condition en échec suffit à bloquer la porte.

| Condition                | Seuil                    | Mesure finale | Verdict                      |
| ------------------------ | ------------------------ | ------------- | ---------------------------- |
| Couverture               | ≥ 80 %                   | 100 %         | Réussite                     |
| Complexité cyclomatique  | ≤ 4 au départ, puis ≤ 50 | 33            | Réussite avec le seuil final |
| Conditions non couvertes | ≤ 2                      | 0             | Réussite                     |
| Conditions à couvrir     | ≤ 4                      | 16            | Échec                        |

- **Progression de la couverture** — 61,4 % → 73,4 % → 100 %.
- **Progression de la dette** — 214 min → 0 min.
- **Tests finaux** — 13 réussis.

La couverture de toutes les conditions ramène les **conditions non couvertes** à zéro.

Le total des **conditions à couvrir** reste de 16 et bloque la porte.

[Diapositives SonarQube](../docs/Cours/QL-Slides-Chapitre-07-Inspection-continue-avec-SonarQube.pdf) · [Énoncé SonarQube](<../SonarQube/TP 5 Inspection Continue SonarQube.pdf>) · [Résultats de l’analyse](../SonarQube/report/TP-08_SonarQube_Rabya_RAGHIB.pdf)

## 8. Selenium — tests fonctionnels web

Après les tests des composants, Selenium exerce un parcours complet dans un navigateur réel.

### Choisir le composant Selenium

- **WebDriver** — pilote un navigateur réel via le protocole du *World Wide Web Consortium* (W3C).
- **Selenium IDE** — enregistre et rejoue des parcours.
- **Selenium Grid** — distribue les tests sur plusieurs navigateurs ou machines.
- **Coût des tests d’interface** — ils sont plus lents et plus sensibles aux changements que les tests unitaires.

### Dérouler un test de navigateur

| Étape                          | Commande ou annotation                     |
| ------------------------------ | ------------------------------------------ |
| Démarrer le navigateur         | `@BeforeEach`                              |
| Ouvrir la page                 | `get(url)`                                 |
| Localiser un élément           | `findElement(By…)`                         |
| Localiser une liste d’éléments | `findElements(By…)`                        |
| Agir                           | `sendKeys`, `click`, `clear`               |
| Lire                           | `getText`, `getCurrentUrl`, `getAttribute` |
| Vérifier                       | Assertion JUnit                            |
| Terminer la session            | `quit()` dans `@AfterEach`                 |

#### Gérer la session du navigateur

- **`close()`** — ferme la fenêtre courante.
- **Exécution sans fenêtre** — utiliser `--headless=new` sur un agent CI sans écran.
- **Sélection d’Edge** — lancer `mvn test -Dselenium.browser=edge`.

#### Cibler et attendre les éléments

- **Ordre des localisateurs** — identifiant stable `id` → `name` → CSS (*Cascading Style Sheets*) → XPath (*XML Path Language*).
- **Attente explicite** — `WebDriverWait` synchronise le test sur une condition.
- **Délai maximal** — `new WebDriverWait(driver, Duration.ofSeconds(10))`.
- **Avant une lecture** — appeler `wait.until(ExpectedConditions.visibilityOfElementLocated(locator))`.
- **Avant un clic** — attendre `elementToBeClickable(locator)`.
- **Après une redirection** — attendre `urlToBe(url)`.

### Séparer les actions de page et les vérifications

- **Page Object** — `LoginPage` et `PageSecurisee` encapsulent les localisateurs et actions.
- **Rôle du test** — décrire le parcours et vérifier le résultat.

#### Localisateurs dans les classes de page

| Élément               | Localisateur                                     |
| --------------------- | ------------------------------------------------ |
| Identifiant           | `By.id("username")`                              |
| Mot de passe          | `By.id("password")`                              |
| Bouton de connexion   | `By.cssSelector("#login button[type='submit']")` |
| Bandeau d’information | `By.id("flash")`                                 |

#### Attendus dans les tests de connexion

| Scénario            | Redirection | Bandeau                     |
| ------------------- | ----------- | --------------------------- |
| Connexion valide    | `/secure`   | Succès de connexion         |
| Mot de passe erroné | `/login`    | Erreur                      |
| Déconnexion         | `/login`    | Confirmation de déconnexion |

[Diapositives Selenium](../docs/Cours/QL-Slides-Chapitre-08-Tests-fonctionnels-avec-Selenium.pdf)

## 9. JMeter — tests de performance

Un test de performance relie une [exigence mesurable](#2-modèles-de-qualité-et-exigences-mesurables) à un profil de charge.

### Choisir le profil de charge selon l’objectif

| Type                    | Profil de charge       | Objectif                                                             |
| ----------------------- | ---------------------- | -------------------------------------------------------------------- |
| Charge (*load*)         | Nominale               | Vérifier les seuils                                                  |
| Stress                  | Au-delà de la capacité | Trouver le point de rupture et observer le comportement              |
| Endurance (*soak*)      | Prolongée              | Vérifier la stabilité et détecter les fuites                         |
| Pic (*spike*)           | Montée brutale         | Vérifier l’absorption et la récupération                             |
| Capacité ou scalabilité | Paliers successifs     | Trouver la capacité et mesurer l’effet de ressources supplémentaires |

### Choisir ce qu’il faut mesurer

#### Durée des réponses

- **Temps de réponse** — de l’envoi à la réception du dernier octet.
- **Latence** — de l’envoi à la réception du premier octet.
- **P50** — médiane des durées.
- **P95** — seuil que respectent environ 95 % des durées mesurées.

#### Activité et échecs sous la charge

- **Débit** — `requêtes / durée (s)`.
- **Taux d’erreur** — `100 × échecs / échantillons`.
- **Concurrence** — utilisateurs actifs simultanément.

#### Ressources mobilisées

- **Ressources à surveiller** — processeur, mémoire, réseau, disque et base de données.

### Configurer le plan de test JMeter

| Élément                          | Rôle                                          |
| -------------------------------- | --------------------------------------------- |
| Groupe d’unités (*Thread Group*) | Utilisateurs, rampe de montée et itérations   |
| Échantillonneur (*sampler*)      | Requête à exécuter                            |
| Assertion                        | Contrôle du statut, du contenu ou de la durée |
| *Timer*                          | Pause entre actions                           |
| Configuration                    | Données CSV, cookies ou valeurs HTTP communes |
| Récepteur (*listener*)           | Collecte des mesures                          |

#### Conduire un essai comparable

1. Fixer des seuils mesurables.
2. Définir des scénarios représentatifs.
3. Exécuter dans un environnement de test autorisé et supervisé.
4. Relever moyenne, médiane, P90, P95, P99, débit et erreurs.
5. Modifier un facteur à la fois.
6. Rejouer les mêmes profils pour mesurer l’effet.

### Application à une API locale

#### Scénario commun aux profils de charge

- **Requête** — `GET /api/produits`.
- **Itérations** — 10 par utilisateur.
- **Critères de réussite par requête**
  - Statut HTTP 200.
  - Durée ≤ 500 ms.

#### Comparer les mesures

| Profil                  | Échantillons |      P95 |        Débit |  Échecs |
| ----------------------- | -----------: | -------: | -----------: | ------: |
| 50 utilisateurs en 10 s |          500 |    92 ms |  48,50 req/s |     0 % |
| 200 utilisateurs en 2 s |        2 000 | 1 170 ms | 174,43 req/s | 87,75 % |

- **Saturation** — quand les dix fils sont occupés, les requêtes s’accumulent dans la file d’attente.
  - La file prolonge les temps de réponse.
  - Une réponse HTTP 200 échoue au critère de durée si elle dépasse 500 ms.
- **Capacité théorique** — `10 / 0,050 ≈ 200 requêtes/s` hors surcoûts.
  - **Hypothèse de service** — chaque requête occupe un fil pendant 20 à 80 ms, avec une moyenne de 50 ms.
- **Améliorations à mesurer séparément** — cache de produits et pool plus grand.

#### Rejouer un profil en ligne de commande

```text
jmeter -n -t produits.jmx -Jutilisateurs=50 -Jrampe=10 -l 50.jtl -e -o html-50
```

| Option  | Effet                                                  |
| ------- | ------------------------------------------------------ |
| `-n`    | Exécute sans interface graphique                       |
| `-t`    | Désigne le plan                                        |
| `-J`    | Définit une propriété du profil                        |
| `-l`    | Écrit le fichier de résultats                          |
| `-e -o` | Génère le rapport HTML dans un dossier vide ou à créer |

[Diapositives JMeter](../docs/Cours/QL-Slides-Chapitre-09-Tests-de-performance-avec-JMeter.pdf) · [Exercices Selenium et JMeter](../TP-03/e5557e91-f1b0-4dfd-8ef0-cd0c7a06be0e.pdf) · [Résultats Selenium et JMeter](../TP-03/report/TP-03_Qualite_Logicielle_Rabya_RAGHIB.pdf)

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
