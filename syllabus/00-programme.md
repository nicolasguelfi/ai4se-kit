# AI4SE — Course programme (edition 2)

*"AI for Software Engineering" — six days in three blocks of two days:
Thu 26/11 and Fri 27/11, Thu 03/12 and Fri 04/12, Thu 10/12 and Fri 11/12/2026.*

This page is the map of the whole course: twelve half-days, **HD01** (day 1 morning) to
**HD12** (day 6 afternoon). Each half-day has its own sheet in this folder (`hdNN-….md`)
with explanations, exercise sheets, frequent errors and GSE-One references. Sheets are
published in phases: HD01-HD04 now, HD05-HD08 before day 3, HD09-HD12 before day 5.
Times are indicative: practice may run longer, and each day ends with a buffer.

Related pages: [glossary](glossary.md) · [FAQ](faq.md) · [recovery](recovery.md) ·
[where to find what in GSE-One](gse-guide.md) · [deploying your mini-project](deploy-target.md) ·
[project card template](project-card-template.md).

---

## Course goal

Learn to **build software with an AI coding agent without giving up engineering
discipline**: you stay the one who decides, the agent does the typing, and the files,
tests and git history prove what was done. Days 1-2 teach the discipline by hand; days 3-4
let a method (GSE-One) drive the same loop; days 5-6 apply everything to a small project
of your own, deployed and demonstrated.

## The six objectives — what you can check at the end of day 6

| When | You will be able to… | Observable as |
|---|---|---|
| Days 1-2 | **Drive a coding agent with discipline** | you give a precise task, read its plan, approve or refuse each action |
| Day 2 | **Plan, build, test and review a small app with an AI agent** | CalcApp v0.1: your plan, your tests, an AI review you triaged |
| Day 2 → | **Use git as your safety net** | commit, branch, compare, go back to a known-good tag |
| Days 3-4 | **Run a structured AI-assisted lifecycle with GSE-One** | requirements → plan → build → review → deliver, on CalcApp |
| Day 4 | **Measure quality instead of trusting the agent's word** | lint, tests and CI give a green/red signal you can check |
| Days 5-6 | **Ship and present a mini-project** | scope, short sprints, deployment, demo and final review |

These are abilities, not topics. The concepts (agent loop, plan, permissions, context
files) are the same in every coding agent: what you learn with opencode transfers.

## How the week works

- **Every topic is a cycle** (16 cycles): theory (the problem, and the
  solutions known in research and in practice) → *how GSE-One solves it* (one slide, concept
  only) → exercise → debrief. Days 1-2 by hand with opencode; GSE-One from day 3 afternoon.
- **Practice right after the theory.** At most 10 minutes of demo, then you do it. Every exercise follows
  the same sheet: *Goal* / *Steps* / **Done when** (something you can see, e.g.
  "`npm run test:run` shows 3 passing tests") / *Mid-point check* / **If stuck** / *Debrief*
  (5-10 min, two questions, compare with your neighbour).
- **Stuck? → your tutor window** (the right-hand terminal). The tutor is an AI assistant
  prepared by the trainer — not the trainer. It runs in its own opencode session, reads
  your course folders (never your secrets), never changes anything, gives the smallest
  next step and tells you when to call the trainer. Order when stuck: **tutor window →
  recovery tag → raise your hand.**
- **Keep the kit fresh.** At the start of every half-day: `~/ai4se/ai4se-kit/tutor update`.
- **Personal information for the trainer** (your repository addresses, your GitHub account) and your model key travel only by Teams direct message or e-mail (nicolas.guelfi@ros.lu) — never in a public issue.
- **Feedback any time** as a GitHub issue on `nicolasguelfi/gensem` with the label
  `ai4se-ed2`. The repository is public: never paste a key, a password, client code or
  personal data.
- **Daily buffer.** The last slot of each day is kept free to catch up, ask, finish.
- **Hands-up quizzes.** A few true/false questions at the end of a day. No grades — they
  show what to revisit. Attendance gives the certificate.
- **No homework.** Everything happens in the room; nothing is required between blocks.

## Tools

