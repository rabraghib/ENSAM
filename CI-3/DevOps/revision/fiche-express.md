# DevOps · Fiche express

## GitHub Actions · 60 points au blanc

### Tracer une exécution

1. Identifier l’événement dans `on` et vérifier son activité dans `types`.
2. Filtrer la branche poussée pour `push`, la branche cible pour `pull_request`.
3. Vérifier aussi `paths` sur au moins un fichier modifié.
   - `*` s’arrête au séparateur /, `**` traverse les dossiers.
   - `!docs/**` exclut les fichiers correspondants après un motif positif.
   - Les filtres de fichiers ne concernent pas les tags.
4. Dessiner les dépendances `needs` et lancer les jobs indépendants en parallèle.
5. Vérifier les conditions `if` avant chaque action.

### Où passent les données ?

- Même étape — une variable shell ordinaire suffit.
- Étapes suivantes du même job — `echo "MODE=test" >> "$GITHUB_ENV"`.
- Sortie d’étape — définir un `id`, écrire dans `GITHUB_OUTPUT` et lire avec `steps.id.outputs.nom`.
- Entre jobs — exposer la sortie au niveau du job et déclarer une dépendance directe.
- Fichiers entre jobs — actions `upload-artifact` puis `download-artifact`.
- Priorité des variables d’environnement — étape > job > workflow.

### Exemple à reproduire sans modèle

```yaml
on: [push]
jobs:
  version:
    runs-on: ubuntu-latest
    outputs:
      tag: ${{ steps.v.outputs.tag }}
    steps:
      - id: v
        run: echo "tag=1.$GITHUB_RUN_NUMBER" >> "$GITHUB_OUTPUT"
  build:
    needs: version
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: docker build -t app:${{ needs.version.outputs.tag }} .
      - if: always()
        run: docker image prune -f
```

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

### Terraform · Commandes et state

- Terraform décrit les ressources voulues, Ansible configure les machines par tâches ordonnées.
- `provider` → accès, `variable` → entrée, `resource` → objet, `output` → résultat.
- `init` prépare, `plan` prédit sans appliquer, `apply` réalise, `destroy` supprime.
- Le state associe objets réels et configuration.
- Stocker cet état sensible à distance avec verrouillage et accès restreint.

### Kubernetes et OpenShift

- Deployment → ReplicaSet → nombre voulu de pods, état dans etcd.
- Service → sélection par labels, routage vers `targetPort` sur les pods prêts.
- Route OpenShift → accès externe au Service.
- Readiness en échec → retrait du trafic, liveness en échec répété → redémarrage.
- ConfigMap → configuration ordinaire, Secret → mot de passe.
- Mise à jour progressive → remplacement par lots, retour avec `kubectl rollout undo deployment/api`.

```sh
kubectl apply -f app.yaml
kubectl get pods
kubectl logs api-abc12
kubectl scale deployment/api --replicas=5
```

### Git · Règles de décision

- **Branches**
  - Git Flow → develop, feature, release, main et hotfix.
  - GitHub Flow → branche courte, pull request, revue puis fusion sur main.
  - Trunk-based → intégrations fréquentes sur le tronc avec feature flags.
- **Historique**
  - fetch actualise les références distantes, pull récupère puis intègre.
  - merge garde les commits, rebase rejoue les commits avec de nouveaux identifiants.
  - revert crée un commit inverse sur un historique partagé.
- **Versions** — fix → patch, feat compatible → minor, rupture → major.

### Jenkins et Kubernetes · Questions de suivi

- **Jenkins** — Controller planifie les builds et agents exécutent les stages.
  - Webhook → notification immédiate par le dépôt.
  - Polling → vérification périodique par Jenkins.
- **Kubernetes**
  - Startup probe → laisse le temps de démarrer avant les autres sondes.
  - Rolling update → ajuster maxSurge et maxUnavailable pour préserver la disponibilité.
  - ImagePullBackOff → vérifier image, tag et accès au registre.
  - CrashLoopBackOff → consulter les logs précédents et les événements.

```sh
kubectl apply -f app.yaml
kubectl get pods
kubectl get svc
kubectl describe pod NOM_DU_POD
kubectl logs NOM_DU_POD --previous
kubectl rollout status deployment/firestore-api
kubectl rollout undo deployment/firestore-api
```

- Remplacer les noms par ceux du cluster, en minuscules pour les objets réels.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
