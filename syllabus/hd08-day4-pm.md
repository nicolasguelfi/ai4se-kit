# HD08 — Day 4 afternoon: deliver and capitalise; frame your mini-project

*AI for Software Engineering (AI4SE), edition 2 — Friday 4 December 2026, 13:15-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 4 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:15 | 75 | Delivery, maintenance, capitalisation (theory 9, GSE-One 3, capitalisation commands 3, PRACTICE-20 Full cycle and continuity 60) |
| 14:30 | 15 | Debrief of the exercise |
| 14:45 | 15 | Break |
| 15:00 | 90 | Framing a project (theory 15, GSE-One 5, PRACTICE-21 project card 25, PRACTICE-22 start in Full mode 45) |
| 16:30 | 15 | Save both projects (last step of the « Start Your Mini-Project in Full Mode » sheet), then debrief and hands-up quiz, laptops closed |
| 16:45 | 15 | Buffer |

## Learning goals

At the end of this half-day you can:

1. Choose a merge strategy and justify it; say what a release is (tag, version number, change log).
2. Name the four kinds of maintenance, and run a short retrospective.
3. Close a GSE-One sprint end to end, and pick your work up again after a pause.
4. Frame a mini-project you can finish in a day and a half, and start it in Full mode, the cycle you ran on CalcApp.

## Delivery, maintenance, capitalisation

### Key ideas

**Bringing work to main.** Merge commit (every commit kept, plus a merge point: full history, but noisy), squash (the branch becomes one commit: clean main line, details lost), rebase (commits replayed on top of main: linear history, rewritten commits). No right answer: choose, and say why.

**A release** is a tag on the exact commit delivered, a version number MAJOR.MINOR.PATCH (Semantic Versioning: MAJOR breaks what users rely on, MINOR adds, PATCH fixes) and a change log written for the people who use it.

**Delivered is not finished** (ISO/IEC/IEEE 14764): corrective maintenance (fix a defect found in use), adaptive (follow a change of environment), perfective (improve), preventive (fix a weakness before it hurts). A program is read and changed far longer than it is written: write it for the next reader.

**Learn before the next cycle**: a retrospective (Derby & Larsen, 2006) asks what went well (keep it), what hurt (change it), and one action for the next cycle, with an owner. A lesson that is not written down is lost at the next session.

### How GSE-One solves it (concept only)

*The problem:* delivery is rushed, nobody knows what was shipped, and the lessons vanish with the session.

- `/gse-fix` fixes the findings you keep, each on its branch, starting with a failing regression test that reproduces the defect.
- `/gse-deliver`: the merge strategy is a Gate; a tag, a change log; no delivery over an open HIGH finding or untested requirement without your decision.
- `/gse-compound` captures lessons on three axes: the project, the method, your competencies.
- `/gse-pause` and `/gse-resume` keep the thread between sessions; `/gse-backlog` keeps ideas for later.

### Exercise — Full Cycle and Continuity (about an hour)

*Delivery, maintenance, capitalisation*

**Goal:** Close the sprint loop, and know how to pick your work up again.

**Steps:**