| Tool | Role in the course |
|---|---|
| **opencode 2** | the terminal coding agent used in every exercise (*plan* and *build* agents, Shift+Tab switches) |
| **A capped model key** | sent by the trainer on day 1, by Teams direct message or e-mail; one per learner, with a spending cap; never paste it anywhere else |
| **GSE-One** | the methodology plugin (days 3-6); commands in opencode are `/gse-go`, `/gse-status`, … |
| **git + GitHub** (`gh`) | safety net from day 2; your work is pushed to GitHub from day 3, before each break and every evening |
| **Node.js / npm** | runs CalcApp and its tests (Vitest) |
| **The course kit** | `~/ai4se/ai4se-kit`: tutor window, this syllabus, `check-learner.sh` |

## What you own at the end

Everything lives under **`~/ai4se`** — a plain folder (not a git repository) holding
sibling repositories, none nested in another:

| Folder | What it is |
|---|---|
| `~/ai4se/ai4se-kit` | this kit: tutor, syllabus (CC BY 4.0), scripts (MIT) |
| `~/ai4se/gensem` | GSE-One source at tag v0.93.7: spec, design, activities (read-only reference) |
| `~/ai4se/freeselfapp` | your day-1 vibe-coded prototype |
| `~/ai4se/calcapp` | CalcApp, from the starter to the GSE-One sprints, with its tags (`v0.1`, …) |
| your mini-project | your own project (may live elsewhere: in that folder, add it with `~/ai4se/ai4se-kit/tutor add "$PWD"`) |
| `.gse/` in each GSE-One project | the method's state: profile, plan, backlog, decisions, checkpoints |

You can keep and reuse all of it after the course; you will only need your own model key.

---

## HD01 — Day 1 morning (Thu 26/11): generative AI, vibe coding, tools

**Timing.** 09:00-12:15 (break 10:35-10:50).

| Time | Session |
|---|---|
| 09:00 | Welcome, round table, level check (show of hands) |
| 09:30 | What you will be able to do; how we work this week |
| 09:45 | Generative AI fundamentals + key notions 1-3 |
| 10:50 | From vibe coding to vibe engineering (acts I-III) |
| 11:35 | Act IV — tools; key notion 4: AI Act and practical rules |

**Goals.** Understand what a coding agent is and is not; know the limits that shape every
later exercise (no memory, cost, mistakes); know the rules about data and permissions.

**Key notions.**
- From LLM to agent: a model predicts text; an agent loops model → tool → result → model.
- The model has no memory: between sessions only files and git remember.
- Model families and your key: what the key gives you; tokens = cost.
- Vibe coding (accept unread AI code) vs vibe engineering (same tools, with discipline).
- Autonomy levels: from autocomplete to autonomous agents; you choose what the agent may do.
- opencode: the course tool — open source, terminal, provider-agnostic; other tools and local LLMs.
- MCP: a standard way to plug external tools and data into an agent.
- AI Act and practical rules: what never goes into a prompt; which permissions to give an agent.

**Activities.** Round table; short demos; show-of-hands level check. No installation yet.

**Artefacts produced.** None on disk — your notes.

**Commands met.** `opencode` (shown in demo only).

**Recovery tag(s).** None.

**Sheet.** [`hd01-day1-am.md`](hd01-day1-am.md) (available).

---

## HD02 — Day 1 afternoon (Thu 26/11): installation, FreeSelfApp

**Timing.** 13:15-17:00 (break 15:15-15:30).

| Time | Session |
|---|---|
| 13:15 | Installation in the room (75 min) |
| 14:30 | FreeSelfApp: a prototype by prompting only — v1, the client's feature, a 6-minute presentation |
| 15:15 | Break |
| 15:30 | Presentations: 6 minutes each, screen shared on Google Meet |
| 16:30 | Questions on any project |
| 16:50 | Wrap-up and hands-up quiz; day 2 preview |

**Goals.** A working machine (all checks green); feel vibe coding first-hand, so that
day 2 can show what discipline changes.

**Key notions.**
- Installation order matters: opencode 2 before GSE-One (the installer detects the version).
- The model key is a secret: `opencode auth login` stores it; never in a file, a prompt or an issue.
- The tutor window: a second terminal with its own opencode session, read-only.
- GitHub account + `gh auth login`: needed from day 3 to push your work.
- A commit is a save point you can return to.

**Activities.**
- Installation steps: terminal, Node.js, opencode 2, model key, course kit + tutor,
  GSE-One in a test folder, GitHub + `gh auth login`, git identity, final check.
