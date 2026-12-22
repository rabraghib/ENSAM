# DevOps · Express 2 · Commands

## GitHub Actions · .github/workflows/ci.yml

Python API · requirements.txt · app/ · tests/ · Dockerfile · deploy.sh IMAGE TARGET

**Push / PR / manual → version ∥ lint ∥ test → build → deploy**

```yaml
name: API
on:
  push:
    branches: ["**"]
    paths: ["app/**", "tests/**", "!app/legacy/**"]
  pull_request:
    branches: [main]
    types: [opened, synchronize, reopened]
    paths: ["app/**", "tests/**", "!app/legacy/**"]
  workflow_dispatch:
    inputs:
      target:
        type: choice
        options: [staging, production]
        default: staging
      dry_run:
        type: boolean
        default: true

permissions:
  contents: read
env:
  APP: api

jobs:
  version:
    runs-on: ubuntu-latest
    outputs:
      tag: ${{ steps.v.outputs.tag }}
    steps:
      - id: v
        run: echo "tag=1.0.$GITHUB_RUN_NUMBER" >> "$GITHUB_OUTPUT"

  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install ruff && ruff check app tests

  test:
    strategy:
      fail-fast: false
      max-parallel: 2
      matrix:
        os: [ubuntu-latest, windows-latest]
        py: ["3.10", "3.11"]
        exclude:
          - { os: windows-latest, py: "3.10" }
        include:
          - { os: ubuntu-latest, py: "3.12", experimental: true }
    runs-on: ${{ matrix.os }}
    continue-on-error: ${{ matrix.experimental || false }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.py }}
          cache: pip
      - run: python -m pip install -r requirements.txt pytest
      - run: python -m pytest --junitxml=report.xml
      - if: always()
        uses: actions/upload-artifact@v4
        with:
          name: report-${{ matrix.os }}-${{ matrix.py }}
          path: report.xml

  build:
    needs: [version, lint, test]
    if: >-
      (github.event_name == 'push' &&
       (github.ref == 'refs/heads/main' ||
        startsWith(github.ref, 'refs/heads/release/'))) ||
      (github.event_name == 'workflow_dispatch' &&
       github.ref == 'refs/heads/main')
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "IMAGE=$APP:${{ needs.version.outputs.tag }}" >> "$GITHUB_ENV"
      - run: docker build -t "$IMAGE" .
      - run: docker save -o image.tar "$IMAGE"
      - uses: actions/upload-artifact@v4
        with: { name: image, path: image.tar }
      - if: always()
        run: rm -f image.tar

  deploy:
    needs: [version, build]
    if: github.event_name == 'workflow_dispatch' && !inputs.dry_run
    runs-on: ubuntu-latest
    environment: ${{ inputs.target }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4
        with: { name: image }
      - run: docker load -i image.tar
      - env:
          API_KEY: ${{ secrets.API_KEY }}
          TARGET: ${{ inputs.target }}
        run: bash deploy.sh "$APP:${{ needs.version.outputs.tag }}" "$TARGET"
      - if: failure()
        run: echo "Deploy failed on ${{ runner.os }}"
```

### Exam switches

| Task                      | Syntax / result                                                                                                |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| Mock build gate           | Push clause only · remove manual OR                                                                            |
| Push feature / PR → main  | version + lint + 4 tests · no build                                                                            |
| Push main or `release/**` | same + build · no deploy                                                                                       |
| Manual main               | build → deploy only when `dry_run == false`                                                                    |
| Matrix                    | 2 × 2 − 1 + 1 = 4 · 2 concurrent · 3.12 optional                                                               |
| Events / filters          | events OR · branch AND path · PR base = target · `*` one level · `**` recursive                                |
| Tag / cron                | `push: { tags: ["v*"] }` · `schedule: [{ cron: "0 8 * * 1-5" }]`                                               |
| PR / commit               | `github.head_ref` → `github.base_ref` · `github.sha` · `github.ref_name`                                       |
| Scope                     | step > job > workflow · Bash `$APP` · expression `env.APP` · config `vars.URL`                                 |
| Data                      | `$GITHUB_ENV` → next steps · `$GITHUB_OUTPUT` → steps.id.outputs → job outputs → direct needs                  |
| Status                    | `success()` default · `failure()` · `cancelled()` · `always()`                                                 |
| Functions                 | `contains()` · `startsWith()` · `endsWith()` · `fromJSON()` · `hashFiles()`                                    |
| Reuse                     | step `uses: ./.github/actions/check` · job `uses: ./.github/workflows/test.yml` → `on: workflow_call`          |
| Chain                     | `workflow_run: { workflows: [API], types: [completed] }` → `github.event.workflow_run.conclusion == 'success'` |
| Protection                | production → required reviewers · third-party action → full commit SHA                                         |