1. Choose the 2 findings you fix first. Ask opencode: « In my project ~/ai4se/calcapp, list the review findings of my sprint that are still open, with their severity, and tell me which two you would fix first and why. » **Your own choice:** your review and your triage of this morning are not your neighbour's.
2. `/gse-fix`: at its first Gate (the fix plan), keep only your 2 findings. Regression test first: read the test it commits alone (commit `gse(…/test)`) and check that it fails for the reason of the finding (e.g. an amount of -5 is accepted and saved). Then ask opencode: « Why did you write the test before the fix, and what does this test protect CalcApp from in the next sprints? »
3. A task whose findings you did not fix stays « fixing », and `/gse-deliver` stops on it. Either run `/gse-fix` on it, or choose « Override — deliver anyway » and give a one-sentence reason (recorded as a DEC-, listed in the release notes). A HIGH finding left open needs « Accept the risk » (also a DEC-). Before deciding, ask opencode: « In my project ~/ai4se/calcapp, for each review finding still open, what would a CalcApp user see if I delivered with it? » **Your own decision:** for each finding, one sentence of reason.
4. `/gse-deliver --dry-run` first: read the merge plan (nothing changes). Then `/gse-deliver`: it shows a map of its steps, then stops at Gates. It asks how to bring in each task (one step per task is proposed), then how to bring the sprint into main. Before the main one, ask opencode: « In my project ~/ai4se/calcapp, what would the history of main look like with each option of this Gate, for my sprint? » Then choose (not « defer »: no v0.2). **Your own decision:** justify your choice in one sentence and note it in the tracking sheet.
5. `/gse-compound`: read the lessons it captured in the capitalisation file (`compound.md`) and ask opencode: « Which lessons did you keep from my sprint, and on what evidence? » **Yours alone:** `/gse-compound` proposes lessons; keep, change or refuse one, and say why (e.g. « keep: check the edge cases, such as an amount of 0, at `/gse-tests --strategy` »).
6. `/gse-health`: compare with the numbers you noted this morning in the tracking sheet. Ask opencode: « Compared with this morning, which health dimension changed most, and which of today's actions explains it? » **Your own answer:** your scores are not your neighbour's.
7. Continuity: note an idea with `/gse-backlog` (ask opencode to add it to the pool, e.g. « filter the expenses by category »); **Yours alone:** the idea. Then `/gse-pause`, `/exit`, `opencode` (in `~/ai4se/calcapp`), `/gse-resume`: does it tell you where you were? If it offers to go on: answer **« Stop here, I continue in the next practice. »**

**Done when:** `/gse-deliver` has tagged v0.2; your lesson is in the capitalisation file; `/gse-resume` tells you where you were.

**Mid-point:** The delivery is done.

**If stuck:** Your tutor window → restart from the tag `p7-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Finished early? Choose one. **Either** a mini sprint 2 on CalcApp, with one task only: `/gse-plan --strategic` (take one task from your backlog), then `/gse-reqs`, `/gse-tests --strategy`, `/gse-produce`, `/gse-review`. About 30 minutes; do not start a second task. When the trainer closes the practice: task finished → `/gse-deliver`; not finished → `/gse-pause`. Then `git push mine --all && git push mine --tags`. **Or** run `/gse-compound --axis methodology` and write one methodology feedback (axis 2: what GSE-One could do better), then `/gse-integrate --dry-run` to see where each lesson would be routed.

**Debrief:** What did the agent keep as a lesson, and what would you have written? Did the health improve since this morning?

**What to remember:**

- No delivery over a serious (HIGH) finding, or an unfixed task, without your recorded decision.
- The merge strategy shapes the history of main: choose it and say why.
- /gse-compound turns the sprint into lessons for the next one.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 10.4 — Merge Strategy (Gate Decision)`; `§ 10.6 — Safety and Recovery`; `§ 3.9 — Capitalization`; `§ 12.3 — Unified Backlog`. Glossary: merge strategy, release, change log, maintenance, retrospective.

## Framing a project

### Key ideas

**Your mini-project.** Frame a small project of your own and drive it with GSE-One, end to end. "Professional" does not mean big; it means the method: plan before you build (`/gse-plan`), requirements with testable acceptance criteria before code (`/gse-reqs`), code and tests on a branch per task (`/gse-produce`), a review before you deliver (`/gse-review`, `/gse-deliver`).

**Small enough to finish**: one user (a real person you can picture), one problem (in one sentence), 2-4 requirements (the smallest product that solves it — a minimum viable product, Ries 2011), what is out of scope written in the backlog, and three milestones: card validated today; on day 5, your current sprint delivered and pushed before the day review (16:00); your last sprint delivered at the closure, 15:00 on day 6.

