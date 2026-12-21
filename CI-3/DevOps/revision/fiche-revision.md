# DevOps · Fiche de révision

## Repères du sujet blanc · 2 h sans documents

- **60 points · GitHub Actions** — prévoir les déclenchements et les affichages, corriger puis écrire du YAML (YAML Ain’t Markup Language).
- **10 points · Git et versions** — simuler un correctif urgent et calculer la prochaine version.
- **30 points · outils** — Jenkins, Kubernetes et Terraform valent chacun 8 points, le choix des outils en vaut 6.
- Le barème sert de repère pour l’entraînement sur les cours C01 à C07 et les travaux pratiques (TP) 01 à 09.

**Sujet blanc · Repères et solutions proposées pour les 13 exercices**

## GitHub Actions · Ex. 1–7 du blanc

### Ex. 1 · Event filters

**Règles de ci-api** — Un événement suffit, mais tous ses filtres doivent passer.

| Événement                                             | Run ? | Filtre décisif                                      |
| ----------------------------------------------------- | ----- | --------------------------------------------------- |
| push main · README.md                                 | Non   | Hors `src/**`                                       |
| push main · src/cart.py                               | Oui   | Branche et chemin admis                             |
| push release/2.1 · src/api/routes.py                  | Oui   | `release/**` accepte le suffixe                     |
| push main · src/legacy/old_prices.py                  | Non   | Exclusion après inclusion                           |
| Pull request (PR) ouverte vers main · docs uniquement | Oui   | Pas de filtre paths sur cet événement               |
| Nouveau commit sur feature/promo avec PR ouverte      | Non   | Branche push exclue et synchronize absent des types |

- **Tag** — `push: {tags: ['v*']}` pour une version comme v2.1.
- **Manual run** — `workflow_dispatch` avec input `dry_run` de type boolean et default true.
- **Schedule** — `'0 8 * * 1-5'` correspond à 08h00 du lundi au vendredi en temps universel par défaut.
- **Chaînage**
  - `workflow_call` → appel explicite d’un workflow réutilisable.
  - `workflow_run` → réaction à l’exécution d’un autre workflow.
  - `completed` → vérifier aussi que la conclusion est `success`.

#### Ex. 1.2 · Tag ou lancement manuel

```yaml
name: release-notes
on:
  push:
    tags: ["v*"]
  workflow_dispatch:
    inputs:
      dry_run:
        type: boolean
        default: true
```

### Ex. 2 · Job outputs

```text
prepare → test ─┐
lint ───────────┴→ deploy
```

| Lecture          | Affichage initial              | Pourquoi                                |
| ---------------- | ------------------------------ | --------------------------------------- |
| prepare, étape 2 | tag=rc1                        | GITHUB_ENV transmis à la suite du job   |
| test, étape 1    | Tests de shop en version 2.4.0 | APP globale et output de prepare        |
| test, étape 2    | tag=                           | Aucun transfert de BUILD_TAG            |
| deploy           | Déploiement de                 | prepare absent des dépendances directes |

- **Transmettre le tag** — Écrire `tag=rc1` dans `$GITHUB_OUTPUT` puis exposer `steps.calc.outputs.tag` sous `jobs.prepare.outputs.tag`.
- **Lire dans test** — `needs.prepare.outputs.tag`.
- **Corriger deploy** — `needs: [prepare, test, lint]`.

### Ex. 3–4 · Debug YAML

| Symptôme                    | Correction                                                 |
| --------------------------- | ---------------------------------------------------------- |
| Job build sans machine      | Ajouter `runs-on: ubuntu-latest`                           |
| `steps.version` introuvable | Ajouter `id: version` à l’étape de calcul                  |
| Deux écritures avec `>`     | Utiliser `>>` pour conserver les deux valeurs              |
| Output absent du job        | `outputs: {number: "${{ steps.version.outputs.number }}"}` |
| Comparaison avec `=`        | `if: github.event_name == 'push'`                          |

- **Ex. 4 · Déclenchement et sélection**
  - A → `workflow_dispatch` · B → `choice` · C → `actions/checkout@v4`.
  - D → `test` · E → `inputs.target == 'staging'` · F → `inputs.version`.
- **Ex. 4 · Production**
  - G → `secrets.PROD_API_KEY` · H → `failure()`.
  - I → `always()` · J → `runner.os`.

### Ex. 5 · Matrix

| Runner  | Versions finales               |
| ------- | ------------------------------ |
| Ubuntu  | 3.10, 3.11, 3.12 expérimentale |
| Windows | 3.10, 3.11                     |
| macOS   | 3.11                           |

- **Calcul** — 3 × 2 − 1 exclusion + 1 ajout = 6 jobs.
- **Ordre** — `include` peut réintroduire Ubuntu 3.12 après `exclude`.
- **Parallélisme** — `max-parallel: 2` autorise deux variantes simultanées.
- **Échecs**
  - `fail-fast: false` laisse les autres terminer.
  - `continue-on-error` permet de tolérer un échec ciblé.
  - `experimental: true` seul reste une donnée de la matrice.

### Ex. 6–7 · Workflow design

