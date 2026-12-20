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

### Pièges à corriger

- `run` lance une commande, `uses` appelle une action avec ses paramètres `with`.
- Un job hébergé repart sur une machine neuve, donc refaire le checkout et installer ses dépendances.
- `success()` est implicite, `failure()` cible un échec et `always()` permet le nettoyage.
- **Configuration de la matrice**
  - Matrice — produit des axes → retirer `exclude` → appliquer `include`.
    - Un ajout explicite peut recréer une combinaison retirée.
  - `max-parallel` borne la simultanéité.
  - `fail-fast: false` laisse les autres variantes continuer après un échec.
- Production — approbation via un environnement protégé et permissions minimales.
- Action externe — vérifier le code et figer la révision par son identifiant complet.
- Mutualiser des étapes avec une action composite, des jobs avec `workflow_call`.

## Git et versions · 10 points

### Correctif urgent depuis une branche de travail

1. `git stash push -u -m "en cours"` inclut les fichiers non suivis.
2. `git switch main` puis `git switch -c hotfix`.
3. Corriger puis exécuter `git add fichier` et `git commit -m "fix: corriger le taux"`.
4. `git switch main` puis `git merge hotfix` avance simplement le pointeur si main est restée ancêtre.
5. `git switch sujet` puis `git stash pop` restaure et retire l’entrée en cas de succès.
   - `apply` garde l’entrée.

- **Intégration des branches**
  - Une fusion conserve les commits.
  - Un rebase les rejoue avec de nouveaux identifiants.

### Choisir la version suivante à partir de 2.4.7

- `fix` → 2.4.8.
- `feat` compatible → 2.5.0.
- `!` ou `BREAKING CHANGE:` → 3.0.0.
- Retenir le changement le plus fort du lot.
- À version égale, beta.2 < beta.11 < rc.1 < stable.

## Outils · 30 points

### Jenkins

- Contrôleur → planifie, agent → exécute, Jenkinsfile → décrit le pipeline.
- Échec non traité → phases suivantes sautées, puis blocs `post` applicables dont `always` et `failure`.
- Webhook → notification immédiate, polling → interrogation périodique.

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

### Terraform et Ansible

- Terraform décrit les ressources voulues, Ansible configure les machines par tâches ordonnées.
- `provider` → accès, `variable` → entrée, `resource` → objet, `output` → résultat.
- `init` prépare, `plan` prédit sans appliquer, `apply` réalise, `destroy` supprime.
- Le state associe objets réels et configuration.
- Stocker cet état sensible à distance avec verrouillage et accès restreint.

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