**The rules.** Judged on the process, not on the size. Full mode, the cycle you ran on CalcApp, in short sprints: about 3 complexity points each (one to two hours), as many as your project needs — often 4 to 8; a sprint may deliver only the plan and the requirements, or one feature. One app, no multi-service infrastructure. One of the two course stacks: TypeScript (Vite + React + Node) or Python (FastAPI), with SQLite — each comes as a starter with its Dockerfile, ready for the course server. An existing project: one small change, with `/gse-go --adopt`. Public, so the course server can deploy it; client or confidential code: not deployed, shown on your laptop (server rules: `syllabus/deploy-target.md`). Demo on day 6: problem, product, one GSE-One moment, then your review — about 11 minutes.

**Your trainer as advisor.** Push, and the trainer reads your repository during the sprints and in the evening. Advice comes as a GitHub issue labelled `gse-advisor`; it never touches your files. `/gse-plan` opens each sprint with one question: accept, keep for later, or decline with a reason — GSE-One answers on the issue. The advisor advises; you decide.

**Need inspiration?** Shift planner (scheduling for a small team, flags conflicts) · recipe keeper (ingredient search, shopping list) · inventory tracker (low-stock alerts) · study buddy (flashcards with spaced repetition) · incident logger (severity, resolution time). Sparks, not assignments.

### How GSE-One solves it (concept only)

*The problem:* a full method on a one-day project looks too heavy; no method lets the scope explode.

- Full mode, the cycle you ran on CalcApp: plan → requirements → (design if needed) → tests → production → review → (fix if needed) → delivery → capitalisation.
- At the mode Gate, `/gse-go` proposes Lightweight for a small project: in this course, choose Full.
- Short sprints keep it light: about 3 points each; a sprint may deliver only some artefacts (the plan and the requirements, or one feature).
- The sprint has a complexity budget: what does not fit goes to the backlog.
- `/gse-go --adopt` brings an existing project under GSE-One without starting again.

### Exercise — Your Project Card (about 25 minutes)

*Framing a project*

**Goal:** A mini-project you can finish in a day and a half.

**Steps:**

1. Get the project card template, create the folder of your mini-project with the card in it, and start opencode there: `~/ai4se/ai4se-kit/tutor update` (it gets the project card template), then `mkdir -p ~/ai4se/miniproject/docs && cp ~/ai4se/ai4se-kit/syllabus/project-card-template.md ~/ai4se/miniproject/docs/project.md && cd ~/ai4se/miniproject && opencode`. GSE-One is not installed in this folder: type no /gse- command in this practice. Pick a subject. **Yours alone:** professional or personal; an existing project is allowed if you reduce it to one small change. Then paste this first prompt and complete the two « … »: « I am framing a mini-project. I must build and deploy it in a day and a half, in short sprints, with a method that I start later. Do not create or change any file except docs/project.md. Write no code, no package file and no project skeleton. Be my sparring partner: challenge the scope, ask me « why? », propose smaller variants. Constraints: one app, no multi-service infrastructure; it must run in one container on ARM64 with 512 MB (rules in ~/ai4se/ai4se-kit/syllabus/deploy-target.md); a demo of about 6 minutes. My interests and my work: … My idea: … (if I give no idea, propose three small ideas, each with one user and one problem, and tell me which one I can really finish). Fill docs/project.md following its headings (template: ~/ai4se/ai4se-kit/syllabus/project-card-template.md). Update the file each time we change something. »
2. Build the card with opencode, heading by heading: « User », « Problem », « Requirements » (2 to 4, one concrete example each), « Out of scope » (the backlog) and « Open questions ». CalcApp as a card: the user is a student who shares a flat; the problem is that she does not know where her month's money goes; the requirements are to add an expense (amount > 0, a non-empty category), to see the list and the total (42.50 Food + 7.50 Transport → total 50.00), and to keep the expenses after a reload; out of scope are accounts, currencies and charts; an open question is « is the total for this month or for all time? ». **Your own card:** your user and your problem are yours, not CalcApp's.
3. Fill « Technology » with one of the two course stacks — TypeScript (Vite + React + Node, SQLite) or Python (FastAPI, SQLite) —, « Demo » (the demo of about 6 minutes you will give) and « Milestones ». CalcApp: React + Vite + TypeScript; the demo adds two expenses, shows the total 50.00, reloads the page, shows one GSE-One Gate and tells one lesson. **Your own choice:** one of the two stacks; both deploy on the course server without any change.
4. Check your card against the mini-project rules: one app with no multi-service infrastructure, one of the two course stacks, an existing project reduced to one small change, a demo of about 6 minutes. Then discuss it with opencode: « Read docs/project.md and ~/ai4se/ai4se-kit/syllabus/deploy-target.md: my project must deploy on this course server (one container, ARM64, 512 MB). I have a day and a half, in short sprints of about 3 complexity points. Which of the two course stacks, TypeScript or Python, fits my project best? Does it have one user, one problem, 2 to 4 requirements a test can check, and one app? What would you cut or move to the backlog, and why? »
5. Ask « why? » at least once, until you understand its reasons. Then accept or refuse at least one of its suggestions and say why. **Your own decision:** an idea you cut is not lost: write it under « Out of scope », and it goes to the backlog in the next practice. Your card is the input of /gse-go in the next practice: it becomes your project intent (docs/intent.md), its « Out of scope » goes to the backlog, and its open questions are answered during the sprints.

