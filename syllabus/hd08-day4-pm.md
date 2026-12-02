# HD08 — Day 4 afternoon: deliver and capitalise; frame your mini-project

*AI for Software Engineering (AI4SE), edition 2 — Friday 4 December 2026, 13:15-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 4 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:15 | 75 | Delivery, maintenance, capitalisation (theory 9, GSE-One 3, capitalisation commands 3, exercise 60) |
| 14:30 | 15 | Debrief of the exercise |
| 14:45 | 15 | Break |
| 15:00 | 90 | Framing a project (theory 15, GSE-One 5, project card 25, start in Full mode 45) |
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

1. `/gse-fix` on 2 findings, regression test first.
2. Every finding still open needs a decision: fix it, refuse it, or accept it as a known limit (GSE-One records each decision). `/gse-deliver` refuses a task that still has open findings with no decision.
3. `/gse-deliver`: choose the merge strategy at the Gate and justify it.
4. `/gse-compound`: read the lessons captured, add your own.
5. `/gse-health`: compare with this morning.
6. Continuity: note an idea with `/gse-backlog`; `/gse-pause`, `/exit`, `opencode` (in `~/ai4se/calcapp`), `/gse-resume`.

**Done when:** `/gse-deliver` has tagged v0.2; your lesson is in the capitalisation file; `/gse-resume` tells you where you were.

**Mid-point:** The delivery is done.

**If stuck:** Your tutor window → restart from the tag `p7-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Run `/gse-compound` and write one methodology feedback (axis 2: what GSE-One could do better), then `/gse-integrate --dry-run` to see where each lesson would be routed.

**Debrief:** What did the agent keep as a lesson, and what would you have written? Did the health improve since this morning?

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 10.4 — Merge Strategy (Gate Decision)`; `§ 10.6 — Safety and Recovery`; `§ 3.9 — Capitalization`; `§ 12.3 — Unified Backlog`. Glossary: merge strategy, release, change log, maintenance, retrospective.

## Framing a project

### Key ideas

**Your mini-project.** Frame a small project of your own and drive it with GSE-One, end to end. "Professional" does not mean big; it means the method: plan before you build (`/gse-plan`), requirements with testable acceptance criteria before code (`/gse-reqs`), code and tests on a branch per task (`/gse-produce`), a review before you deliver (`/gse-review`, `/gse-deliver`).

**Small enough to finish**: one user (a real person you can picture), one problem (in one sentence), 2-4 requirements (the smallest product that solves it — a minimum viable product, Ries 2011), what is out of scope written in the backlog, and four milestones: card validated today; on day 5, plan and requirements validated between 15:15 and 16:15, then your sprints of the day delivered by 16:15; your last sprint delivered at 11:30 on day 6.

**The rules.** Judged on the process, not on the size. Full mode, the cycle you ran on CalcApp, in short sprints: about 3 complexity points each (one to two hours), as many as your project needs — often 4 to 8; a sprint may deliver only the plan and the requirements, or one feature. One app, no multi-service infrastructure. A deployable technology, or your own Dockerfile. An existing project: one small change, with `/gse-go --adopt`. Private repository allowed: no client code on a public one. Demo on day 6: problem, product, one GSE-One moment, one lesson — 5 to 7 minutes.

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

1. Pick a subject: professional or personal. An existing project is allowed if reduced to one small change.
2. Fill one page: the user, the problem, 2 to 4 essential requirements, what is out of scope (backlog).
3. Add the technology (deployable, or with your own Dockerfile) and the 5-7 minute demo you will give.
4. Check it against the mini-project rules on the slide.

**Done when:** The card is written in the project repository (`docs/project.md`).

**If stuck:** Your tutor window → ask your neighbour to read your card → raise your hand.

**Going further:** Write the card of a smaller variant of your project (one user, one problem) and keep the one you can deliver by day 6, late morning.

**Debrief:** The trainer reads each card in one minute: "green" or "reduce".

### Exercise — Start Your Mini-Project in Full Mode (about 45 minutes)

*Framing a project*

**Goal:** Your mini-project started under GSE-One and validated by the trainer.

**Steps:**

1. Create the project folder, `git init`, and its GitHub repository. Private? Invite the trainer to read it: on GitHub, Settings → Collaborators → add `nicolasguelfi`. Send the repository address to the trainer by a Teams direct message to the trainer or an e-mail to nicolas.guelfi@ros.lu. The trainer may leave you advice as GitHub issues labelled `gse-advisor`: GSE-One shows them when you open your next sprint (`/gse-plan`), and you decide — accept, keep for later, or decline with a reason.
2. Install GSE-One in the folder; run `/gse-go` and choose Full mode, the cycle you ran on CalcApp (for a small project it proposes Lightweight: choose Full at that Gate). Commit the `.gse/` folder (never list it in `.gitignore`): it is your project's memory, and what the trainer reads.
3. Put every extra idea in the backlog, not in the plan.
4. Folder outside `~/ai4se`? In that folder, run `~/ai4se/ai4se-kit/tutor add "$PWD"` (`$PWD` = the current folder).
5. Show your card to the trainer: "green" or "reduce".
6. Save the day: `/gse-pause` in each project, then push both — CalcApp: `git push mine --all && git push mine --tags`; your mini-project: `git push --all origin`.

**Done when:** `/gse-status` shows Full mode, the card is "green", the repository is pushed.

**If stuck:** Your tutor window → raise your hand.

**Going further:** Ask the agent what Lightweight mode would leave out of your project compared with Full mode, and note in your card which of those steps matters most to you.

**Debrief:** Push both repositories (CalcApp and your project) — from now on, before each break; hands-up quiz.

### Frequent errors

- A project for "everyone" with ten features → one user, one problem, 2-4 requirements; the rest in the backlog.
- The mini-project folder outside `~/ai4se` → the tutor window cannot read it: in that folder, `~/ai4se/ai4se-kit/tutor add "$PWD"`.
- Client code pushed to a public repository → create the repository private.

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
