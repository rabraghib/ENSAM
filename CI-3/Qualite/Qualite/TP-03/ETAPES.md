# TP 3 — Les quatre captures à envoyer

Ouvre PowerShell et place-toi dans le dossier du TP.

```powershell
cd D:\GitHub\Study\S9\Agiles\Qualite\TP-03
```

Pour chaque capture, appuie sur `Win` + `Maj` + `S`, sélectionne la zone indiquée, puis ouvre la notification pour enregistrer le PNG sous le nom donné.

## 1. Résultats Selenium — `a-selenium.png`

```powershell
Set-Alias grep Select-String
mvn -ntp -f project/pom.xml "-Dmaven.repo.local=../../tmp/tp03-tools/maven" test 2>&1 |
    grep 'Q[234] -|Tests run:|BUILD (SUCCESS|FAILURE)'
```

Attends `BUILD SUCCESS`.
Cadre les trois lignes `Q2`, `Q3` et `Q4`, puis le bilan `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0` et `BUILD SUCCESS`.
Agrandis le terminal ou réduis le zoom pour faire tenir le bloc dans la capture.

## 2. Plan JMeter — `b-plan.png`

```powershell
..\..\tmp\tp03-tools\apache-jmeter-5.6.3\bin\jmeter.bat -t project/jmeter/produits.jmx
```

Dans JMeter, déplie l’arbre de gauche jusqu’aux deux assertions sous `GET /api/produits`, puis clique sur **Utilisateurs**. Cadre les deux zones suivantes dans la même image.

- À gauche, le GET, **Code HTTP = 200**, **Durée ≤ 500 ms** et **Rapport de synthèse**.
- À droite, le nombre d’utilisateurs `${__P(utilisateurs,50)}`, la rampe `${__P(rampe,10)}` et les **10** itérations.

Ferme JMeter après la capture pour revenir à PowerShell.

## 3 et 4. Tableaux de bord JMeter

Ouvre les rapports HTML de référence. Ils contiennent les chiffres du compte rendu.

```powershell
ii project/jmeter/executions/reference/html-50/index.html
ii project/jmeter/executions/reference/html-200/index.html
```

Dans chaque rapport, descends jusqu’à **Statistics**. Cadre le titre, les en-têtes et la ligne `GET /api/produits`. Vérifie que la moyenne, la médiane, les percentiles 90, 95 et 99 et `Transactions/s` sont lisibles.

| Nom du PNG         | Ligne à capturer                       |
| ------------------ | -------------------------------------- |
| `b-jmeter-50.png`  | 500 échantillons et 0,00 % d’échecs    |
| `b-jmeter-200.png` | 2 000 échantillons et 87,75 % d’échecs |

Envoie les **quatre PNG dans ce chat** pour que je les ajoute au compte rendu.

## Bonus — Rejouer les tests sur Edge

Depuis le dossier du TP, ajoute l'option `-Dselenium.browser=edge` à la commande Maven pour rejouer les trois scénarios en mode sans fenêtre. La commande de l'étape 1 utilise Chrome.

```powershell
mvn -ntp -f project/pom.xml "-Dmaven.repo.local=../../tmp/tp03-tools/maven" "-Dselenium.browser=edge" test
```

## Relancer les essais JMeter

Pour refaire les mesures, démarre l’API dans un premier PowerShell avec Java 17 ou supérieur. Laisse cette fenêtre ouverte.

```powershell
cd D:\GitHub\Study\S9\Agiles\Qualite\TP-03
java --add-modules jdk.httpserver project/api/ProduitsApi.java
```

Dans un deuxième PowerShell, lance les deux profils.

```powershell
cd D:\GitHub\Study\S9\Agiles\Qualite\TP-03
.\project\jmeter\Executer-Charge.ps1 -JMeter ..\..\tmp\tp03-tools\apache-jmeter-5.6.3\bin\jmeter.bat
```

Le script affiche le chemin des deux nouveaux rapports HTML. Après les essais, arrête l’API avec `Ctrl` + `C` dans la première fenêtre. Si tu prends tes captures dans ces nouveaux rapports, joins aussi leur fichier `statistics.json` respectif pour que je mette à jour les chiffres du compte rendu.

Si le dossier temporaire a été supprimé, utilise le chemin de ton installation de JMeter à la place du chemin ci-dessus. Pour Selenium, `mvn -f project/pom.xml test` téléchargera les dépendances et cherchera un pilote compatible avec Chrome. [Télécharger Apache JMeter](https://jmeter.apache.org/download_jmeter.cgi)