**Done when:** The card is written in `~/ai4se/miniproject/docs/project.md`.

**If stuck:** `tutor update` fails, or the template file is missing → raise your hand. Otherwise: your tutor window → ask your neighbour to read your card → raise your hand.

**Going further:** Write the card of a smaller variant of your project (one user, one problem) and keep the one you can deliver by the closure on day 6.

**Debrief:** The trainer reads each card in one minute: "green" or "reduce".

**What to remember:**

- One user, one problem, 2 to 4 requirements a test can check.
- What is out of scope is written down: it goes to the backlog, not to the bin.
- A demo of about 6 minutes sets the size of the project.

### Exercise — Start Your Mini-Project in Full Mode (about 45 minutes)

*Framing a project*

**Goal:** Your mini-project started under GSE-One and validated by the trainer.

**Steps:**

1. In the terminal where opencode runs, type `/exit`. Then turn your project folder (created in the previous practice, it holds your card) into a git repository and create its GitHub repository: `mkdir -p ~/ai4se/miniproject && cd ~/ai4se/miniproject && git init`, then `echo .env >> .gitignore` (the course file you copy on day 5 must never reach GitHub) and `gh repo create miniproject --public --source=. --remote=origin` — public, because the course server deploys from GitHub and cannot read a private repository; client or confidential code is not deployed, you show it on your laptop. Send the repository address by a Teams direct message to the trainer or an e-mail to nicolas.guelfi@ros.lu. Existing project in a folder outside `~/ai4se`? Use that folder instead: `git init` only when it is not yet a git repository, `echo .env >> .gitignore`, and `gh repo create "$(basename "$PWD")" --public --source=. --remote=origin` only when it has no public GitHub repository of yours; then `~/ai4se/ai4se-kit/tutor add "$PWD"` there (`$PWD` = the current folder), and `/gse-go --adopt` instead of `/gse-go` in the next step.
2. Install GSE-One with the Phase 5 command: `curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh | GSE_PLATFORM=opencode sh`, then start `opencode` and type `/gse-go`; answer its profile questions as on CalcApp. As the folder has no code yet, GSE-One first asks what you want to build: answer « Read docs/project.md: it is my project card. » and correct its reformulation before you confirm; it writes `docs/intent.md` and turns it into first backlog items. Check that `docs/intent.md` takes the user, the problem and the requirements of your card. **Yours alone:** your project and your words; nobody else has the same intent.
3. At the mode Gate, GSE-One recommends Lightweight for a small project: choose option 2, « Use Full instead », the cycle you ran on CalcApp. Before you choose, ask opencode: « In my project ~/ai4se/miniproject, why do you recommend this mode, and what would Full mode make me do in my first sprint that this mode would skip? » After the Gate, `/gse-go` offers to go on (collect, assess, plan): answer « Stop here, I continue in the next practice. » Day 5 continues with `/gse-collect` and `/gse-assess`, then your first sprint opens with `/gse-plan --strategic`.
4. Check that the `.gse/` folder is committed: `git ls-files .gse` must list its files. If it lists nothing, ask opencode: « In my project ~/ai4se/miniproject, commit the `.gse/` folder and make sure `.gitignore` does not list it. » Never list `.gse/` in `.gitignore`: it is your project's memory, and what the trainer reads. Then copy the course server's rules into your project, so that GSE-One reads them in every later sprint: `mkdir -p docs && cp ~/ai4se/ai4se-kit/syllabus/deploy-target.md docs/ && git add docs/deploy-target.md && git commit -m "docs: course server rules"`.
5. Put every extra idea in the backlog, not in the plan: `/gse-backlog add` followed by the idea (on CalcApp it would be `/gse-backlog add Export the expenses to a CSV file`), then `/gse-backlog` to see it in the pool. Not sure? Ask opencode: « Is this idea needed for my demo of about 6 minutes, or can it wait in the backlog? Why? » **Your own decision:** your ideas come from the « out of scope » part of your card.
6. Show your card to the trainer when the trainer calls you: « green » or « reduce ». **Your own decision:** on « reduce », choose the requirement you cut and move it to the backlog with `/gse-backlog add`. From now on the trainer may leave you advice as GitHub issues labelled `gse-advisor`: GSE-One shows them when you open your next sprint (`/gse-plan`), and you decide — accept, keep for later, or decline with a reason.
7. Save the day: `/gse-pause` in each project, then push both — CalcApp: `cd ~/ai4se/calcapp && git push mine --all && git push mine --tags`; your mini-project: `cd ~/ai4se/miniproject && git push --all origin`.

