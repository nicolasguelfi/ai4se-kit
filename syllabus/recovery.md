# Recovery procedures

When stuck, always in this order: **your tutor window → the recovery tag → raise your
hand.** The tutor window is the second terminal opened with `~/ai4se/ai4se-kit/tutor`;
it diagnoses and gives the smallest next step, but never changes your files.

## Late by more than 15 minutes? Restart from a recovery tag

Do not try to catch up line by line. Clone the public starter at the tag of the current
exercise, in a **new folder** next to your old one, and continue from there. Example with
tag `j2-part1` (replace it with the tag of your exercise):

```sh
cd ~/ai4se
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp-restart
cd calcapp-restart
git checkout -b mywork j2-part1
# j2-start and j2-part1 only: see below
git merge --no-edit origin/main
npm ci
npm run test:run
# first: /exit in opencode, Ctrl+C in the npm run dev terminal, then:
cd ~/ai4se && test ! -e calcapp-old && mv calcapp calcapp-old && mv calcapp-restart calcapp
```

Afterwards every command of the sheets works as written, and your old work stays in `~/ai4se/calcapp-old`. If `~/ai4se/calcapp-old` already exists (a second restart), the last line stops without moving anything: raise your hand. Copy back `docs/plan.md` and `AGENTS.md` from `~/ai4se/calcapp-old`, commit them, then `cd ~/ai4se/calcapp && opencode`.

**Why the tag in `git checkout -b mywork j2-part1`.** Every commit has an identifier (e.g. `6225c63`); a tag is a readable name fixed on one commit (`j2-part1` is `6225c63`, it never moves), while a branch is a name that moves forward with each new commit. Without a starting point, a new branch starts at the current commit (HEAD): right after the clone, the latest commit of `main`, not the checkpoint you need. `git checkout j2-part1` alone (without `-b`) puts you on no branch (« detached HEAD »): commits made there belong to no branch and can be lost. Newer equivalent: `git switch -c mywork j2-part1`.

**Already cloned? Get the starter updates and keep your work.** The starter keeps receiving fixes after its tags (for example the git rules of `AGENTS.md`). On day 2 (from `j2-start` or `j2-part1`), merge them into your branch; your own edits, `AGENTS.md` included, are kept:

```sh
cd ~/ai4se/calcapp && git fetch origin && git merge --no-edit origin/main && npm ci && npm run test:run
```

From `j2-v0.1` and `p3-start`, `README.md` conflicts; keep yours:

```sh
git checkout --ours README.md && git add README.md && git commit --no-edit
```

From `p5-start` on (GSE-One installed), **do not merge `origin/main`**: it conflicts on `.gitignore`, `README.md` and `eslint.config.js`, and it would rewrite the GSE-One `AGENTS.md`. Do not use `git checkout origin/main -- AGENTS.md` either: it overwrites your own `AGENTS.md`.

| Tag | Use it to restart… |
|---|---|
| `j2-start` | HD03 (day 2 morning): git first, steering opencode, technical plan |
| `j2-part1` | HD04 (day 2 afternoon): CalcApp v0.1, part 2 |
| `j2-v0.1` | HD04 end: v0.1 ready for delivery, bridge to GSE-One |
| `p3-start` | HD05-HD06 (day 3 morning, then the first two GSE-One exercises in the afternoon): CalcApp v0.1, ready for GSE-One |
| `p5-start` | HD06 (day 3 afternoon): GSE-One installed, sprint plan approved, before requirements and design |
| `p6-start` | HD07 (day 4 morning): requirements, design and preview validated, quality kit in; start of tests |
| `p7-start` | HD08 (day 4 afternoon): sprint produced and reviewed (`review.md`); start of fix and delivery |

### From day 3 on: one block per tag

First close every terminal window (this also stops opencode and npm run dev), then open a new terminal, as on day 1 (Windows: the Ubuntu app). Each block is copied as is, nothing to edit. It keeps your stuck CalcApp aside (folder and GitHub repository renamed `calcapp-before-pN`), starts a clean one from the tag, and pushes it to a new `calcapp` repository on your GitHub (no force push, nothing deleted).

**`p3-start`** (then do Phase 5 — Install GSE-One in CalcApp, in hd06):

