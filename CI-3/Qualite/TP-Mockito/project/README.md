# TP Mockito

Java 17+, JUnit Jupiter 5.12.2, Mockito 5.20.0 et Maven Wrapper 3.9.16.

Exécution Windows : `./mvnw.cmd test`.

Les quatre tests couvrent les deux exercices : formes concrètes, carré simulé,
addition simulée et addition concrète. Mockito est chargé comme agent Java par
Maven Surefire pour éviter l'attachement dynamique sur les JDK récents.

La suite utilise les packages `main`, `test` et `mock2` de l'énoncé.
La classe `additionneur` conserve le nom demandé dans le TP.