**The trainer:**

- Collect every repository address (Teams direct message or e-mail).
- Check each repository: `gh repo view <address> --json visibility` says `PUBLIC`, and its `.gitignore` lists `.env`.
- Call each learner in turn and read their card: « green » or « reduce ».

**Done when:** `/gse-status` shows Full mode, the card is "green", the repository is pushed.

**If stuck:** Your tutor window → raise your hand.

**Going further:** Ask the agent what Lightweight mode would leave out of your project compared with Full mode, and note in your card which of those steps matters most to you.

**Debrief:** Push both repositories (CalcApp and your project) — from now on, before each break; hands-up quiz.

**What to remember:**

- The same cycle as on CalcApp: Full mode, chosen at the Gate.
- The .gse/ folder is committed: it is your project's memory, and what the trainer reads.
- Save the day in both projects: /gse-pause, then push.

### Frequent errors

- A project for "everyone" with ten features → one user, one problem, 2-4 requirements; the rest in the backlog.
- The mini-project folder outside `~/ai4se` → the tutor window cannot read it: in that folder, `~/ai4se/ai4se-kit/tutor add "$PWD"`.
- Client code pushed to a public repository → make it private at once (`gh repo edit --visibility private --accept-visibility-change-consequences`); it is not deployed, you show it on your laptop.

### Links

GSE-One: `§ 3.1 — Orchestration & Session` (`/gse-go`, `--adopt`); `§ 8 — Complexity Budget`. Glossary: mini-project, minimum viable product, modes, backlog.

## Hands-up quiz

1. 100 % coverage: are the tests good? — *Not necessarily: coverage says what ran, not what was checked.*
2. The CI is red after your push. What do you do first? — *Read which step failed, fix it on your branch, push again — before anything else.*
3. Squash or merge commit: which keeps every step? — *The merge commit; squash keeps one commit per branch.*
4. A new browser version breaks the app: which kind of maintenance? — *Adaptive maintenance.*
5. Your mini-project in one sentence? — *One user, one problem — if it takes more, reduce.*

Before you leave: both projects are saved by the last step of the « Start Your Mini-Project in Full Mode » sheet (`/gse-pause` in each; CalcApp pushed to `mine`, your mini-project to `origin`).

## References

Derby, Larsen (2006), *Agile Retrospectives*. · ISO/IEC/IEEE 14764:2022, *Software maintenance*. · Preston-Werner (2013), *Semantic Versioning 2.0.0*. · Ries (2011), *The Lean Startup*.
