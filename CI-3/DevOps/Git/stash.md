# Git stash - presentation plan

**15 minutes total. Explain each slide, then demonstrate the relevant step.**

- Follow one continuous MiniShop story across the slides.
- Use the terminal after slides 2 and 4, then finish the demo at slide 7.
- Use slides 3, 5, 6, and 8 for explanation. Keep the saved stash until slide 7.

## Before presenting

- Open `git-stash.pptx`.
- Open `demo/minishop/index.html` in your browser for the MiniShop introduction.
- Open PowerShell 7 in the `git-stash` folder.
- Enter the existing MiniShop folder:

```powershell
cd ./demo/minishop
```

- Increase the terminal font size.
- Starting state: branch `ajout-promo`; the initial commit contains the hero and three items at regular prices. Only the promotion card and 10% price reductions are uncommitted.
- Run all demo commands directly in `demo/minishop`.

## Timing

| Time        | Screen                       | Topic                                 |
| ----------- | ---------------------------- | ------------------------------------- |
| 00:00–00:30 | Slide 1 → browser            | Introduce Git stash and MiniShop      |
| 00:30–02:00 | Slide 2 → terminal           | Show the unfinished promotion changes |
| 02:00–04:00 | Slide 3                      | What stash saves                      |
| 04:00–06:00 | Slide 4 → terminal → browser | Save, inspect, and refresh MiniShop   |
| 06:00–07:30 | Slide 5                      | Apply, pop and deletion               |
| 07:30–09:00 | Slide 6                      | Resume on another branch              |
| 09:00–14:00 | Slide 7 → terminal → browser | Fix the bug and restore the promotion |
| 14:00–15:00 | Slide 8                      | Conflicts and limits                  |

## Slide 1 - Git stash · 00:00–00:30

- **Show:** Title slide.
- **Say:** “Git stash temporarily saves unfinished changes so I can work on something else.”
- **Show:** MiniShop briefly: hero, promotion card, and reduced item prices.
- **Say:** “We’ll follow this unfinished promotion while I explain and demonstrate each step.”
- **Switch:** Slide 2.

## Slide 2 - Le problème : changer de tâche · 00:30–02:00

- **Show:** The current branch and modified file on the slide.
- **Say:** “I’m adding a promotion on `ajout-promo`, but it isn’t ready.”
- **Say:** “An urgent delivery bug needs fixing on `main`. I want to set the promotion aside.”
- **Say:** “A temporary commit on a work branch is another option. Stash is convenient for a short interruption.”
- **Mention:** Git can carry compatible changes between branches. Stash is useful when I want a clean working directory.
- **Switch:** Terminal.

```powershell
git branch --show-current
git status --short
git diff -- index.html
```

- **Point out:** `ajout-promo`, ` M index.html`, the promotion card, and the three price changes.
- **Say:** “These are uncommitted changes to an already tracked file.”
- **Switch:** Slide 3.

## Slide 3 - Ce que Git met de côté · 02:00–04:00

- **Show:** The file comparison table.
- **Say:** “By default, stash saves changes to `tracked` files, including `staged` changes in the `staging area`.”
- **Say:** “`Untracked` files need `-u`. `Ignored` files need `-a`.”
- **Say:** “Git returns the affected files to `HEAD`, the current commit.”
- **Mention:** `--index` attempts to restore the original `staging area` state when applying the stash. `Modified` changes outside it are `unstaged`.
- **Action:** Explain the table, then move to slide 4.

## Slide 4 - Sauvegarder, puis vérifier · 04:00–06:00

- **Show:** The commands on the slide, then apply them in the terminal.
- **Say:** “`push -m` saves the work with a useful name. Plain `git stash` also works.”
- **Say:** “`status` checks the working directory. `list` shows the saved entries.”
- **Say:** “`stash@{0}` is the newest entry. `show -p` displays its changes.”
- **Mention:** Stashes form a local stack. Removing an entry can change the numbers of older entries.
- **Switch:** Terminal.