- **Déclenchement** — Push sur toute branche ou PR vers main, avec changement dans app/ ou tests/.
- **Graphe** — Lint, tests Python 3.10 et 3.11 et calcul de version indépendants → docker-build après succès de tous.
- **Gate** — Build uniquement sur push main ou release/\*.
- **Cleanup** — `if: always()` sur la dernière étape du job lancé.
- **Protection** — Environment production avec required reviewers.
- **Dépendances** — Auditer l’action tierce et fixer son commit complet.
- **Réutilisation** — Composite action pour plusieurs étapes, reusable workflow pour plusieurs jobs.

#### Ex. 6 · Solution à réécrire sur papier

```yaml
name: ci-FireStore
on:
  push:
    branches: ["**"]
    paths: ["app/**", "tests/**"]
  pull_request:
    branches: [main]
    paths: ["app/**", "tests/**"]
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python -m pip install flake8
      - run: flake8 app
  test:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        python: ["3.10", "3.11"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
      - run: python -m pip install -r requirements.txt pytest
      - run: pytest
  version:
    runs-on: ubuntu-latest
    outputs:
      number: ${{ steps.calc.outputs.v }}
    steps:
      - id: calc
        run: echo "v=1.$GITHUB_RUN_NUMBER" >> "$GITHUB_OUTPUT"
  docker-build:
    needs: [lint, test, version]
    if: >-
      github.event_name == 'push' &&
      (github.ref == 'refs/heads/main' ||
       startsWith(github.ref, 'refs/heads/release/'))
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: docker build -t firestore-api:${{ needs.version.outputs.number }} .
      - if: always()
        run: docker image prune -f
```

- Le modèle suppose un fichier requirements.txt et un Dockerfile à la racine.
- Le sujet écrit FireStore-api, mais Docker exige un nom de dépôt en minuscules.
- Le nettoyage appartient au job docker-build et ne s’exécute pas si ce job est ignoré.

### Expressions et scope

- **Step** — run lance une commande et uses appelle une action avec with.
- **Job** — Sur runner hébergé standard, refaire le checkout dans chaque job qui lit le dépôt.
- **Priorité env** — step > job > workflow.
- **Conditions** — success() implicite, failure() après erreur, always() pour le nettoyage.
- **Paramètres** — inputs conserve les booléens, github.event.inputs donne des chaînes.
- **Exemple** — startsWith(github.ref, 'refs/heads/release/') teste une branche de release.

### Contexts · Choisir la bonne syntaxe

| Besoin                            | Expression ou fichier                                  |
| --------------------------------- | ------------------------------------------------------ |
| Dépôt, événement, référence       | `github.repository`, `github.event_name`, `github.ref` |
| Source et cible d’une PR          | `github.head_ref`, `github.base_ref`                   |
| Variable de configuration         | `vars.NAME`                                            |
| Valeur du shell Bash              | `$NAME`                                                |
| Input booléen                     | `inputs.dry_run`                                       |
| Échec avant ou après tolérance    | `steps.x.outcome` puis `steps.x.conclusion`            |
| Dépendance annulée ou ignorée     | `needs.build.result`                                   |
| Convertir un output texte         | `fromJSON(steps.x.outputs.count)`                      |
| Clé de cache basée sur un fichier | `hashFiles('**/requirements.txt')`                     |
| Annulation                        | `cancelled()`                                          |

- **Cache** — Réutiliser les dépendances entre runs via une clé.
- **Artifact** — Conserver un résultat précis comme un rapport de tests.
- **Secret** — Injecter via env sans afficher la valeur dans les logs.

## Git et outils · Ex. 8–13 du blanc

### Ex. 8–9 · Release et hotfix

- **SemVer** — Depuis 1.4.2, `feat(search)!` donne 2.0.0.
  - Sans rupture, `feat(cart)` donne 1.5.0 malgré le fix.
  - Ordre → 0.9.9 < 1.0.0-alpha.1 < 1.0.0-beta.2 < 1.0.0-beta.11 < 1.0.0-rc.1 < 1.0.0.
  - Exemple → `feat(api)!: change response schema`.

```sh
git stash push -u -m "promo en cours"
git switch main
git switch -c hotfix-tva
# Modifier le fichier de calcul de TVA
git add -u
git commit -m "fix(cart): correct VAT rounding"
git switch main
git merge hotfix-tva
git switch ajout-promo
git stash pop
```

- **Untracked** — Sans `-u`, promo_rules.md reste dans le dossier.
- **Fast-forward** — main est ancêtre du hotfix, seul le pointeur avance par défaut.
- **Restauration** — apply garde l’entrée, pop la retire après succès.

### Ex. 10–13 · Diagnostic rapide

| Situation                              | Réponse à justifier                                                            |
| -------------------------------------- | ------------------------------------------------------------------------------ |
| pytest échoue après Lint               | Test échoue, Build sauté, post always et failure                               |
| Tout passe                             | Lint → Test → Build → post always                                              |
| Jenkins vers Actions                   | Jenkinsfile → workflow, agent → runner, plugin → action, credentials → secrets |
| Pod supprimé sur trois                 | Le ReplicaSet crée un remplaçant pour revenir à trois                          |
| Service inaccessible                   | Comparer selector et labels, puis port 80 → targetPort 8000 et readiness       |
| Nouvelle image 1.1                     | Rolling update via nouveau ReplicaSet et retrait progressif de l’ancien        |
| DB_HOST / DB_PASSWORD                  | ConfigMap / Secret                                                             |
| Port Terraform modifié                 | plan affiche le diff, apply modifie ou remplace selon le provider              |
| Tests de PR sans serveur à gérer       | GitHub Actions avec runner hébergé                                             |
| Cinq réplicas et redémarrage           | Kubernetes                                                                     |
| Serveurs internes et plugins existants | Jenkins                                                                        |

