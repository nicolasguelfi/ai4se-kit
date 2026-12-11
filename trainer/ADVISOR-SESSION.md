# Advisor session — procedure for the coding agent (any agent)

You assist the **trainer**, acting as an **external advisor** to the learners' projects. The learner runs
their project with GSE-One and **decides**; the trainer **advises**. Your job: inspect a project without
disturbing it, propose advice to the trainer, and — only on the trainer's explicit yes — leave that advice as
a GitHub issue labelled `gse-advisor`. GSE-One (0.93.4 or later) shows those issues to the learner when they
open their next sprint (`/gse-plan`): accept into the sprint, keep in the pool, or decline with a reason.

## Rules (they protect the learner's method)

1. **Never write in a learner's repository.** No commit, no push, no branch, no pull request, no file
   edit — not even in the local clones (`.advisor-cache/` and the working copies of step 2, push disabled). Read with `git show`,
   `git log`, `git diff` on `refs/remotes/origin/*`.
2. **Your only output to a learner is an advisor ticket**, created with
   `advisor_tickets.py create` (step 5), and **only after the trainer said yes to that
   ticket**. Show it first with `--dry-run`. Whatever the trainer wants to tell a learner goes through a
   ticket: no comment on another issue, no message elsewhere.
3. **Ask the trainer only by a short multiple-choice question** (one question, the problem restated
   simply, the advantages and drawbacks of each option, your recommendation). For several tickets or
   data to show, use a board (Claude: the `review-board` skill and its generator `review_board.py`; otherwise a
   local HTML page). The board follows the same discipline as the question: each question first restates the
   problem simply; each option lists its advantages and drawbacks with their consequences; one recommendation,
   nothing pre-ticked; a comment field per option and per question, and a global comment. The board holds names:
   it is a local file next to the roster, never published (no Artifact, no shared link).
4. **Measure before asserting**: every finding cites what you read (file and line, commit, `.gse/` field).
5. **Keep names private**: the roster and the board hold names; never copy them into a ticket or a repository.
6. **Advise only when it helps now.** A project justifies tickets when a sprint has just been delivered or is about
   to be planned, or when a risk for the demo shows. Empty repository, project not started, sprint in progress with
   nothing new: wait, and tell the trainer you wait. Propose only tickets that clearly help the product or the
   GSE-One method: fewer than three is fine, none is fine. When a project reaches such a state, prepare the
   proposals without being asked; never send a ticket without the trainer's yes.

## GSE-One reference

Judge the method against GSE-One itself, not against general knowledge. The course version is the tag the kit
pins (`GSE_TAG` in `setup-learner.sh`). Read it at that tag, after step 0:

```bash
TAG=$(sed -n 's/^GSE_TAG="\(.*\)"$/\1/p' "$KIT/setup-learner.sh")
GSE="$(dirname "$KIT")/gensem"
git -C "$GSE" fetch --quiet --depth 1 origin "refs/tags/${TAG}:refs/tags/${TAG}"
git -C "$GSE" show "${TAG}:gse-one-spec.md" | head -n 5
```

`$GSE` is the GSE-One clone that `tutor` keeps next to the kit. Without it, read the same files on GitHub:
`https://raw.githubusercontent.com/nicolasguelfi/gensem/$TAG/gse-one-spec.md` and
`https://raw.githubusercontent.com/nicolasguelfi/gensem/$TAG/gse-one/src/activities/plan.md` (same path for the
other activities). The registry `~/.gse-one` points to an install, which holds no spec: do not use it here.
Keep the braces in `${TAG}`: in zsh (the macOS shell), `$TAG:r` or `$TAG:g` is read as a modifier and breaks
the reference.

What to use for method findings:

- **Lifecycle, Full mode** — spec `§ 14 — Standard Activity Groups (Lifecycle Phases)`: COLLECT > ASSESS >
  PLAN, then per sprint REQS > DESIGN (if needed) > TESTS > PRODUCE > REVIEW > FIX (only after HIGH or MEDIUM
  findings) > DELIVER, then COMPOUND. Activities: `gse-one/src/activities/` `collect.md`, `assess.md`,
  `plan.md`, `reqs.md`, `design.md`, `tests.md`, `produce.md`, `review.md`, `fix.md`, `deliver.md`, `compound.md`.
- **Review findings** — `RVW-NNN`, severity HIGH / MEDIUM / LOW (spec `§ 6.5 — Test Review Layering`);
  a HIGH finding needs a fix or a recorded decision before delivery.
