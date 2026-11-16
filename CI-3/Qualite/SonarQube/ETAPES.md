# TP 8 — Captures à envoyer

Ouvrir **PowerShell** et exécuter :

```powershell
Set-Location 'D:\GitHub\Study\S9\Agiles\SonarQube'
```

Au premier lancement, coller le jeton fourni dans la saisie masquée, puis **Entrée**.
Après chaque analyse, attendre **Analyse terminee**, puis rafraîchir la page avec **Ctrl+R**.
Prendre les captures avec **Win+Maj+S**, en gardant le nom du projet et les valeurs lisibles.

## 1. Avant correction — `01-avant.png`

Exécuter :

```powershell
.\Executer-TP.ps1 -Etape Avant
```

Ouvrir [Summary > Overall Code](http://localhost:9000/summary/overall?id=ExempleGestionComptes).

**Capturer :** GestionComptes, version **1.0-avant**, **Maintainability : 25**, **Coverage : 61.4 %**, Security, Reliability et Security Hotspots.

## 2. Après correction — `02-corrections.png`

Exécuter :

```powershell
.\Executer-TP.ps1 -Etape Corrections
```

Ouvrir [Summary > Overall Code](http://localhost:9000/summary/overall?id=ExempleGestionComptes).

**Capturer :** version **2.0-corrections**, **Coverage : 73.4 %**, Security, Reliability et Maintainability à **0 issue**, **Security Hotspots : 0**.

## 3. Sonar way — `03-sonar-way.png`

Ouvrir [Quality gates > Sonar way](http://localhost:9000/quality_gates/show/Sonar%20way).

**Capturer :** le titre **Sonar way / Built-in** et les quatre conditions : **0 issue**, **tous les hotspots revus**, **Coverage ≥ 80 %**, **Duplicated Lines ≤ 3 %**.

## 4. Échec avec le seuil 4 — `05-echec.png`

1. Ouvrir [Quality gates > SchoolQualityGates](http://localhost:9000/quality_gates/show/SchoolQualityGates).
2. Ligne **Cyclomatic Complexity** → **crayon / Edit condition** → remplacer **50 par 4** → **Update Condition**.
3. Exécuter :

```powershell
.\Executer-TP.ps1 -Etape Corrections
```

4. Ouvrir [Summary > Overall Code](http://localhost:9000/summary/overall?id=ExempleGestionComptes).

**Capturer :** le nom du projet, **Failed**, **4 failed** et les quatre conditions échouées : **73.4 < 80**, **33 > 4**, **6 > 2**, **16 > 4**.

## 5. SchoolQualityGates — `04-school-gate.png`

1. Ouvrir [Quality gates > SchoolQualityGates](http://localhost:9000/quality_gates/show/SchoolQualityGates).
2. Ligne **Cyclomatic Complexity** → **crayon / Edit condition** → remplacer **4 par 50** → **Update Condition**.
3. Régler le zoom du navigateur à **75–80 %** si nécessaire.

**Capturer :** **SchoolQualityGates**, badge **Default**, **Conditions on Overall Code**, les **12 conditions**, dont **Cyclomatic Complexity > 50**.
Si nécessaire, envoyer deux captures : `04-school-gate-haut.png` et `04-school-gate-bas.png`.

## 6. Résultat final — `06-final.png`

Exécuter :

```powershell
.\Executer-TP.ps1 -Etape Final
```

Ouvrir [Summary > Overall Code](http://localhost:9000/summary/overall?id=ExempleGestionComptes).

**Capturer :** version **3.0-tests-complets**, **Coverage : 100 %**, les trois catégories à **0 issue**, **Failed**, **1 condition failed : 16 Conditions to Cover is greater than 4**.

## 7. Tests — `07-tests.png`

Dans le même terminal, exécuter :

```powershell
Clear-Host
.\Verifier-Resultats.ps1
```

**Capturer toute la sortie :** **ClientTest : 3**, **CompteTest : 10**, **TOTAL : 13**, **0 échec / erreur / ignoré**, **LINE : 63**, **BRANCH : 16**, **100 %**, **ANALYSIS SUCCESSFUL**, **BUILD SUCCESS**.

Ouvrir le rapport HTML en exécutant :

```powershell
Start-Process '.\samples\GestionComptesAvantCorrectionsCodeSmells\target\site\jacoco\index.html'
```

**Capturer sous `07-jacoco.png` :** le titre **GestionComptes** et le tableau complet, avec les deux couvertures à **100 %**, **63 lignes**, **16 branches** et **0 élément manqué**.

**Envoyer les captures dans ce chat avec leurs noms, dont les deux images de l'étape 7. Je les insérerai et recompilerai le rapport.**