- FreeSelfApp: a small personal web app (ideas: recipe finder, habit tracker, movie
  watchlist — or your own, with made-up data), "no rules, no plan — on purpose", in three
  iterations: v1, one more feature the client asks for, a 6-minute presentation made by opencode.
  *Done when:* v1 and the client's feature both run, `git log` shows 2+ commits, and your presentation opens in the browser.

**Artefacts produced.** `~/ai4se/ai4se-kit`, `~/ai4se/gensem` (v0.93.7),
`~/.config/ai4se/tutor-paths`, `~/ai4se/gse-check` (test install of GSE-One),
`~/ai4se/freeselfapp` with 2+ commits and your presentation, your notes.

**Commands met.**
`git clone https://github.com/nicolasguelfi/ai4se-kit ~/ai4se/ai4se-kit && sh ~/ai4se/ai4se-kit/setup-learner.sh` ·
`opencode --version` · `opencode auth login` · `opencode auth list` ·
`curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh | GSE_PLATFORM=opencode sh` ·
`gh auth login` · `git config --global user.name / user.email` ·
`sh ~/ai4se/ai4se-kit/check-learner.sh` · `~/ai4se/ai4se-kit/tutor` · `git init` ·
`git add` · `git commit`.

**Recovery tag(s).** None — FreeSelfApp is free work; if it breaks, start a new folder.
Installation problems → tutor window, then raise your hand.

**Sheet.** [`hd02-day1-pm.md`](hd02-day1-pm.md) (available).

---

## HD03 — Day 2 morning (Fri 27/11): CalcApp, git first, steering opencode, plan

**Timing.** 09:00-12:15 (break 10:45-11:00).

| Time | Session |
|---|---|
| 09:00 | Welcome, day 1 recap, "same tools, different discipline", the artefact chain |
| 09:15 | **Git first** on the CalcApp starter (35 min) |
| 09:50 | **Steering opencode**: 3 short demos, each followed by a try (55 min) |
| 11:00 | **Technical plan workshop** → your `docs/plan.md` |
| 11:30 | **CalcApp v0.1, part 1**: TDD with the AI on the first task of your plan |

**Goals.** Use git as a safety net before letting an agent touch code; give the agent a
readable project and precise context; plan before building; build test-first.

**Key notions.**
- CalcApp: a small budget tracker (React + TypeScript, Vitest), the running example of days 2-4.
- Working tree, staging area, commit; one branch per feature/task; `git restore` to undo.
- AI-readable project structure; `AGENTS.md` = the project's standing instructions for the agent.
- Context and `@file` mentions: give the agent exactly what it needs.
- *plan* agent (reads, proposes) vs *build* agent (edits) — switch with Shift+Tab.
- MCP and Context7 (`opencode mcp add`, written to `opencode.json`): up-to-date library docs for the agent.
- Atomic tasks with testable acceptance criteria; the plan is yours, not the agent's.
- TDD with an AI: red (failing test), green (make it pass), mutant test (break the code: does a test catch it?).

**Activities.**
- Git exercise (15 min): clone at `j2-start`, branch `feat/hello`, commit, break a file,
  restore. *Done when:* `git log --oneline` shows your commit on `feat/hello` and `git status` is clean.
- Three tries: write rules in `AGENTS.md`; give context with `@file`; plan then build.
- Plan workshop (30 min): elicit requirements with the *plan* agent, split into 5-8 atomic
  tasks, one marked `[next]`. *Done when:* `docs/plan.md` is committed as "docs: v0.1 plan".
- Build part 1 (45 min): first task of your plan, on its own branch, test first.

**Artefacts produced.** `~/ai4se/calcapp` on branch `mywork`, `AGENTS.md`,
`docs/plan.md`, first `feat/…` branch with tests.

**Commands met.** `git clone` · `git checkout -b mywork j2-start` · `npm ci` ·
`npm run test:run` · `git status` · `git diff` · `git add` · `git commit` · `git switch -c` ·
`git restore` · `git log --oneline` · `git branch` · in opencode: Shift+Tab, `@file`, `/init`.

