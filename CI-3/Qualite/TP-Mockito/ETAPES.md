# TP Mockito - Projet et compte rendu

**Résultat vérifié : 4 tests réussis, 0 échec, 0 erreur, 0 ignoré.**

## Ouvrir et exécuter

1. Dans IntelliJ, ouvrir `project/pom.xml` comme projet Maven.
2. Utiliser un JDK 17 ou supérieur.
3. Clic droit sur `src/test/java` > **Run All Tests** pour lancer les deux exercices.

Alternative PowerShell, depuis `TP-Mockito/project` :

```powershell
.\mvnw.cmd test
```

Le wrapper Maven et les dépendances sont configurés. La classe `Carre` n'est pas
créée : elle est remplacée par un mock de `IForme`, comme demandé.

## Fichiers

| Partie | Fichier sous `project/` |
|---|---|
| Exercice 1 : formes et calcul d'aire | `src/main/java/main/` |
| Exercice 1 : deux tests | `src/test/java/test/CalculatriceAireTest.java` |
| Exercice 2 : interface, calculatrice, additionneur concret | `src/main/java/mock2/` |
| Exercice 2 : mock puis objet concret | `src/test/java/mock2/CalculatriceTest.java` |

Le compte rendu est dans `report/TP_Mockito_Qualite_Logicielle_Rabya_RAGHIB.pdf`.
Il suit les numéros de l'énoncé et répond à la question sur le code modifié.
Les résultats vérifiés sont conservés dans `report/resultats-tests.txt`.

Le PDF est prêt pour ta vérification. Aucune soumission n'a été effectuée.