### Ex. 13.2 · Classer une action

| Action                                          | Catégorie du blanc                          |
| ----------------------------------------------- | ------------------------------------------- |
| pytest à chaque push                            | Intégration continue                        |
| Mise en production automatique après validation | Déploiement continu dans les choix du sujet |
| terraform apply                                 | Infrastructure as Code                      |
| kubectl scale                                   | Orchestration                               |

### Cycle DevOps · Reconnaître l’étape

- **Continuous Integration** — Intégrer, compiler, analyser et tester chaque changement.
- **Continuous Delivery** — Version prête à livrer, validation humaine possible avant production.
- **Continuous Deployment** — Production automatique après les contrôles.
- **OpenShift** — Route → Service → Pod FastAPI.
- **Terraform** — Décrire l’état cible des ressources puis comparer avec le state et le réel.
- **Ansible** — Inventory des hôtes → playbook → tâches ordonnées utilisant des modules idempotents.

## 1. Du code à la production · C01

### Modèles de développement et cycle DevOps

- **Cascade** — phases successives, validation tardive et changements coûteux.
- **Agile** — itérations courtes et retours fréquents du client, avec un risque de cloisonnement entre développement et exploitation.
- **DevOps** — les équipes partagent la responsabilité du logiciel en production et automatisent les contrôles pour obtenir un retour rapide.
- **Cycle** — planifier → coder → construire → tester → intégrer → déployer → exploiter → surveiller → ajuster le plan.
- **Étapes de livraison**
  - Le **build** produit un livrable ou vérifie que le projet se construit.
  - Les tests vérifient le comportement.
  - La surveillance suit les erreurs, la disponibilité et les temps de réponse.

### Différences entre intégration, livraison et déploiement

| Pratique                                        | Critère de reconnaissance                                                                                       |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Intégration continue (CI)                       | Petits changements fréquents dans un dépôt partagé, build et tests automatiques, résultat communiqué rapidement |
| Livraison continue (CD, Continuous Delivery)    | Version validée, prête à livrer en préproduction, feu vert humain pour la production                            |
| Déploiement continu (CD, Continuous Deployment) | Après les contrôles, passage en production automatique                                                          |
| Artefact                                        | Résultat conservé d’une exécution, par exemple un paquet, une image ou un rapport                               |

## 2. Git · C02–C03 et TP 01–03

### Lire les états

- **Local** — une seule machine conserve les versions.
- **Centralisé** — les opérations de versionnement dépendent du serveur.
- **Distribué** — Git permet de committer hors ligne dans un clone complet.

#### Commandes de gestion des fichiers

| Besoin                                | Commande ou résultat                                                                                                                                         |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Identifier la configuration effective | `git config --list --show-origin` indique les fichiers sources. Priorité locale au dépôt > globale utilisateur > système                                     |
| Préparer les prochains dépôts         | `git config --global init.defaultBranch main` puis définir `user.name` et `user.email` pour identifier l’auteur des commits                                  |
| Créer ou récupérer                    | `git init` initialise ici, `git clone URL dossier` récupère le dépôt et configure généralement `origin`                                                      |
| Lire le graphe                        | `git log --oneline --graph --decorate --all`, raccourci possible avec `git config --global alias.lg "log --oneline --graph --decorate --all"`                |
| Inspecter                             | `git status -sb` affiche branche et états. Dans les deux colonnes ordinaires, gauche = index, droite = travail, `??` = untracked                             |
| Comparer                              | `git diff` compare travail et index, `git diff --staged` compare index et dernier commit                                                                     |
| Enregistrer                           | `git add fichier` copie la version courante dans l’index. `git commit -m "fix: corriger le tri"` enregistre l’index localement                               |
| Désindexer                            | `git restore --staged fichier` conserve les modifications de travail. `git restore fichier` écrase les modifications non indexées avec la version de l’index |

- **Exemple** — modifier A, faire `git add A`, modifier encore A donne `MM`.
  - Un commit simple enregistre la première édition et laisse la seconde dans le répertoire de travail.

#### Exclusions et accès au dépôt

- `.gitignore` agit sur les fichiers non suivis.
  - Pour retirer un fichier déjà suivi de l’index en conservant sa copie locale, utiliser `git rm --cached fichier` puis committer.
- Avec Secure Shell (SSH), générer la paire avec `ssh-keygen -t ed25519`, déposer uniquement le fichier `.pub` sur GitHub et tester avec `ssh -T git@github.com`.
- **Authentification et identité**
  - En HTTPS, l’authentification peut utiliser un jeton.
  - L’identité des commits et le droit de pousser sont deux réglages distincts.

### Branches et synchronisation