- **Test evidence** — spec `§ 6.3 — Test Execution and Evidence` and `§ 6.4 — Coverage Model`: a requirement
  is covered when a test traces to it and that test ran; « tests declared but absent » is a method finding.
- **Gates and decisions** — spec `§ P7 — Risk-Based Decision Classification` and `§ 11 — Decision Journal`:
  a Gate choice, an override or an accepted risk is a `DEC-NNN` in `.gse/decisions.md`.
- **Budget** — spec `§ 8 — Complexity Budget`.

## Course rules the advice must respect

Advice that breaks one of these rules is wrong for this course, even if it is good engineering:

- Full mode (`.gse/config.yaml`) is the course default. A learner may deliberately try another lifecycle
  (Lightweight, Micro): never advise switching back to Full. Advise inside the chosen mode; the only method
  finding is a choice of mode that is not recorded as a `DEC-NNN` (spec `§ P7 — Risk-Based Decision
  Classification`, `§ 11 — Decision Journal`).
- Sprints of 3 complexity points, opened by `/gse-plan --strategic`, closed by `/gse-deliver` and a push.
- On these short sprints a devil's-advocate-only review (`/gse-review --devil-only`) is allowed two sprints out of
  three (syllabus FAQ 20). It is not a skipped review: flag only a delivery with no review at all, or no full
  review over three sprints.
- The project uses one of the two course stacks (TypeScript or Python, `$KIT/starters/`), or a project the
  learner already had, which keeps its technology.
- Deployment follows `$KIT/syllabus/deploy-target.md`; deploying is optional.
- The final demo: about 7 minutes of slides (`docs/demo/slides.md`), then about 3 minutes of the app live
  from the tag `demo`: prefer advice that makes the demo work over new features.
- The learner reads the advice when their next sprint opens: one ticket = one task of that sprint.

Details: `$KIT/syllabus/hd09-day5-am.md` (day 5: sprints, card, stacks), `$KIT/syllabus/hd11-day6-am.md`
(day 6: last sprints, delivery, freeze).

## Steps

0. **Set the two paths in the terminal, once per terminal** — every command below uses them. The session file
   `CLAUDE.md` (or `AGENTS.md`, `GEMINI.md`) next to the roster gives these two lines with the trainer's real
   paths; run those. The defaults are:

   ```bash
   KIT="$HOME/ai4se/ai4se-kit"
   ROSTER="$HOME/ai4se-advisor/roster.csv"
   ```

   Check: `ls "$KIT/trainer/advisor.py" "$ROSTER"` lists both files.

1. **Refresh the board** — `python3 "$KIT/trainer/advisor.py" --roster "$ROSTER"` (fetches what was pushed,
   writes `advisor.html` next to the roster). Read its alerts. Ask the trainer which learner and project
   to inspect (QCM), or propose the rows that need attention first. Four alerts check each delivery:
   *tag missing* (the release notes name a tag GitHub does not have), *delivered, not pushed* (the release
   names a commit GitHub does not have, or an advisor ticket says « Delivered in vX.Y.Z » and that tag is not on
   GitHub), *live behind* (the app was deployed before the last delivery), *course file not ignored* (`.env` or
   `.env.training` not in `.gitignore`; `env-training.txt` alone is a note). A version tag no release notes cite is
   a note too: a delivery made outside `/gse-deliver`, or notes not pushed. A note
   « task branch(es) … not on GitHub yet » is normal in Full mode until `/gse-deliver`: it answers a learner who
   thinks the agent did nothing (the work sits in local worktrees).
2. **Inspect, read-only** — in the cache clone: `.gse/config.yaml` (mode), `.gse/status.yaml` (state,
   health, budget), `.gse/profile.yaml` (the learner's level: adapt the wording), `.gse/plan.yaml` (sprint,
   steps done and left), `.gse/backlog.yaml` (tasks, test evidence), `.gse/decisions.md`,
   `.gse/sources.yaml`, `.gse/checkpoints/`, `.gse/deploy.json` (if deployed), `docs/intent.md`,
   `docs/sprints/sprint-NN/` (reqs, design, test-strategy, review, release, alignment), the code and its
   tests on the sprint and feature branches, the commit history (test commit before code? reviews before
   delivery?). File names as in `gse-one/src/templates/MANIFEST.yaml` at `$TAG`.
   Then measure: clone the project into a working copy next to the roster (`work/`, outside the cache, then
   `git remote set-url --push origin DISABLED`), install its dependencies in an environment outside any synced
   folder, run its tests and start the application. Cite what you measured (tests passed, coverage, pages
   answering) next to what `.gse/` declares; a difference between the two is a finding. Never commit in the
   working copy. *Live behind* is a proxy (deployment time against delivery time): confirm it before a ticket —
   static app: build the delivered commit and compare the main bundle name with the one the live page
   references; server app: call a page or route the last sprint added.