## Git · commands in order

| Task           | Commands                                                                                                           |
| -------------- | ------------------------------------------------------------------------------------------------------------------ |
| Start          | `git init` · `git remote add origin URL` or `git clone URL`                                                        |
| Inspect        | `git status -sb` · `git diff` · `git diff --staged` · `git log --graph --oneline --all`                            |
| Stage / commit | `git add -p` hunks · `git add -u` tracked · `git add -A` all · `git commit -m "feat(api): add search"`             |
| Branch         | `git switch -c topic` → `git push -u origin topic` · `git branch -vv`                                              |
| Sync           | `git fetch origin` → `git merge --ff-only origin/main` on main · alternative `git pull --rebase`                   |
| Stash          | `git stash push -u -m "WIP"` · `git stash list` · `git stash show -p 'stash@{0}'`                                  |
| Restore        | `git stash apply` keep · `git stash pop` drop on success · `git stash drop` · `-a` includes ignored on push        |
| Undo           | `git restore --staged file` unstage · `git restore file` discard unstaged · `git revert SHA` inverse commit        |
| Local history  | `git commit --amend --no-edit` · `git reset --soft HEAD~1` keep staged · `git reflog` → `git switch -c rescue SHA` |
| Tag / cleanup  | `git tag -a v1.2.0 -m "release"` → `git push origin v1.2.0` · `git branch -d topic`                                |

### Merge topic → main · choose one

| Result                                | Commands                                                                                                |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Fast-forward only · reject divergence | `git switch main` → `git merge --ff-only topic`                                                         |
| Default · FF or 3-way merge           | `git switch main` → `git merge topic`                                                                   |
| Force merge commit                    | `git switch main` → `git merge --no-ff topic`                                                           |
| One ordinary commit                   | `git switch main` → `git merge --squash topic` → `git commit -m "feat: search"`                         |
| Linear replay                         | `git switch topic` → `git rebase main` → `git switch main` → `git merge --ff-only topic`                |
| Pick commits                          | `git switch main` → `git cherry-pick SHA`                                                               |
| Conflict                              | edit → `git add file` → `git merge --continue` / `git rebase --continue` / `git cherry-pick --continue` |
| Cancel                                | `git merge --abort` / `git rebase --abort` / `git cherry-pick --abort`                                  |

**Git Flow** · feature from develop → develop · release from develop → main + tag + develop · hotfix from main → main + tag + develop

**SemVer** · 1.4.2 → fix 1.4.3 · feat 1.5.0 · feat! / BREAKING CHANGE 2.0.0 · alpha < beta < rc < stable

## Tools · components → commands

| Tool               | Flow                                                                                                                                               |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| CI/CD              | plan → code → build → test → release → deploy → operate → monitor · delivery = approval · deployment = automatic                                   |
| Jenkins            | webhook → controller → queue → agent / executor → workspace → Jenkinsfile stages → steps → post                                                    |
| Jenkins failure    | lint ✓ → test ✗ → build skipped → post always + failure                                                                                            |
| Terraform          | provider → resources → state · `terraform init` → `terraform fmt` → `terraform validate` → `terraform plan -out=tfplan` → `terraform apply tfplan` |
| State              | `terraform state list` · `terraform output` · remote backend + locking · teardown `terraform destroy`                                              |
| Ansible            | control node → inventory → play → tasks → modules → managed hosts · changed → notify → handler                                                     |
| Run                | `ansible all -i hosts -m ping` → `ansible-playbook -i hosts site.yml --check --diff` → `ansible-playbook -i hosts site.yml --limit web`            |
| Kubernetes         | API server ↔ etcd · controller → Deployment → ReplicaSet → Pods · scheduler → node → kubelet → runtime                                             |
| Traffic            | OpenShift Route → Service port 80 → selector = Pod labels → targetPort 8000 → app                                                                  |
| Probes             | startup → initialization · readiness ✗ → out of endpoints · liveness ✗ → restart container                                                         |
| Deploy             | `kubectl apply -f k8s/` → `kubectl rollout status deployment/api` → `kubectl get pods,svc,endpoints`                                               |
| Debug              | `kubectl describe pod NAME` · `kubectl logs NAME --previous` · `kubectl exec -it NAME -- sh`                                                       |
| Update             | `kubectl set image deployment/api api=repo/api:v2` · `kubectl rollout undo deployment/api`                                                         |
| Scale / reload env | `kubectl scale deployment/api --replicas=3` · `kubectl rollout restart deployment/api`                                                             |
| OpenShift          | `oc login` → `oc project NAME` → `oc apply -f k8s/` → `oc expose svc/api` → `oc get route`                                                         |

---

<p align="center">Made with ❤️ by <a href="https://rabraghib.com/">Rabyâ RAGHIB</a></p>