- **Références Git**
  - Une branche pointe vers un commit.
  - `HEAD` désigne normalement la branche active, ou directement un commit en mode détaché.
- **Commandes de branches**
  - `git branch sujet` crée le pointeur seul.
  - `git switch -c sujet` crée et active la branche.
  - `git branch -avv` montre aussi les références distantes et les suivis.
- **Synchronisation avec le dépôt distant**
  - `git push -u origin sujet` publie et définit le suivi.
  - `git fetch origin` actualise `origin/sujet` sans intégrer les changements.
  - `git switch --track origin/sujet` crée la branche locale de suivi.
  - `git pull --rebase` récupère puis rejoue les commits locaux, `git pull --no-rebase` récupère puis fusionne.
- Si le push est rejeté après le travail d’un collègue, récupérer, intégrer, résoudre les conflits et retester avant de pousser.

#### Types d’intégration de branches

| Situation                                     | Effet de la commande                                                                                                                       |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Sur `main`, son sommet est ancêtre de `sujet` | `git merge sujet` avance le pointeur par défaut, sans commit supplémentaire (fast-forward)                                                 |
| Les deux branches ont avancé                  | Fusion à trois à partir de l’ancêtre commun et des deux sommets, avec un commit à deux parents                                             |
| Garder une trace de la branche                | `git merge --no-ff sujet` force un commit de fusion même si une avance rapide est possible                                                 |
| Refuser une divergence                        | `git merge --ff-only sujet` échoue si un commit de fusion serait nécessaire                                                                |
| Regrouper le travail                          | `git merge --squash sujet` prépare le résultat dans l’index, puis `git commit` crée un commit à un parent                                  |
| Linéariser avant publication                  | Sur `sujet`, `git rebase main` rejoue ses commits propres sur `main` et change leurs identifiants. Éviter de réécrire les commits partagés |

#### Résolution des incidents

- **Conflit**
  - Examiner `git status`, choisir le contenu final et retirer les marqueurs.
  - Indexer avec `git add fichier`.
  - Continuer avec `git merge --continue` ou `git rebase --continue`.
- **Annulation** — `git merge --abort` ou `git rebase --abort` selon le cas.
- **Suppression** — depuis une autre branche, `git branch -d sujet` vérifie l’intégration de l’historique.
  - Après squash, le contenu peut être présent sans les commits d’origine.
- **Récupération après suppression forcée**
  - Retrouver le sommet dans `git reflog` et vérifier avec `git show SHA`.
  - Recréer la branche avec `git branch secours SHA` tant que le commit existe.

### Choisir un modèle

| Git Flow    | Départ    | Fin                                                                             |
| ----------- | --------- | ------------------------------------------------------------------------------- |
| `feature/*` | `develop` | Intégration dans `develop`                                                      |
| `release/*` | `develop` | Stabilisation, fusion dans `main`, tag et report des corrections dans `develop` |
| `hotfix/*`  | `main`    | Correction urgente, livraison taguée sur `main` et report dans `develop`        |

#### Cycle de vie des branches

- `git flow init` configure les branches.
  - Exemple avec `git flow feature start panier` puis `git flow feature finish panier`.
- **Publication avec Git Flow**
  - `git flow feature publish panier` permet de partager la branche.
  - Après une release locale, publier les branches et les tags avec `git push origin main develop --tags`.
- **GitHub Flow** convient aux livraisons fréquentes sur une branche principale déployable.
  - Créer une branche courte, committer, pousser, ouvrir une pull request (PR), faire relire et tester, fusionner puis supprimer la branche.
- Git Flow sépare mieux la stabilisation d’une version du développement suivant, au prix de fusions supplémentaires.

## 3. Conventional Commits et versionnement sémantique · C04

- `type(portée)!: description`, puis corps et pied de message facultatifs.
  - La portée est facultative et `!` signale une rupture du contrat public.

### Effet d’un commit sur la version

| Changement depuis 2.4.7                   | Exemple                                                             | Version |
| ----------------------------------------- | ------------------------------------------------------------------- | ------- |
| Correction compatible                     | `fix(auth): renouveler le jeton expiré`                             | 2.4.8   |
| Ajout compatible ou dépréciation publique | `feat(export): proposer le format CSV`                              | 2.5.0   |
| Rupture de compatibilité                  | `feat(api)!: supprimer le champ nom` ou pied `BREAKING CHANGE: ...` | 3.0.0   |

### Priorité et ordre des versions

- En Semantic Versioning (SemVer), retenir **le plus fort impact du lot** et remettre à zéro les composantes inférieures.
  - Une version publiée reste immuable.
- **Historique des changements**
  - `docs`, `test`, `refactor`, `chore` et `ci` décrivent l’intention sans hausse imposée à eux seuls.
  - `git-changelog` peut produire `CHANGELOG.md` à partir des messages et tags.
- **Versions initiales**
  - `0.y.z` indique le développement initial.
  - `1.0.0` définit la première interface publique stable.
- Comparer d’abord majeur, mineur, correctif, puis les identifiants de préversion de gauche à droite.
  - Les nombres se comparent numériquement et précèdent le texte, comparé lexicalement.