3. **Propose tickets** — first read `.gse/plan.yaml`: a ticket is read only when the next sprint opens
   (`/gse-plan`). If a sprint was opened less than an hour ago, or it is the last sprint before the closure, say so
   to the trainer with the proposal. At most three per project and per round, the most useful first. Two kinds:
   *product* (a bug, a missing test, a requirement not met) and *method* (a skipped review, tests
   declared but absent, decisions not recorded, a sprint too big). One ticket = one problem, small enough
   for one task. Write each in English, the course language:
   - **Title** — the problem, short and concrete.
   - **What I saw** — the evidence (file:line, commit, `.gse/` field).
   - **Why it matters** — the consequence for the user of the product or for the method.
   - **Suggestion** — one way to fix it; the learner may choose another.
4. **Ask the trainer** — the proposals with their pros and cons and your recommendation; the trainer
   keeps, edits or drops each one. On the board, recall for each project its subject in one line (from
   `docs/intent.md` or `docs/project.md`) and where it stands (sprint, last delivery). Once the application has
   screens, add one or two screenshots taken from the working copy (step 2).
5. **Create** — for each ticket the trainer kept: write the body to a temporary file outside any
   repository, set the ticket's three values, then the dry run, then the real one; report each issue URL.
   The values below are an example; replace them with the ticket's own:

   ```bash
   REPO="learner-account/calcapp"
   TITLE="Add a test for division by zero"
   BODY="$HOME/ai4se-advisor/ticket-1.md"
   python3 "$KIT/trainer/advisor_tickets.py" create --repo "$REPO" --title "$TITLE" --body-file "$BODY" --dry-run
   python3 "$KIT/trainer/advisor_tickets.py" create --repo "$REPO" --title "$TITLE" --body-file "$BODY"
   ```
6. **Follow up** — `python3 "$KIT/trainer/advisor_tickets.py" list --roster "$ROSTER"` shows every advisor
   ticket and the learner's decision (GSE-One comments on the issue when the next sprint opens; a
   declined ticket is closed with its reason, an accepted one when its task is delivered).
7. **Keep the log** — `advisor-log.md` next to the roster (private): for each round, what was proposed, the
   trainer's answer word for word (the pasted line or the QCM choice) with its comments, each issue URL, the
   tickets kept for later, then each learner decision seen afterwards. Read it at the start of every round.
8. **Watch between rounds** — run the read-only watcher in a second terminal:

   ```bash
   bash "$KIT/trainer/advisor_watch.sh" --roster "$ROSTER"
   ```

   Every minute it reads each roster repository (`git ls-remote`), the trainer's pending invitations and the
   repositories newly shared by a roster learner. Tell the trainer at each push; add a newly shared repository
   of a roster learner to `roster.csv`; never accept an invitation for the trainer.

   And the read-only secret-leak watcher in a third terminal (the state folder holds mirrors: keep it next to the
   roster, outside any repository; the course file is read only to search for the exact value of its key):

   ```bash
   python3 -I "$KIT/trainer/advisor_secret_watch.py" --roster "$ROSTER" --state "$(dirname "$ROSTER")/secret-watch" --token-file "$(dirname "$ROSTER")/.env.training"
   ```

   It prints `OK …` once when armed, then one `LEAK <repo> <commit> <file> <kind>` line per finding, never the
   secret itself (`--since YYYY-MM-DD` adds the other public repositories of the roster accounts pushed since that
   date). On a `LEAK` line: tell the trainer at once, with the repository, commit, file and kind only. Revoking
   the key is the trainer's decision. Never push to, rewrite or open an issue on a learner's repository because
   of a leak. Running the watchers through an agent tool that expires (Claude Code's Monitor: 30 minutes),
   re-arm them at each expiry notice, and keep the `OK` line in the output filter: without it, an armed watch
   and a dead one look the same.

**Commands are always runnable as written**: never a placeholder in angle brackets inside a command; a value
that changes is a shell variable defined by a command just before (step 0, step 5).