**Recovery tag(s).** `j2-start` (start of the day). Restart:
`cd ~/ai4se && git clone https://github.com/nicolasguelfi/calcapp-starter calcapp-restart && cd calcapp-restart && git checkout -b mywork j2-start && git merge origin/main && npm ci && cd ~/ai4se && test ! -e calcapp-old && mv calcapp calcapp-old && mv calcapp-restart calcapp` (first: `/exit` in opencode, Ctrl+C in the `npm run dev` terminal; your old work stays in `~/ai4se/calcapp-old`; if that folder already exists, the line stops: raise your hand).
If your plan does not work out, the starter has a fallback example: `docs/plan-example.md`.

**Sheet.** [`hd03-day2-am.md`](hd03-day2-am.md) (available).

---

## HD04 — Day 2 afternoon (Fri 27/11): build, AI code review, ship v0.1, bridge to GSE-One

**Timing.** 13:15-17:30 (break 15:00-15:15).

| Time | Session |
|---|---|
| 13:15 | **CalcApp v0.1, part 2**: the next tasks of your plan |
| 14:30 | **AI code review**: what the AI sees and misses, review size, HIGH / MEDIUM / LOW triage |
| 15:15 | **Review of the day's diff**: AI review, triage, chosen fixes, README 80/20 |
| 16:15 | **Ship v0.1**: merge, tag `v0.1` |
| 16:30 | **Bridge to GSE-One**: today's manual loop next to the `/gse-…` commands; debrief; quiz |
| 17:00 | Buffer: catch-up, questions, tutor window |

**Goals.** Finish a working v0.1 by following your own plan; review AI-written code
critically; ship a tagged version; see which GSE-One commands automate the loop you ran by hand.

**Key notions.**
- One branch per task, test first, commit when green.
- Review size: small diffs get real reviews; one task at a time if the diff is long.
- Severity triage HIGH / MEDIUM / LOW — the same scale as GSE-One's review findings.
- At least one argued refusal: you do not apply every finding.
- README 80/20: the 20 % of documentation that answers 80 % of the questions.
- A tag marks a version you can always return to.
- The manual loop plan → tasks → test first → review → delivery maps to `/gse-plan`,
  `/gse-produce` (acceptance test first; `/gse-tests` in Full mode), `/gse-review`, `/gse-fix`, `/gse-deliver`.

**Activities.**
- Build part 2 (75 min): next tasks of your plan, one branch each, test first.
- Review exercise (60 min): AI review of `git diff j2-start`, triage, fix the chosen
  findings on a `fix/review` branch, update the README.