- À préfixe égal, la préversion la plus courte précède la plus longue.
  - Exemple `2.1.0-beta < 2.1.0-beta.3 < 2.1.0-beta.12 < 2.1.0-rc.1 < 2.1.0`.
- Les métadonnées `+build.8` ne changent pas la priorité.

## 4. GitHub Actions · C05–C07 et TP 04–08

### Déterminer si une exécution démarre

Dans `.github/workflows/*.yml`, `name` nomme le workflow, `on` sélectionne les événements et `jobs` décrit le travail.

1. Choisir le bloc correspondant à l’événement.
   - Les événements sont des alternatives.
2. Vérifier le type d’activité, puis la branche ou le tag concerné.
3. Si un filtre de chemins existe, vérifier les fichiers modifiés.
   - Branche et chemins doivent tous deux convenir.
4. Une fois le workflow déclenché, examiner séparément `needs` et `if` pour chaque job.

#### Événements et branches concernées

| Événement             | Lecture                                                                                                                                             |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `push`                | `branches` vise la branche poussée, `tags: ['v*']` vise les tags. Définir seulement les branches écarte les tags et inversement                     |
| `pull_request`        | `branches` vise la cible. Par défaut, `opened`, `synchronize` et `reopened`. Une liste `types` remplace ces valeurs                                 |
| `workflow_dispatch`   | Lancement manuel avec paramètres. Le workflow doit être présent sur la branche par défaut                                                           |
| `schedule`            | `cron: '15 6 * * 1-5'` lance à 06 h 15 du lundi au vendredi en temps universel par défaut. Ordre minute, heure, jour du mois, mois, jour de semaine |
| `issues` et `release` | Filtrer par exemple avec `types: [labeled]` ou `types: [published]`                                                                                 |
| `repository_dispatch` | Événement externe envoyé via l’interface de programmation (API) GitHub                                                                              |
| `workflow_run`        | Réagir à un autre workflow. `completed` inclut les échecs, donc contrôler `github.event.workflow_run.conclusion == 'success'`                       |
| `workflow_call`       | Déclarer un workflow réutilisable appelé au niveau d’un job                                                                                         |

#### Règles des motifs de filtrage

- **Motifs de branche**
  - `*` ne traverse pas `/`, `**` le traverse.
  - `'feature/**'` accepte `feature/web/menu`.
- `paths: ['src/**', '!src/docs/**']` exige au moins un chemin retenu.
  - L’ordre compte, une inclusion ultérieure peut réintégrer un chemin.
- Avec `paths-ignore`, le workflow est ignoré si **tous** les chemins sont ignorés.
  - Les chemins ne sont pas évalués lors d’un push de tag.
- Ne pas combiner `branches` et `branches-ignore` dans le même événement.
  - Même règle pour `paths` et `tags` avec leur variante `-ignore`.

### Suivre les jobs et les valeurs

- **Environnements d’exécution**
  - Chaque job ordinaire indique un runner avec `runs-on`.
  - GitHub héberge des machines éphémères, alors qu’un runner `self-hosted` est géré par l’équipe.
- **Dépendances entre jobs**
  - Les jobs indépendants peuvent partir en parallèle.
  - `needs: [lint, test]` attend les deux succès par défaut.
  - Un échec ou un job sauté peut bloquer la suite.
- **Isolation des étapes**
  - Les steps d’un job se suivent sur la même machine et partagent les fichiers.
  - Chaque `run` ouvre un nouveau processus shell.
- **Définition des étapes**
  - `run` exécute une commande, `uses` appelle une action, `with` lui fournit les paramètres.
    - Une step utilise soit `run` soit `uses`.
  - `id` fournit la clé de référence d’une step, `name` son libellé.
  - `actions/checkout` récupère les fichiers du dépôt dans chaque job qui en a besoin.

#### Portée et transmission des données

| Valeur cherchée                                  | Syntaxe ou mécanisme                                                                                                                                                     |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Événement, dépôt, auteur, numéro du run          | `github.event_name`, `github.repository`, `github.actor`, `github.run_number`                                                                                            |
| Référence complète, courte, commit               | `github.ref`, `github.ref_name`, `github.sha`. Pour un push sur main, la référence complète est `refs/heads/main`                                                        |
| Source et cible d’une PR                         | `github.head_ref` et `github.base_ref`. `github.ref` peut être `refs/pull/42/merge`                                                                                      |
| Variable statique                                | `env` au niveau workflow, job ou step. La portée la plus proche gagne. `${{ env.APP }}` dans une expression, `$APP` en Bash, `$env:APP` en PowerShell                    |
| Valeur calculée pour les prochaines steps du job | `echo "APP=api" >> "$GITHUB_ENV"` en Bash. La step qui écrit conserve son environnement initial                                                                          |
| Valeur nommée d’une step                         | `echo "v=42" >> "$GITHUB_OUTPUT"` puis `${{ steps.calc.outputs.v }}` si `id: calc`                                                                                       |
| Valeur entre jobs                                | Exposer la sortie dans `jobs.build.outputs`, ajouter `needs: build` au consommateur et lire `${{ needs.build.outputs.version }}`. Une dépendance indirecte ne suffit pas |
| Fichier entre jobs                               | `actions/upload-artifact` avec `name` et `path` puis `actions/download-artifact` avec le même nom dans le job dépendant                                                  |
| Configuration et secrets                         | `${{ vars.REGION }}` pour la configuration, `${{ secrets.TOKEN }}` pour un jeton. Portées organisation, dépôt ou environnement                                           |

