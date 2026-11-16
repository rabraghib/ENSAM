# TP 10 - Projet prêt

**89 tests exécutés, 0 échec, 0 erreur, 0 ignoré.**
La vraie classe `Duree.java` est intégrée sans modification.
Le compte rendu est rédigé dans `report/main.tex` et compilé dans `report/main.pdf`.

## Dans IntelliJ IDEA

1. **File > Open** : ouvrir `D:/GitHub/Study/S9/Agiles/TP-10/project/pom.xml`
   comme projet, dans une nouvelle fenêtre. Laisser Maven charger le projet.
2. Si demandé, choisir un **JDK 17 ou supérieur**. La vérification a utilisé le JDK 21.0.6 installé.
3. Ouvrir `src/test/java/DureeTest.java`, puis cliquer sur le triangle vert à côté de
   la classe et choisir **Run 'DureeTest'**.
4. Vérifier **89 tests passed**. C'est terminé : aucun code à ajouter.

Alternative PowerShell, depuis `TP-10/project` :

```powershell
.\mvnw.cmd test
```

Le wrapper Maven vient de `System-Design/Lab-01`. Maven 3.9.16 et JUnit 5.12.2
sont configurés ; aucune installation globale de Maven n'est nécessaire.

## Captures facultatives pour illustrer le compte rendu

Le sujet ne demande pas explicitement de captures. Le rapport contient déjà les
résultats réellement obtenus. Pour l'illustrer, deux captures suffisent :

| Nom dans `report/captures/` | Ce qu'il faut montrer |
|---|---|
| `junit-resultats.png` | Vue Run/JUnit : **89 tests passed**, les cinq groupes Q1 à Q5, Q5 développé avec ses cinq répétitions |
| `csv-donnees.png` | `duree_comparer_tests.csv` ouvert avec ses dix lignes, et son emplacement dans `src/test/resources` |

Pour la première capture, replier Q1 à Q4 pour éviter les 60 lignes de Q1.
Tu peux aussi joindre les images au chat : je les intégrerai et recompilerai le rapport.
Si tu les enregistres toi-même sous les noms ci-dessus, elles seront incluses à la prochaine compilation.

## Repères rapides

| Question | Fichier / annotation | Exécutions réussies |
|---|---|---:|
| Q1 | `DureeTest.java` : `@ValueSource`, secondes 0 à 59 | 60 |
| Q2 | `DureeTest.java` : `@CsvSource`, format `hh:mm:ss` | 8 |
| Q3 | `src/test/resources/duree_comparer_tests.csv` : `@CsvFileSource` | 9 |
| Q4 | `casEgalite()` : `@MethodSource`, objets égaux ou différents | 7 |
| Q5 | `@RepeatedTest(5)`, comparaison `<`, `>` et `=` | 5 |

Les preuves textuelles sont dans `report/resultats-tests.txt` et les rapports Maven
dans `project/target/surefire-reports`. Identité reprise du modèle : Rabyâ RAGHIB, IAGI - CI-3.
