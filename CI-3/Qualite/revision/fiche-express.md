# Qualité logicielle — Fiche express

[Fiche détaillée](fiche-revision.md) · [Qualité](#qualité-et-exigences) · [Code](#qualité-du-code) · [Cas de test](#conception-des-cas-de-test) · [JUnit 5](#tests-unitaires-avec-junit-5) · [Mockito](#doubles-de-test-avec-mockito) · [SonarQube](#couverture-et-porte-qualité) · [Selenium](#parcours-web-avec-selenium) · [JMeter](#performance-avec-jmeter)

## Écrit de 2 h

- [Classer une exigence ou interpréter une métrique](#qualité-et-exigences).
- [Concevoir les cas à partir d’une spécification ou du code](#conception-des-cas-de-test).
- [Écrire ou corriger un test JUnit 5](#tests-unitaires-avec-junit-5).
- [Isoler une dépendance et vérifier les appels avec Mockito](#doubles-de-test-avec-mockito).

## Qualité et exigences

### Situer une activité qualité

- **But de l’activité**
  - **Assurance qualité** — prévenir les défauts par le processus.
  - **Contrôle qualité** — détecter les écarts sur le produit.
- **Référence de l’évaluation**
  - **Vérification** — conformité à la spécification.
  - **Validation** — adéquation aux besoins réels.
- **Mode d’examen**
  - **Analyse statique** — examiner un artefact sans exécuter le logiciel.
  - **Test dynamique** — exécuter le logiciel et vérifier le résultat.

Un test dynamique qui compare un résultat à la spécification relève du contrôle qualité et de la vérification.

### Transformer un besoin en critère mesurable

Choisir une **caractéristique d’ISO/IEC 25010:2023** selon le besoin à évaluer.

| Caractéristique           | Repère                                                                 |
| ------------------------- | ---------------------------------------------------------------------- |
| Adéquation fonctionnelle  | Fonctions complètes, exactes et pertinentes                            |
| Efficacité de performance | Temps de réponse, ressources et capacité                               |
| Compatibilité             | Coexistence et interopérabilité                                        |
| Capacité d’interaction    | Facilité d’utilisation et accessibilité                                |
| Fiabilité                 | Disponibilité et récupération                                          |
| Sécurité                  | Protection des données et des accès                                    |
| Maintenabilité            | Modularité, réutilisabilité, analysabilité, modifiabilité, testabilité |
| Flexibilité               | Adaptation, installation, remplacement et mise à l’échelle             |
| Sûreté                    | Protection des personnes, des biens et de l’environnement              |

- **Exigence mesurable** — grandeur + seuil + conditions de mesure.
- **Application à la performance** — un seuil de durée devient un critère d’acceptation pour un [test de charge](#performance-avec-jmeter).

### Associer une phase de développement à son niveau de test

Préparer le test dès la phase correspondante du cycle en V.

| Phase                | Niveau de test |
| -------------------- | -------------- |
| Besoins              | Recette        |
| Spécification        | Système        |
| Conception générale  | Intégration    |
| Conception détaillée | Unitaire       |

## Qualité du code

### Appliquer les conventions de nommage Java

| Élément             | Nommage                     |
| ------------------- | --------------------------- |
| Classe              | `UpperCamelCase`            |
| Méthode ou variable | `lowerCamelCase`            |
| Constante           | `MAJUSCULES_AVEC_SOULIGNES` |
| Package             | Minuscules                  |
| Classe de test      | `NomClasseTesteeTest`       |

### Refactoriser en gardant le comportement

Écrire les tests de non-régression avant les modifications.

| Problème observé     | Refactoring                   |
| -------------------- | ----------------------------- |
| Méthode longue       | Extraire des méthodes nommées |
| Duplication          | Extraire le traitement commun |
| Nombre magique       | Nommer la constante           |
| Classe Dieu          | Répartir les responsabilités  |
| Branchement par type | Introduire du polymorphisme   |

### Interpréter les métriques de complexité

- **Complexité cyclomatique** — nombre de chemins indépendants.
  - **McCabe** — `V(G) = E − N + 2` avec `E` arcs et `N` nœuds.
  - **Décisions binaires** — `V(G) = nombre de décisions + 1`.
  - **Court-circuit** — compter les décisions élémentaires si elles figurent dans le graphe.
  - **Repère du cours** — ≤ 10 par méthode.
- **Complexité cognitive** — difficulté de lecture du flot.
  - **Repère du cours** — ≤ 15 par méthode.

## Conception des cas de test

### Relier l’erreur au résultat observé

Une **erreur** humaine peut introduire un **défaut** dans un artefact qui provoque une **défaillance** à l’exécution.

### Sélectionner les cas selon les sept principes

- **Interpréter une réussite**
  - Les tests révèlent la présence de défauts.
  - Des tests réussis peuvent laisser un besoin insatisfait.
- **Cibler l’effort**
  - L’exhaustivité est impossible.
  - Les défauts se concentrent souvent dans certains modules.
  - Les priorités dépendent du contexte.
- **Adapter les tests au fil du projet**
  - Tester tôt.
  - Renouveler les cas pour éviter le paradoxe du pesticide.

### Boîte noire — partir de la spécification

| Si la règle décrit…                        | Choisir…                                                      |
| ------------------------------------------ | ------------------------------------------------------------- |
| Des classes d’entrées valides ou invalides | Un représentant par partition d’équivalence                   |
| Des bornes                                 | La borne et ses deux voisins                                  |
| Des combinaisons de conditions             | Une règle par combinaison faisable dans une table de décision |
| Un comportement qui dépend de l’état       | État initial → événement → état attendu                       |

- **Bornes de `[0, 59]`** — `−1, 0, 1, 58, 59, 60`.

### Boîte blanche — partir du code

- **Instructions** — exécuter chaque instruction.
- **Branches** — couvrir les issues des décisions.
- **Conditions de `A && B`** — couvrir `A=false`, `A=true/B=false` et `A=true/B=true`.
  - Le premier cas ignore `B` par court-circuit.
- **Calcul de couverture** — `100 × éléments exécutés / éléments mesurables`.

## Tests unitaires avec JUnit 5

### Structurer un test unitaire

- **Arrange–Act–Assert (AAA)** — préparer → agir → vérifier.
- **Développement dirigé par les tests (TDD, *Test-Driven Development*)** — rouge → vert → refactoring.

| Critère F.I.R.S.T. | À vérifier                        |
| ------------------ | --------------------------------- |
| *Fast*             | Rapide                            |
| *Isolated*         | Indépendant                       |
| *Repeatable*       | Reproductible                     |
| *Self-validating*  | Verdict automatique               |
| *Thorough*         | Cas positifs, négatifs et limites |

### Préparer et nettoyer chaque exécution

- **Cycle** — `@BeforeAll` → (`@BeforeEach` → test → `@AfterEach`) → `@AfterAll`.
- **Méthodes `*All`** — statiques par défaut.

### Choisir l’assertion selon le résultat attendu

| Attendu                 | Assertion                                 |
| ----------------------- | ----------------------------------------- |
| Valeur                  | `assertEquals(attendu, obtenu)`           |
| Flottant avec tolérance | `assertEquals(attendu, obtenu, delta)`    |
| Même référence          | `assertSame`                              |
| Exception               | `assertThrows(Type.class, () -> appel())` |

### Paramétrer les cas de `Duree`

Avec `@ParameterizedTest`, la forme des données détermine la source d’arguments.

| Comportement                      | Attendu ou données                                                  | Source                                          |
| --------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------- |
| Accepter les secondes valides     | Un entier par cas pour les 60 valeurs                               | `@ValueSource`                                  |
| Formater la durée                 | Heures, minutes, secondes et résultat `hh:mm:ss`                    | `@CsvSource`                                    |
| Comparer deux durées              | Lignes dans un fichier de ressources avec résultat `−1`, `0` ou `1` | `@CsvFileSource`                                |
| Vérifier l’égalité de deux durées | Deux objets à comparer sur les trois champs                         | `@MethodSource` avec `static Stream<Arguments>` |

- **Contrat des entrées**
  - Heures ≥ 0.
  - Minutes et secondes de 0 à 59.
  - Valeur invalide → `IllegalArgumentException`.
- **Ordre de comparaison** — première différence dans l’ordre heures → minutes → secondes.
- **Répétition du même scénario** — utiliser `@RepeatedTest(n)` pour rejouer la comparaison.
- **Report** — `59 → 0` avec incrément de l’unité supérieure.
- **Couverture dans IntelliJ** — *Run with Coverage* pour viser un résultat proche de 100 % sur cet exercice.

## Doubles de test avec Mockito

Garder la classe testée réelle et substituer uniquement la dépendance à isoler.

### Choisir le double selon son rôle

| Double | Rôle                                                        |
| ------ | ----------------------------------------------------------- |
| Dummy  | Argument inutilisé                                          |
| Stub   | Réponse prédéfinie                                          |
| Fake   | Implémentation simplifiée                                   |
| Spy    | Objet réel dont les appels sont observés                    |
| Mock   | Programmation des réponses et vérification des interactions |

### Relier Mockito aux étapes AAA

1. **Arrange**
   - Créer le double avec `mock(Interface.class)`.
   - L’injecter dans la classe testée.
   - Programmer une réponse avec `when(appel).thenReturn(x)`.
   - Pour faire échouer une méthode `void`, utiliser `doThrow(ex).when(mock).methode()`.
2. **Act**
   - Appeler la méthode de la classe testée.
3. **Assert**
   - Vérifier le résultat attendu avec une assertion JUnit.
   - Vérifier une interaction avec `verify(mock, times(n))` ou `never()`.
   - Pour contrôler l’argument transmis, appeler `captor.capture()` dans `verify`.
   - Lire ensuite l’argument avec `captor.getValue()`.

- **Règle des matchers** — si un argument utilise un matcher, chacun des arguments doit en utiliser un.

### Distinguer résultat et interaction

| Cas      | Réponse simulée            | Assertion sur le résultat       | Interaction              |
| -------- | -------------------------- | ------------------------------- | ------------------------ |
| Carré    | `aire()` renvoie `4.0`     | Total des aires avec un `delta` | Un appel à `aire()`      |
| Addition | `add(10, 20)` renvoie `30` | Somme égale à `30`              | Un appel à `add(10, 20)` |

Avec le vrai service `new additionneur()`, garder l’assertion sur la somme.

## Couverture et porte qualité

### Produire la mesure avec Maven et JaCoCo

| Élément            | Rôle                                                    |
| ------------------ | ------------------------------------------------------- |
| `mvn test`         | Lancer les tests                                        |
| `mvn clean verify` | Nettoyer puis exécuter le cycle jusqu’à la vérification |
| Rapport HTML       | Lire la couverture dans `target/site/jacoco/index.html` |
| Rapport XML        | Alimenter l’analyse SonarQube                           |

### Passer de la mesure au verdict SonarQube

- **Profil qualité** — règles actives par langage.
- **Quality Gate** — verdict selon les seuils configurés.

| *Sonar way* sur le nouveau code | Condition  |
| ------------------------------- | ---------- |
| Nouveaux problèmes              | 0          |
| Points chauds de sécurité       | Tous revus |
| Couverture                      | ≥ 80 %     |
| Duplication                     | ≤ 3 %      |

- **`SchoolQualityGates`** — porte personnalisée sur le code global.
  - **Couverture** — seuil ≥ 80 %, atteint avec 100 %.
  - **Complexité cyclomatique** — plafond relevé de 4 à 50.
  - **Cause de l’échec final** — 16 conditions à couvrir pour un plafond de 4.

## Parcours web avec Selenium

### Exécuter un parcours de façon fiable

1. Localiser l’élément avec un sélecteur stable selon l’ordre `id` → `name` → CSS → XPath.
2. Attendre la condition utile avec `WebDriverWait` avant l’action ou après une redirection.
3. Vérifier l’URL et le bandeau attendu.
4. Terminer la session avec `quit()` après chaque test.

- **Page Object** — regrouper les sélecteurs et actions dans la classe de page.
- **Intégration continue** — exécuter sans fenêtre avec `--headless=new`.

### Vérifier le parcours de connexion

| Scénario            | URL attendue | Bandeau `flash` |
| ------------------- | ------------ | --------------- |
| Connexion réussie   | `/secure`    | Succès          |
| Mot de passe erroné | `/login`     | Erreur          |
| Déconnexion         | `/login`     | Confirmation    |

## Performance avec JMeter

### Choisir le profil selon l’objectif

| Type de test | Charge                 |
| ------------ | ---------------------- |
| Charge       | Nominale               |
| Stress       | Au-delà de la capacité |
| Endurance    | Prolongée              |
| Pic          | Montée brutale         |
| Scalabilité  | Montée par paliers     |

### Traduire le profil en plan de test

1. Régler les utilisateurs, la rampe et les itérations dans le *Thread Group*.
2. Définir la requête dans le *sampler*.
3. Fixer le verdict de chaque requête avec les assertions.
4. Collecter les mesures avec le *listener*.

```text
jmeter -n -t plan.jmx -l res.jtl -e -o rapport
```

### Lire les résultats de charge

| Indicateur       | Définition                                   |
| ---------------- | -------------------------------------------- |
| Latence          | Délai jusqu’au premier octet                 |
| Temps de réponse | Délai jusqu’au dernier octet                 |
| P95              | Seuil que respectent environ 95 % des durées |
| Débit            | Requêtes par seconde                         |
| Taux d’erreur    | `100 × échecs / échantillons`                |

- **Application à l’API locale**
  - **Profils** — 50 utilisateurs en 10 s ou 200 utilisateurs en 2 s.
  - **Volume** — 10 itérations par utilisateur.
  - **Statut attendu** — HTTP 200.
  - **Durée admissible** — ≤ 500 ms.
  - **Capacité théorique** — `10 / 0,050 ≈ 200 requêtes/s`.
- **Saturation** — une hausse du débit peut s’accompagner d’une hausse du P95 et du taux d’échec.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