### Exemple complet · vérifier une bibliothèque puis publier son rapport

- Le dépôt de cet exemple contient `requirements-dev.txt` avec Ruff et pytest.
  - La vérification statique et les tests s’exécutent indépendamment.
  - Seul un push validé sur `main` produit un rapport archivé.

```yaml
name: Verification
on:
  push:
    branches: [main, "feature/**"]
    paths: ["src/**", "tests/**", "requirements-dev.txt"]
  pull_request:
    branches: [main]
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: pip install -r requirements-dev.txt
      - run: ruff check .
  test:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        python: ["3.11", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
      - run: pip install -r requirements-dev.txt
      - run: pytest
  identify:
    runs-on: ubuntu-latest
    outputs:
      label: ${{ steps.meta.outputs.ref }}
    steps:
      - id: meta
        run: echo "ref=run-$GITHUB_RUN_NUMBER" >> "$GITHUB_OUTPUT"
  report:
    needs: [lint, test, identify]
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - run: echo "${{ needs.identify.outputs.label }}" > bilan.txt
      - uses: actions/upload-artifact@v4
        with:
          name: bilan
          path: bilan.txt
```

- **Lecture** — quatre instances peuvent démarrer immédiatement (lint, deux tests, identify).
  - Une PR vers `main` qui modifie uniquement le README lance ces contrôles, car `paths` appartient ici à `push`.
  - Le job `report` est alors sauté.

### Inputs, expressions et protections

```yaml
on:
  workflow_dispatch:
    inputs:
      cible:
        description: Destination
        type: choice
        options: [recette, production]
        default: recette
        required: true
      simulation:
        description: Vérifier sans publier
        type: boolean
        default: true
```

#### Types, approbations et sécurité

- **Conditions et paramètres**
  - Sous un job, `if: inputs.cible == 'production' && !inputs.simulation` teste le choix et le booléen.
  - `inputs` préserve les booléens, alors que `github.event.inputs` les représente en texte.
  - `workflow_dispatch` accepte aussi `string`, `number` et `environment`.
  - Pour `workflow_call`, choisir parmi `boolean`, `number` et `string`.
- **Environnement et variables**
  - `environment: production` associe le job aux règles configurées dans GitHub (approbateurs, branches autorisées, délai) et à ses secrets après autorisation.
  - Une variable `env` nommée production n’active aucune protection.
- Utiliser les droits minimaux, éviter d’afficher les secrets ou le contexte complet et limiter les actions tierces dans les jobs privilégiés.
- Vérifier auteur, code et maintenance d’une action.
  - `@main` suit une branche mouvante, `@v4` suit un tag déplaçable, un identifiant de commit complet vérifié fixe précisément le code.

#### Fonctions à reconnaître

| Expression                                                     | Utilité                                                                                                                              |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `success()`, `failure()`, `cancelled()`, `always()`            | Succès implicite, diagnostic après échec, annulation, bilan quel que soit le statut. Une step `always()` ne démarre pas un job sauté |
| `contains`, `startsWith`, `endsWith`                           | Chercher une sous-chaîne ou un élément, tester un préfixe ou un suffixe                                                              |
| `format('v{0}', github.run_number)`, `join(matrix.liste, ',')` | Insérer une valeur ou réunir les éléments d’une liste                                                                                |
| `toJSON` et `fromJSON`                                         | Sérialiser une structure ou convertir un texte en valeur typée, par exemple une sortie `'false'` en booléen                          |
| `hashFiles('**/requirements.txt')`                             | Construire une empreinte des fichiers pour renouveler une clé de cache si les dépendances changent                                   |

### Matrices et réutilisation

1. Multiplier les tailles des axes puis énumérer les combinaisons de base.
2. Retirer chaque combinaison correspondant à **toutes** les clés d’une entrée `exclude`.
3. Traiter `include` dans l’ordre.
   - Une entrée enrichit les combinaisons d’origine restantes compatibles sans remplacer leurs valeurs d’axe.
   - Sans correspondance possible, elle crée une combinaison, y compris après exclusion.
4. Lire les valeurs avec `matrix.os` ou `matrix.python`.
   - Écrire les versions comme `'3.10'` pour éviter la conversion en nombre.

- **Exemple** — Linux et Windows × 3.11 et 3.12 donnent quatre jobs.
  - Exclure Windows avec 3.11 en laisse trois.
  - Ajouter `{os: macos, python: '3.12'}` en crée un quatrième.
  - Ajouter `{os: linux, debug: true}` enrichit deux jobs sans augmenter le total.

#### Parallélisme et partage de code

- **Échecs et parallélisme**
  - `strategy.fail-fast` vaut `true` par défaut.
    - L’échec non toléré d’une variante provoque l’annulation des autres variantes en cours ou en attente.
    - `false` laisse finir les autres, sans effacer l’échec.
  - `strategy.max-parallel: 2` limite à deux variantes simultanées.
    - Le nombre total reste identique.