```powershell
git stash push -m "WIP ajout-promo"
git status --short
git stash list
git stash show -p
```

- **Point out:** Empty status output, one named stash, and the saved patch.
- **Say:** “The working tree is clean. My promotion changes are saved in the stash.”
- **Switch:** Browser; refresh MiniShop.
- **Point out:** The card disappears. The three items stay, with regular prices (€12, €18, €16).
- **Switch:** Slide 5. Keep the stash saved.

## Slide 5 - apply et pop · 06:00–07:30

- **Show:** The two commands side by side.
- **Say:** “Both restore the changes. `apply` keeps the stash. `pop` removes it after a successful application.”
- **Say:** “If `pop` encounters a conflict, Git keeps the stash.”
- **Say:** “`drop` deletes one entry. `clear` deletes all entries.”
- **Action:** Explain deletion commands without running them.
- **Say:** “We’ll use `pop` when we resume the promotion after the urgent fix.”
- **Switch:** Slide 6; leave the stash saved.

## Slide 6 - Reprendre sur une autre branche · 07:30–09:00

- **Show:** `git stash branch reprise-promo`.
- **Say:** “If the original branch has changed a lot, this creates a branch from the stash’s original commit and applies the changes there.”
- **Mention:** A successful application removes the stash entry.
- **Say:** “Other uses include switching tasks or setting changes aside before `git pull`.”
- **Say:** “Reapplying after an update can still cause conflicts. Now we’ll finish our urgent fix and resume the promotion.”
- **Action:** Explain `stash branch` without running it; keep the current branch and saved stash.
- **Switch:** Slide 7.

## Slide 7 - MiniShop, en direct · 09:00–14:00

- **Show:** Slide 7, which summarizes the full workflow.
- **Say:** “The promotion is already stashed. I can now fix the delivery bug, then resume it.”
- **Switch:** Terminal. Continue from `git switch main`; the stash step on the slide was completed during slide 4.

### 1. Fix the urgent bug · 09:00–11:30

```powershell
git switch main
@'
// Empty carts have no delivery fee.
function livraison(total) {
  return total > 0 ? 5 : 0;
}
'@ | Set-Content -LiteralPath checkout.js -Encoding utf8
git diff -- checkout.js
git add checkout.js
git commit -m "Fix delivery fee for empty carts"
```

- **Say:** “The old code charged 5 even for an empty cart. This fix charges 0 when the total is 0.”
- **Point out:** The fix has its own commit on `main`.

### 2. Resume the promotion · 11:30–13:30

```powershell
git switch ajout-promo
git stash pop
git diff -- index.html
git stash list
```

- **Point out:** The promotion card and reduced prices return. `stash list` is empty.
- **Say:** “The work is back as an uncommitted change. Since restoration succeeded, `pop` removed the stash.”
- **Switch:** Browser; refresh MiniShop.
- **Point out:** The card returns and the prices are €10.80, €16.20, and €14.40 again.

### 3. Explain the final state · 13:30–14:00

- **Say:** “The promotion is back on `ajout-promo`. The bug fix remains on `main`.”
- **Say:** “Stash does not merge branches. Integrating the fix into the feature branch is a separate step.”
- **Action:** Return to the slides.

## Slide 8 - Conflits et limites · 14:00–15:00

- **Show:** Slide 8.
- **Say:** “If restoring causes a conflict, inspect `git status`, resolve the files, then mark them resolved with `git add`.”
- **Say:** “Check the result before deleting the retained stash. Don’t repeatedly run `pop` on partially applied changes.”
- **Say:** “An ordinary `git push` does not publish stashes. Use a branch and commits for work you need to share.”
- **Close:** “Stash lets me pause unfinished work, handle another task, and return to it.”

Reference: [official Git stash manual](https://git-scm.com/docs/git-stash).