```sh
# in a new terminal, every old one closed
# your stuck CalcApp, kept aside
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-before-p3
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
# « have diverged »: expected
cd calcapp && git switch -C main p3-start && git tag v0.1
# README.md conflicts: the line after it keeps the tag's
git merge --no-edit origin/main
git checkout --ours README.md && git add README.md && git commit --no-edit
npm ci && npm run test:run
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) && gh repo rename calcapp-before-p3 -R "$r" --yes
gh repo create calcapp --public --source=. --remote=mine && git push mine --all && git push mine --tags
# your-login/calcapp
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)
gh repo set-default "$r" && gh label create gse-advisor --color 5319E7
# invites the trainer
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"
```

**`p5-start`**:

```sh
# in a new terminal, every old one closed
# your stuck CalcApp, kept aside
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-before-p5
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
cd calcapp && git switch -C main p5-start && npm ci && npm run test:run
# your GSE-One profile
cp ../calcapp-before-p5/.gse/profile.yaml .gse/
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) && gh repo rename calcapp-before-p5 -R "$r" --yes
gh repo create calcapp --public --source=. --remote=mine && git push mine --all && git push mine --tags
# your-login/calcapp
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)
gh repo set-default "$r" && gh label create gse-advisor --color 5319E7
# invites the trainer
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"
```

**`p6-start`**:

```sh
# in a new terminal, every old one closed
# your stuck CalcApp, kept aside
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-before-p6
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
cd calcapp && git switch -C main p6-start && npm ci && npm run test:run
# your GSE-One profile
cp ../calcapp-before-p6/.gse/profile.yaml .gse/
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) && gh repo rename calcapp-before-p6 -R "$r" --yes
gh repo create calcapp --public --source=. --remote=mine && git push mine --all && git push mine --tags
# your-login/calcapp
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)
gh repo set-default "$r" && gh label create gse-advisor --color 5319E7
# invites the trainer
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"
```

**`p7-start`** (the sprint branches are recreated from their `p7-branch/*` tags):

```sh
# in a new terminal, every old one closed
# your stuck CalcApp, kept aside
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-before-p7
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
# v0.1: so delivery makes v0.2
cd calcapp && git switch -C main p7-start && git tag v0.1 && npm ci && npm run test:run
# your GSE-One profile
cp ../calcapp-before-p7/.gse/profile.yaml .gse/
for t in $(git tag -l 'p7-branch/*'); do git branch -f "${t#p7-branch/}" "$t"; done
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) && gh repo rename calcapp-before-p7 -R "$r" --yes
gh repo create calcapp --public --source=. --remote=mine && git push mine --all && git push mine --tags
# your-login/calcapp
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)
gh repo set-default "$r" && gh label create gse-advisor --color 5319E7
# invites the trainer
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"
```

Then `cd ~/ai4se/calcapp && opencode`, and `/gse-go` (not `/gse-resume`, see below). Edge cases:
- `calcapp-before-pN` already exists on GitHub (a second restart from the same tag): the rename and the creation fail with a visible message: raise your hand.
- The trainer's invitation does not follow a renamed repository: the block invites the trainer again on the new `calcapp`.
- `calcapp-before-pN` already exists as a folder: `mv` puts `calcapp` inside it; nothing is lost.
- After a `p7-start` restart, `/gse-deliver` may find task folders missing at cleanup (they were not recreated): expected; `git worktree prune` clears them.

From `p3-start` on (day 3), GSE-One takes `main` as the reference: restart on `main`, not
on `mywork` — `git switch -C main p3-start` instead of `git checkout -b mywork j2-start`.
Exception, `p7-start`: the sprint work sits on the sprint branches, each saved by a tag
`p7-branch/<branch name>`. Restart with `git switch -C main p7-start` instead of the `git checkout -b` line,
then recreate the sprint branches (`/gse-deliver` then merges the sprint into `main`):

```sh
for t in $(git tag -l 'p7-branch/*'); do git branch -f "${t#p7-branch/}" "$t"; done
# the sprint branches are back
git branch --list 'gse/*'
```

Then copy your profile (below) and run `/gse-go`: the tag carries no checkpoint, so `/gse-resume`
answers "No checkpoint found"; `/gse-go` finds the next step of your sprint (fix, then delivery).

The tags `p5-start`, `p6-start`, `p7-start` and `p7-branch/*` carry no learner profile. Before `/gse-go`
(or `/gse-resume`), copy your own from your old folder (the blocks above do it): `cp ../calcapp-before-p5/.gse/profile.yaml .gse/` (or `p6`, `p7`).
Otherwise GSE-One asks you the profile questions again.

The half-day sheet says which tag to use; `git fetch --tags && git tag` lists them all.
Keep your old folder (`~/ai4se/calcapp-old` on day 2, `~/ai4se/calcapp-before-pN` from day 3): nothing is deleted, you can compare later. The tutor
window already sees it, as everything under `~/ai4se`.