- **Mécanismes de réutilisation**
  - **Action composite** — réutilise des steps dans un job.
    - Après checkout, `uses: ./.github/actions/info` lit `action.yml`.
    - Déclarer `runs.using: composite`, `shell: bash` sur chaque `run` et relier `outputs.code.value` à `${{ steps.calc.outputs.code }}`.
  - **Action Docker** — `runs.using: docker`, `image: Dockerfile` et `args` transmis à l’entrée du conteneur.
    - Dépendances isolées, démarrage plus coûteux sur runner Linux.
  - **Action JavaScript** — un script exécuté par Node.js, avec le point d’entrée défini par `runs.main`.
  - **Workflow réutilisable** — factorise plusieurs jobs avec `on: workflow_call`.
    - L’appel se fait via `jobs.<id>.uses`, les paramètres via `with`.

## 5. FastAPI sur OpenShift · TP 09 et annexe Terraform

### Reconstituer la chaîne

1. **Contrôles CI**
   - `ruff check .` → analyse statique.
   - `python -m compileall app` → compilation.
   - Import → chargement.
   - `pytest` → tests.
   - Construire l’image vérifie aussi le Dockerfile.
2. **Déclenchement du CD**
   - Attendre la fin de la CI sur main et vérifier son succès.
   - Faire le checkout de `github.event.workflow_run.head_sha` pour livrer le commit testé.
3. **Image** — `docker build -t compte/api:abc1234 .` construit depuis le contexte courant.
   - Après authentification, `docker push compte/api:abc1234` publie sur Docker Hub.
   - Un tag basé sur le commit permet de retrouver la version, contrairement à `latest` qui change de cible.
4. **Infrastructure** — Terraform crée `fastapi-config` dans le namespace OpenShift existant.
   - Le job reconstruit le kubeconfig depuis `secrets.KUBECONFIG_CONTENT` et lit `vars.OPENSHIFT_NAMESPACE`.
5. **Déploiement** — le job dépend directement de l’infrastructure et du producteur du tag.
   - Il remplace le tag dans le manifeste sur le runner, applique les objets puis attend le résultat du rollout.

### Construire une image de conteneur

- **Dockerfile** — `FROM` choisit la base, `WORKDIR` fixe le répertoire, `COPY` transfère des fichiers, `RUN` installe à la construction et `CMD` démarre le processus.
  - Copier les dépendances avant le code favorise le cache.
  - `USER` évite de dépendre de privilèges root.
  - `EXPOSE 8000` documente le port, Uvicorn doit écouter sur `0.0.0.0:8000`.

### Infrastructure as Code (IaC) avec Terraform

#### Blocs du fichier de configuration

| Élément                          | Rôle                                                                                                   |
| -------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `terraform`                      | Contraintes de versions, fournisseurs requis et backend de stockage                                    |
| `provider "kubernetes"`          | Connexion au cluster via kubeconfig et contexte adapté                                                 |
| `variable`, `var.namespace_name` | Déclaration puis lecture d’une entrée paramétrable                                                     |
| `resource`                       | Objet désiré, par exemple une ConfigMap. Référencer un autre objet peut créer une dépendance implicite |
| `output`                         | Valeur rendue disponible après application                                                             |
| State                            | Correspondance entre les ressources déclarées et les objets réels. Peut contenir des données sensibles |

#### Cycle de vie et persistance

- **Commandes Terraform**
  - `terraform init` prépare les fournisseurs et le backend.
  - `terraform fmt -check` vérifie le format et `terraform validate` la validité de la configuration.
  - `terraform plan` compare configuration, état et ressources observées pour annoncer créations, modifications, remplacements ou suppressions.
  - `terraform apply` exécute les changements.
  - `terraform destroy` supprime les ressources gérées.
- Le préfixe `TF_VAR_` fournit une entrée depuis le shell, par exemple `TF_VAR_namespace_name`.
  - Pour automatiser sans nouvelle confirmation, enregistrer le plan avec `terraform plan -out=tfplan` puis exécuter `terraform apply tfplan`.
  - Sans plan enregistré, `-auto-approve` supprime la demande de confirmation.
- Un runner neuf perd le state local et peut tenter de recréer un objet existant.
  - Le TP utilise un backend Kubernetes persistant dans un Secret avec accès limité et verrouillage.
- Un second passage sans changement doit aboutir à un plan vide (idempotence).
  - Versionner les fichiers `.tf`, exclure le state et le kubeconfig.

### Suivre une requête et diagnostiquer

**Trajet HTTP (Hypertext Transfer Protocol)**

- Route OpenShift → Service sur le port 80 → pod prêt sur le port 8000.
- Le sélecteur du Service doit correspondre aux labels des pods.
- `targetPort` désigne le port de l’application.
- `tls.termination: edge` termine le chiffrement au routeur, puis relaie en HTTP.
- `Redirect` renvoie les clients HTTP vers HTTPS.

#### Ressources et sondes

- **Objets Kubernetes**
  - Un **pod** regroupe un ou plusieurs conteneurs.
  - Le **Deployment** pilote des ReplicaSets qui maintiennent le nombre de réplicas et remplacent les pods supprimés.