- Ship (15 min): merge into `mywork`, all tests green, `git tag v0.1`, then `main` takes `mywork` (GSE-One's reference from day 3).
- Bridge (30 min): the same loop, driven by GSE-One from day 3; hands-up quiz.

**Artefacts produced.** More `feat/…` branches, `fix/review` branch, updated `README.md`,
tag `v0.1` in `~/ai4se/calcapp`.

**Commands met.** `git diff j2-start` · `git diff j2-start --stat` · `git merge` ·
`git tag v0.1` · `git log --oneline --graph --decorate` · in opencode: `!git diff …`
(run a shell command from the prompt).

**Recovery tag(s).** `j2-part1` (end of the morning build, 13:15) and `j2-v0.1`
(v0.1 ready for delivery, 16:15).

**Sheet.** [`hd04-day2-pm.md`](hd04-day2-pm.md) (available).

---

## HD05 — Day 3 morning (Thu 03/12): software engineering concepts, requirements, qualities, verification

**Timing.** 09:00-12:30 (break 11:00), without laptops. Lunch 12:30-13:30.

| Time | Session |
|---|---|
| 09:00 | Welcome, recall of days 1-2 |
| 09:05 | **Software engineering concepts, defining your GenSEM** (75 min): why a method, evidence, risks, the landscape of methods; how GSE-One solves it; the Gate grid |
| 10:20 | **Requirements elicitation** (40 min) |
| 11:15 | **Non-functional requirements** (45 min) |
| 12:00 | **Verification and validation** (30 min) |

**Goals.** Understand why a method matters with a coding agent and what it must define;
elicit and write testable requirements; make qualities measurable; tell verification from
validation and design test cases.

**Key notions.**
- The centre of gravity moves from writing code to deciding, checking and maintaining it; perceived vs measured productivity.
- A GenSEM defines a lifecycle, artefacts, roles, decision rules, quality gates and learning.
- Elicitation techniques (interview, observation, workshop, questionnaire, walk-through, prototype); the user story as the sentence of a functional requirement (INVEST); Given / When / Then acceptance criteria; ambiguity.
- Non-functional requirements: ISO/IEC 25010:2023 quality model; Metric / Target / Measurement; trade-offs.
- Verification vs validation; test levels; test pyramid; equivalence classes and boundaries; the oracle problem.
- For each topic, the solution GSE-One chose (concept only): principles, lifecycle, modes Full / Lightweight / Micro, Gates and the 3-question grid.

**Activities.** No exercise this morning: the exercises of these four cycles are this afternoon (HD06) and tomorrow morning (HD07).

**Artefacts produced.** None: no laptop this morning.

**Commands met.** None: no laptop this morning.

**Sheet.** [`hd05-day3-am.md`](hd05-day3-am.md).

---

## HD06 — Day 3 afternoon (Thu 03/12): first use of GSE-One — discover, plan, requirements and design

**Timing.** 13:30-17:00 (break 15:25).

| Time | Session |
|---|---|
| 13:30 | **PRACTICE-11 Set Up CalcApp, then PRACTICE-12 — Discover GSE-One on your CalcApp** (65 min): the session opens with `tutor update`, the starter's last fix and your CalcApp pushed to your GitHub; then install it in the project, open your orientation page, `/gse-go`, profile, **Full** mode at the Gate, `.gse/`, a guardrail refusal |
| 14:35 | **PRACTICE-13 — Plan the sprint with GSE-One** (50 min): collect → assess → plan, validate at the Gate |
| 15:40 | **PRACTICE-14 — Requirements and design** (65 min): `/gse-reqs`, `/gse-design`, `/gse-preview`, traceability |
| 16:45 | Hands-up quiz, laptops closed (the day was saved by the last step of the requirements and design sheet) |

**Goals.** Use GSE-One on a real project; pass Gates with the grid (at least one change or
refusal per activity); obtain a validated plan, requirements and design, traced together.

**Key notions.**
- `.gse/` holds the project state: profile, status, backlog, plan.
- Gate discipline; guardrails (no commit on `main`).
- Sprint = a cycle sized by a complexity budget; `plan.yaml` as a living plan.
- REQ with Given / When / Then acceptance criteria, functional and non-functional; design decisions; preview; traceability REQ → design → task.

**Artefacts produced.** CalcApp repository on GitHub; `.gse/` in CalcApp, `.gse/plan.yaml`, `docs/sprints/sprint-01/reqs.md`,
`design.md`, `preview.md`, decisions in `.gse/decisions.md`.

**Commands met.** `gh repo create` · `/gse-go` · `/gse-status` · `/gse-plan` · `/gse-reqs` · `/gse-design` ·
`/gse-preview` · `/gse-pause` · `git push`.

**Recovery tag(s).** `p3-start` (CalcApp ready for GSE-One), `p5-start` (CalcApp with an approved plan).

**Sheet.** [`hd06-day3-pm.md`](hd06-day3-pm.md).

---

## HD07 — Day 4 morning (Fri 04/12): tests, production, review; measure quality

**Timing.** 09:00-12:15 (break 10:45).

| Time | Session |
|---|---|
| 09:00 | Agenda, then the session opens: `tutor update`, PRACTICE-15 Resume (`/gse-resume`), check the quality kit (CI + coverage, merged from the starter on day 2) |
| 09:15 | **PRACTICE-16 to 18 — Test strategy, production, review** (verification and validation in practice), one lesson before each: PRACTICE-16 your strategy first, then `/gse-tests`; PRACTICE-17 `/gse-produce`; after the break PRACTICE-18 `/gse-review` (80 min, then 30 min after the break) |
| 11:30 | Debrief: what you fix first, what you refuse |
| 11:45 | **Measuring quality** (30 min): lint, coverage, CI; PRACTICE-19 « Measure Your CalcApp » |

**Goals.** Let the method drive test strategy, production and review, checked against your
own strategy; read a review report critically; get an objective quality signal instead of
the agent's word.

**Key notions.**
- Test strategy before code, derived from the requirements; test evidence.
- PRODUCE works on a feature branch and runs the tests.
- Review findings RVW-… ranked HIGH / MEDIUM / LOW; at least one reasoned refusal.
- Lint, coverage and its limits, CI on every push; the health of the project.

**Artefacts produced.** Test strategy, tests and code on a feature branch, test reports,
`review.md`, a CI run on GitHub.

**Commands met.** `/gse-resume` · `/gse-tests` · `/gse-produce` · `/gse-review` ·
`/gse-health` · `npm run lint` · `npm run test:coverage`.

**Recovery tag(s).** `p6-start`.

**Sheet.** [`hd07-day4-am.md`](hd07-day4-am.md).

---

## HD08 — Day 4 afternoon (Fri 04/12): deliver and capitalise; frame your mini-project

**Timing.** 13:15-17:00 (break 14:45).

| Time | Session |
|---|---|
| 13:15 | **Delivery, maintenance, capitalisation**: theory, then **PRACTICE-20 — Full cycle and continuity** (fix, deliver, compound, health, pause/resume) |
| 14:30 | Debrief |
| 15:00 | **Framing a project**: theory, then **PRACTICE-21 — Your project card** |
| 15:45 | **PRACTICE-22 — Start your mini-project** in **Full** mode; the trainer validates each card ("green" or "reduce") |
| 16:30 | Save both projects (last step of the « Start Your Mini-Project » sheet), then debrief and hands-up quiz, laptops closed |
| 16:45 | Buffer |

**Goals.** Deliver a GSE-One sprint end to end; capitalise what you learned; frame a small
project that you can finish and demo in a day and a half.

**Key notions.**
- Delivery: merge strategy (a Gate), tag, changelog; no delivery over an open HIGH without your decision.
- Backup tags `gse-backup/…`; pause and resume; the backlog for later ideas.
- Capitalisation: project learnings, methodology feedback, competencies.
- Mini-project = one user, one problem, 2-4 requirements, short sprints in Full mode (about 3 points each, often 4 to 8; a sprint may deliver only some artefacts); one page: scope, milestones, demo.
- Your trainer as advisor: advice as a `gse-advisor` GitHub issue, read when each sprint opens (`/gse-plan`): accept, keep for later, or decline with a reason.
- Full mode, as on CalcApp: plan → requirements → (design if needed) → tests → production → review → (fix if needed) → delivery → capitalisation; `/gse-go` proposes Lightweight for a small project: choose Full.

**Artefacts produced.** Delivered sprint on CalcApp (tag, release notes, capitalisation),
mini-project repository with `.gse/` and its project card (`docs/project.md`).

**Commands met.** `/gse-fix` · `/gse-deliver` · `/gse-compound` · `/gse-health` ·
`/gse-backlog` · `/gse-pause` · `/gse-resume` · `/gse-learn` · `/gse-go` ·
`~/ai4se/ai4se-kit/tutor add "$PWD"` (in the mini-project folder, if it is outside `~/ai4se`).

**Recovery tag(s).** CalcApp: `p7-start`. Mini-project: `gse-backup/…` tags and `/gse-pause`
checkpoints (see [recovery](recovery.md)).

**Sheet.** [`hd08-day4-pm.md`](hd08-day4-pm.md).

---

## HD09 — Day 5 morning (Thu 10/12): deployment; your mini-project in short sprints

**Timing.** 09:00-12:15 (break 10:45-11:00). Lunch 12:15-13:15.

| Time | Session |
|---|---|
| 09:00 | Agenda; update the kit and GSE-One in each project (`tutor update`, `tutor gse`) |
| 09:05 | **Deployment** (30 min): from code to a service; how GSE-One deploys |
| 09:35 | The sprint session opens: back to your project (`/gse-resume`) |
| 09:45 | Your stack: choose it with opencode, start from it (`tutor stack`); an existing project keeps its technology |
| 10:00 | **PRACTICE-23 — Your mini-project in short sprints**: your trainer's advice, the plan, then the requirements (on two models: optional appendix **PRACTICE-27 — Compare two models**, hd12) |
| 11:00 | Your sprints go on, at your own pace |

**Goals.** Understand the path from code to a live service and what can go wrong on it;
run short sprints on your own project in Full mode, with your trainer's advice; optionally, compare two models with a grid rather than by feel.

**Key notions.**
- Code → build → image → container → address; build once, deploy the same image everywhere.
- Dockerfile = the recipe of the image (the CalcApp starter ships a tested one; GSE-One writes one only if it is missing).
- Configuration in environment variables; secrets never in git (`.env` ignored, `.env.example` committed); a leaked key is revoked.
- Build log vs runtime log; health check; healthy is not the right version; roll back first, debug after.
- Two course stacks, each a starter with its tests, Dockerfile and `STACK.md`: TypeScript (Vite + React + Node, SQLite) or Python (FastAPI, SQLite); an existing project keeps its technology and adds a deployment-contract requirement.
- Full-mode sprint, the CalcApp cycle; 3 points per sprint (set once in `.gse/config.yaml`, the default is 10), which may deliver only some artefacts (the first: often the plan and the requirements), opened by `/gse-plan --strategic`, closed by `/gse-deliver` and a push; extra ideas in the backlog.
- Advisor tickets (`gse-advisor` issues) decided when each sprint opens: accept, keep for later, or decline with a reason.
- Two models, one grid (optional appendix): number of requirements, testability, forgotten non-functional requirement, questions asked, cost — the structure, not the words.

**Activities.** Update the kit and GSE-One; choose your stack and start from it; short sprints on your mini-project (your trainer's advice, plan and requirements first, from 10:00);
optional appendix « Compare two models » (the same `/gse-reqs` on two models, during the first sprint, hd12). Deploying your project is an optional appendix (hd12), once you have delivered an increment
(see [deploying your mini-project](deploy-target.md)).

**Artefacts produced.** Mini-project `.gse/plan.yaml` and `docs/sprints/sprint-01/reqs.md`;
your comparison grid; your project started from its stack, tests green.

**Commands met.** `/gse-resume` · `/gse-plan` · `/gse-reqs` · `/gse-backlog` · `/models` (opencode) ·
`tutor update` · `tutor gse` · `tutor stack` · `git push --all origin`.

**Recovery tag(s).** None for the mini-project: it is your own. Stuck → tutor window
(project outside `~/ai4se`? in its folder, `~/ai4se/ai4se-kit/tutor add "$PWD"`), your orientation page (« When the agent drifts »), the trainer.

**Sheet.** [`hd09-day5-am.md`](hd09-day5-am.md).

---

## HD10 — Day 5 afternoon (Thu 10/12): your sprints go on; your day review

**Timing.** 13:15-17:00 (break 15:00-15:15).

| Time | Session |
|---|---|
| 13:15 | Your sprints go on, at your own pace (3 points, deliver, push) |
| 15:15 | Your sprints go on |
| 15:50 | Deliver your current sprint (`/gse-deliver`; « Deliver partial » for an unfinished task), then save the day: `/gse-pause`, `git push --all origin` |
| 16:00 | **Your day review**: each participant, about 7 minutes, 4 or 5 questions of your choice |

**Goals.** Keep a steady rhythm on your own project — 3 points, deliver, push — with everything that does not fit
in the backlog; deliver and save your day; tell what works, what is open and what the AI got wrong.

**Key notions.**
- Your rhythm, not a common milestone: each sprint 3 points, then `/gse-deliver` and a push; the next one at your own pace.
- Each task on its own branch; `/gse-tests` writes the test strategy, PRODUCE runs the tests, `/gse-review` reads the result.
- An unfinished task: « Deliver partial », the next `/gse-plan` offers it again.
- The trainer reads the pushed projects and may leave advice (`gse-advisor` issues) for a later sprint.
- Day review: your project (what works, sprints and points, a test, what is open, tomorrow) and you and the AI (a proposal accepted or changed, an advice, a mistake of the AI, what took time, the cost).

**Activities.** `/gse-produce` task by task, sprint after sprint; `/gse-deliver` of your current sprint and save the day
at 15:50; your day review from 16:00.

**Artefacts produced.** The day's sprints on `main`, each with its version tag; pushed repository.

**Commands met.** `/gse-tests` · `/gse-produce` · `/gse-review` · `/gse-fix` · `/gse-status` · `/gse-backlog` · `/gse-deliver` · `/gse-compound` · `/gse-pause` · `git push --all origin`.

**Recovery tag(s).** None for the mini-project; GSE-One backup tags `gse-backup/…` and
`/gse-pause` checkpoints (see [recovery](recovery.md)).

**Sheet.** [`hd10-day5-pm.md`](hd10-day5-pm.md).

---

## HD11 — Day 6 until the closure (Fri 11/12): your last sprints, deliver, freeze

**Timing.** 09:00-15:00 (break 10:30-10:45). Lunch 12:45-13:45.

| Time | Session |
|---|---|
| 09:00 | Agenda, then the session opens: **PRACTICE-24 — Your last sprints**, back to your project (`tutor update`, `/gse-resume`, then `/gse-plan --strategic`) |
| 09:15 | Your last sprints, at your own pace: 3 points, deliver, push |
| 10:45 | Your last sprints go on |
| 13:45 | Your last sprint goes on |
| 14:00 | The last task: hunt the empty shells, README project card with known limits and « Ethics and compliance » |
| 14:30 | **PRACTICE-25 — Deliver, then freeze**: `/gse-deliver`, tag `demo`, push |
| 14:50 | **PRACTICE-26 — Hand in your sessions**: `tutor sessions` in a plain terminal — **closure** at 15:00, then no more change |

**Goals.** Open each sprint with your trainer's advice; finish rather than start; deliver something that really
works and say honestly what is real and what is a placeholder.

**Key notions.**
- Each sprint opens with `/gse-plan --strategic`: your trainer's advice, the tasks not delivered, then 3 points.
- Delivery after `/gse-review`: a HIGH finding stops the merge until you decide.
- README = last task of your last sprint, through GSE-One. Empty shells: `NotImplemented`, `TODO`, buttons that do nothing.
- README project card: pitch, how to run it, live address, known limits, and « Ethics and compliance » — one line each on AI (AI Act risk level and transparency), personal data, licences, secrets.
- Closure: deliver, tag `demo`, push; then the freeze, no more change to the app's code. The delivered sprint is closed: `/gse-task` opens the next one (also after the course).

**Activities.** Your last sprints, each opened with your trainer's advice and closed with a delivery and a push;
the stub hunt and the README; deliver; tag `demo`.

**Artefacts produced.** Delivered mini-project on `main`; tag `demo` on GitHub; README with project card, known
limits and « Ethics and compliance ».

**Commands met.** `/gse-resume` · `/gse-plan` · `/gse-status` · `/gse-backlog` · `/gse-produce` · `/gse-review` · `/gse-deliver` · `/gse-task` ·
`git grep` · `git tag demo main` · `git push origin demo` · `git log --all --oneline -- .env`.

**Recovery tag(s).** None for the mini-project; GSE-One backup tags `gse-backup/…` (see [recovery](recovery.md)). After the closure, the tag `demo` is your demo fallback.

**Sheet.** [`hd11-day6-am.md`](hd11-day6-am.md).

---

## HD12 — Day 6 afternoon (Fri 11/12): demo and final review, closing

**Timing.** 15:00-17:00.

| Time | Session |
|---|---|
| 15:00 | **Your demo and final review**, in plenary: each participant, about 11 minutes |
| 16:30 | Open discussion: the training |
| 16:45 | Evaluation questionnaire (<https://www.dlh.lu/survey/start/cd539ce4-dceb-4c86-bc09-2518e38ac650>), then certificates and resources |

**Goals.** Show what you built and how; look back on your week and leave with one concrete step for Monday.

**Key notions.**
- Demo (about 6 minutes): the problem, the app live from the `demo` tag, one GSE-One moment.
- Review (about 4 minutes): 4 or 5 points, including ethics and rules, keep / change / drop, and your Monday-morning action.

**Activities.** Your demo and final review; open discussion; evaluation questionnaire (the course's main feedback
channel, together with the `ai4se-ed2` issues). Two optional appendices: **PRACTICE-27 — Compare two models** (during the first sprint) and **PRACTICE-28 — Deploy your project** (any time after you delivered an increment; CalcApp as fallback).

**Artefacts produced.** Your demo; certificate of attendance.

**Commands met.** `git switch --detach demo` (demo from the frozen version). Appendix: `/gse-deploy`, `/gse-deploy --logs`, `tutor data`.

**Recovery tag(s).** Demo from your `demo` tag if the latest version misbehaves.

**Sheet.** [`hd12-day6-pm.md`](hd12-day6-pm.md).