## GSE-One: stopping and resuming

- `/gse-pause` — commits pending work and saves a checkpoint (where you are, what is
  pending). Use it before a break, at the end of the day, or before changing machine.
- `/gse-resume` — reloads the last checkpoint and tells you where you were.
- `/gse-status` — shows the current sprint, activity and next step at any time.

Reference: spec § 12.5 — Checkpoint Format; activities `pause.md` and `resume.md`
(see [gse-guide](gse-guide.md)).

## GSE-One backup tags

Before risky git operations (merges, branch deletions) GSE-One creates tags named
`gse-backup/…` (for example `gse-backup/sprint-01-pre-main-merge`).

- List them: `git tag -l 'gse-backup/*'`
- Pick one from the list: `TAG=gse-backup/sprint-01-pre-main-merge` (change it to the one you want)
- Look at it without changing anything: `git log --oneline -5 "$TAG"`
- Restore safely **on a new branch** (your current branch is untouched):
  `git switch -c recover-1 "$TAG"`

Never use `git reset --hard` or delete branches to "clean up": call the trainer instead.
Reference: spec § 10.6 — Safety and Recovery.

## "The agent went off track" — 6 steps, in order

This is the section « When the agent drifts » of your orientation page. Stop at the first step that solves it.

1. **Discuss** — at the next Gate, choose *Discuss* instead of approving; say what you
   expected and ask the agent to explain its plan.
2. **`/gse-status`** — check where GSE-One thinks you are (activity, sprint, pending
   steps). Mismatches usually explain odd behaviour.
3. **Refuse the change** — reject the proposal at the Gate, or tell the agent "do not
   apply this; undo your last change" and check with `git status` / `git diff`.
4. **`/gse-pause` then `/gse-resume`** — saves state and reloads it cleanly; this also
   resets a confused conversation (start a new opencode session in between if needed).
5. **Restore a backup tag** — `git tag -l 'gse-backup/*'`, then
   `TAG=` the one you pick, then `git switch -c recover-1 "$TAG"` (see above).
6. **Call the trainer** — raise your hand; do not type more commands meanwhile.

You can ask your tutor window at any step: it reads your `git status`, `git log` and
`.gse/` state and tells you which step fits.

## Your project: something is missing (git, GitHub, .env, card, GSE-One, trainer)

In your project folder: `~/ai4se/ai4se-kit/tutor check`. It changes nothing and prints one line per check: `OK`, or `TO DO` with the exact command that fixes it. Run each fix, then the check again, until the last line says `All OK.` For the label and the trainer lines, `~/ai4se/ai4se-kit/tutor invite` does both fixes in one command.

## Pushing CalcApp to your GitHub fails

- `remote mine already exists` (you ran the commands twice): `git remote remove mine`, then run them again.
- Your company account forbids public repositories: create it private, `gh repo create calcapp --private --source=. --remote=mine`, then on GitHub, Settings → Collaborators → add `nicolasguelfi`.
- git asks for a password: `gh auth login`, then `gh auth setup-git`, then push again.
- github.com is blocked by your company network: use another network (for example your phone's hotspot) or raise your hand.

## gh is too old (gh label, gh repo set-default: unknown command)

Ubuntu's own `gh` package is too old for the course (Ubuntu 22.04 ships 2.4; the course needs 2.21 or more). Install GitHub's own package — it upgrades the old one, and your login is kept:

```bash
# Windows (WSL) | Ubuntu: GitHub's own package (Ubuntu's gh is too old)
sudo mkdir -p -m 755 /etc/apt/keyrings
wget -qO- https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null
sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y
gh --version
```

macOS: `brew upgrade gh`. Then run the failed command again.

## The tutor window itself does not work

1. Close it and reopen it: `~/ai4se/ai4se-kit/tutor`.
2. Update the kit: `~/ai4se/ai4se-kit/tutor update`.
3. Check the machine: `sh ~/ai4se/ai4se-kit/check-learner.sh`.
4. Still broken → raise your hand (and keep working with the half-day sheet meanwhile:
   everything the tutor knows is in `~/ai4se/ai4se-kit/syllabus/`).

## When to go straight to the trainer

Do not spend time on these — raise your hand:
- model key or quota problems (errors about credits, authentication, rate limits);
- anything about the deployment server or its credentials;
- a machine problem still there after two exchanges with the tutor window;
- work you think you have lost (do not run more git commands first);
- anything personal.