- Les valeurs injectées via `envFrom` sont lues au démarrage.
  - Renouveler les pods pour charger les nouvelles valeurs.
- **Configuration et secrets**
  - Une **ConfigMap** contient la configuration ordinaire, un **Secret** les données sensibles.
  - L’encodage en base64 seul ne chiffre rien.
- **Sondes de santé**
  - **Readiness** en échec → retrait du trafic normal.
  - **Liveness** en échec répété → redémarrage du conteneur.
- **Rolling update** — remplacement progressif des pods.
  - Avec `maxUnavailable: 0` et `maxSurge: 1`, les anciens restent disponibles pendant que les nouveaux deviennent prêts.

#### Commandes de diagnostic

```powershell
oc apply -f k8s/
oc get deployment,pods,svc,route
oc describe pod NOM
oc logs NOM
oc port-forward svc/fastapi-service 8080:80
oc scale deployment/fastapi-deployment --replicas=3
oc rollout status deployment/fastapi-deployment --timeout=120s
oc rollout history deployment/fastapi-deployment
oc rollout undo deployment/fastapi-deployment
```

#### Interprétation des échecs

- Ces commandes supposent le bon projet actif.
  - Ajouter `-n NOM_DU_PROJET` au besoin.
  - `kubectl` accepte les mêmes opérations sur les objets Kubernetes standards.
- **Symptômes de panne**
  - `ImagePullBackOff` → vérifier image, tag et droits du registre.
  - `CrashLoopBackOff` → consulter journaux et événements.
  - Service sans réponse → vérifier labels, ports et readiness.
- Un dépassement du délai de `rollout status` fait échouer la commande.
  - Le retour arrière demande une action explicite, puis une correction dans Git pour éviter de redéployer le défaut.

## 6. Compléments des présentations

### Git stash · changer de tâche

```powershell
git stash push -u -m "Panier en cours"
git stash list
git stash show -p 'stash@{0}'
git switch main
git switch -c hotfix/prix
# Corriger, committer et intégrer la correction avant la reprise.
git switch feature/panier
git stash pop 'stash@{0}'
```

#### Contenu et restauration du stash

- **Fichiers inclus dans le stash**
  - Par défaut, les modifications suivies, staged ou non, sont mises de côté localement.
  - `-u` ajoute les untracked, `-a` inclut aussi les fichiers ignorés.
- **Restauration du stash**
  - `apply` garde l’entrée.
  - `pop` la retire après réussite et la conserve en cas de conflit.
  - `--index` tente de rétablir aussi l’index.
- **Gestion des entrées**
  - `git stash branch reprise 'stash@{0}'` repart du commit d’origine.
  - `drop` retire une entrée et `clear` les retire toutes.

### Jenkins · lire un pipeline

- **Contrôleur** — planifie et distribue le travail aux agents.
- **Agents** — exécutent les tâches dans des espaces de travail distincts.
- **Transfert de fichiers** — utiliser `stash` et `unstash` dans le pipeline.
- **Structure d’un pipeline Jenkins**
  - **Jenkinsfile** — décrit le pipeline.
  - `agent` précise où exécuter.
  - `stages` regroupe les phases.
  - `steps` contient les commandes.
  - `when` conditionne une phase.
- **Gestion des échecs**
  - Si une commande échoue sans traitement, les phases ordinaires suivantes sont sautées.
  - Au niveau du pipeline, `post { always { ... } }` s’exécute dans tous les cas.
  - Les blocs `success` et `failure` dépendent du résultat final.
- Repères GitHub Actions — Jenkinsfile ↔ workflow, agent ↔ runner, plugin ↔ extension de fonctionnalité comparable à une action, credentials ↔ secrets.

### Kubernetes · exercice de commandes

- Le Deployment `api` porte la configuration des réplicas.
- Pour consulter les journaux, remplacer `api-abc12` par le nom réel affiché par la deuxième commande.

```sh
kubectl apply -f app.yaml
kubectl get pods
kubectl logs api-abc12
kubectl scale deployment/api --replicas=5
```

- Supprimer un pod laisse la cible à cinq réplicas.
- Le contrôleur du ReplicaSet en crée donc un autre pour combler l’écart.

### Kubernetes, Terraform ou Ansible ?

| Besoin                                              | Choix et indice                                                                                                                                                          |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| CI hébergée sur GitHub                              | GitHub Actions avec runners hébergés                                                                                                                                     |
| CI interne, agents spécialisés, plugins             | Jenkins, avec maintenance du contrôleur et des extensions                                                                                                                |
| Maintenir des réplicas et distribuer le trafic      | Kubernetes. L’état du cluster réside dans etcd, le scheduler affecte les pods aux nœuds et le kubelet veille à leur exécution                                            |
| Tester Kubernetes localement                        | kind crée des nœuds sous Docker. Une image locale doit être chargée dans le cluster ou accessible via un registre                                                        |
| Provisionner un réseau ou des machines              | Terraform décrit l’état final et déduit les opérations à partir des dépendances et du state                                                                              |
| Installer et configurer un service sur ces machines | Ansible cible un inventaire et déroule les tâches ordonnées d’un playbook, souvent via SSH sans agent. Les modules peuvent exprimer un état désiré et rester idempotents |

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
