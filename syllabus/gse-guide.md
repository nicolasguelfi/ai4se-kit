# Where to find what in GSE-One (v0.93.7)

GSE-One is the methodology plugin used from day 3. Its full source is cloned on your
machine at tag **v0.93.7** in **`~/ai4se/gensem`** (done by `setup-learner.sh`). It is a
reference: read it, never edit it — your projects use the installed copy, not this clone.

> **Command spelling.** Type the dash form: `/gse-go`, `/gse-status`, `/gse-reqs`, … —
> the course is written for opencode (`/gse-…`); other agents: see the slide "Written for opencode".

> **Size warning — for learners and for the tutor.** `gse-one-spec.md` is about **271 KB**
> and `gse-one-implementation-design.md` about **197 KB**. **Never read either file
> whole.** Search first (`git grep -n`, see § 7), then read only the section you found (its heading
> down to the next heading of the same level). The activity and principle files are small
> (a few KB to a few tens of KB) and can be read whole when needed.

Course-level material (programme, half-day sheets, glossary, FAQ, recovery) is in
`~/ai4se/ai4se-kit/syllabus/`. Cite GSE-One sections as **§ number + name**, e.g.
"spec § 9 — Guardrails".

---

## 1. Which document for which question

| Question type | Look in | Section |
|---|---|---|
| "What is GSE-One, what can it do?" | `README.md` | Key Features; Your first session |
| "How is it installed for opencode? What files does it write?" | `INSTALL-OPENCODE.md` | § 2 — Install; § 3 — Files written; § 7 — Troubleshooting |
| "Why are guardrails different in opencode 1 / 2?" | `README.md` | OpenCode 1 and 2 guardrails |
| "What does the method say about X?" (concepts, rules) | `gse-one-spec.md` | see § 2 below |
| "How is X implemented (state files, git mechanics, hooks)?" | `gse-one-implementation-design.md` | see § 3 below |
| "What exactly does command `/gse-<name>` do, step by step?" | `gse-one/src/activities/<name>.md` | see § 4 below |
| "What does reviewer / coach / … check?" | `gse-one/src/agents/<name>.md` | see § 5 below |
| "What does principle Pn require?" | `gse-one/src/principles/<name>.md` (short) or spec § 2 — Core Principles (full) | see § 6 below |
| "What does this term mean?" | spec § 16 — Glossary (start with "Essential Concepts") | also `syllabus/glossary.md` |
| "Which command when?" | spec § 3.10 — Commands by Lifecycle Phase; Appendix A — Activity Summary | |
| "What are the files in `.gse/` and `docs/sprints/`?" | spec § 12.1 — Project Layout | |
| "Which requirements does my project have now?" | your project: the **latest** `docs/sprints/sprint-NN/reqs.md` — it holds all of them, carried over from sprint to sprint (the retired ones in its Retired Requirements section) | spec § 2 P1 — Iterative & Incremental Lifecycle ("Carried-over requirements") |
| "Does every requirement still have its test?" | your project: `docs/sprints/sprint-NN/alignment.md`, the alignment report written at the end of each sprint (Full mode) | `compound.md` Step 4.5 — Sprint Consolidation |
| "Why does the next sprint's folder already exist?" | your project: `docs/sprints/sprint-NN/` of the next sprint, prepared at the end of the previous one (`reqs.md`, `design.md`, `test-strategy.md` marked `status: seeded`) | `compound.md` Step 4.5.1 — Write the seeded next-sprint folder |

---

## 2. `gse-one-spec.md` — the methodology specification (≈ 271 KB)

| § | Chapter | One-line summary |
|---|---|---|
| 0 | Getting Started | Prerequisites (terminal, git basics, no language required) and a "first 20 minutes" walkthrough of `/gse-go`. |
| 1 | Overview | Coding agents and plugins (1.1), agile foundations (1.2), what GSE-One is (1.3), design philosophy — seven pillars (1.4), key concepts table (1.5), the 11 agent roles (1.6). |
| 2 | Core Principles | The 16 principles P1-P16 in full: lifecycle, artefacts, human-in-the-loop, planning, traceability (artefact ID prefixes), risk tiers, guardrails, version control, hooks, coaching, agent fallibility, adversarial review. |
| 3 | Activities (Commands) | The 24 commands grouped by purpose (orchestration, onboarding, learning, backlog, discovery, engineering, quality, deployment, capitalization); § 3.2.1 HUG profile dimensions; § 3.10 commands by lifecycle phase. |
| 4 | Collect — Artefact Inventory and External Source Discovery | Inventory of internal/external sources, reusability Gate, `sources.yaml`, provenance; § 4.7 Assess — gap analysis. |
| 5 | Preview | Showing what will be built before building it (static description or scaffold). |
| 6 | Testing Strategy | Test strategy framework, test environments, execution and evidence (TCP- reports), coverage model, § 6.5 test review layering (severity HIGH / MEDIUM / LOW), adaptation to expertise. |
| 7 | Project Health Dashboard | The 0-10 health score over 8 dimensions, risk alerts, trend, git hygiene sub-score. |
| 8 | Complexity Budget | Sprint capacity in points (1 pt ≈ 1 pair-session hour) and how it is visualised. |
| 9 | Guardrails | Purpose, levels Soft / Hard / Emergency, git-specific and test-specific guardrails, calibration by expertise. |
| 10 | Version Control Strategy | Branch model (`gse/sprint-NN/…`), worktrees, merge strategy Gate, commit message convention, § 10.6 safety and recovery (`gse-backup/` tags). |
| 11 | Decision Journal | Why and how decisions (DEC-NNN) are recorded in `.gse/decisions.md`; auto decisions log. |
| 12 | Artefact Storage Conventions | Project layout, artefact metadata, unified backlog (`backlog.yaml`), `status.yaml`, § 12.5 checkpoint format, state loading priority, resilience, dashboard. |
| 13 | Configuration & Customization | `.gse/config.yaml` fields; § 13.2 Lightweight Mode (the Micro / Lightweight / Full matrix); team usage; non-code projects. |
| 14 | Standard Activity Groups (Lifecycle Phases) | LC00-LC03 flow diagram, ceremony by expertise, sprint 1 vs N+1, adopting an existing project, § 14.3 orchestrator decision logic for `/gse-go` (incl. Sprint Freeze and mode choice). |
| 15 | Methodology Audit | `/gse-audit`: detecting drift from the method in a project (AUD- findings). |
| 16 | Glossary | 20 essential concepts, then the full glossary. |
| A | Appendix A — Activity Summary (Quick Reference) | The 24 commands on one screen. |
| B | Appendix B — Cost Assessment Grid for Maintenance Work | How the agent sizes maintenance work in complexity points. |
| C | Appendix C — Maintainer Guide | For people who modify GSE-One itself — not needed in the course. |

Most-used sections in the course: § 1.5 Key Concepts · § 2 P7 Risk-Based Decision
Classification (Auto / Inform / Gate) · § 3 Activities · § 9 Guardrails · § 10.6 Safety
and Recovery · § 12.1 Project Layout · § 13.2 Lightweight Mode · § 14 Lifecycle Phases ·
§ 16 Glossary.

---

## 3. `gse-one-implementation-design.md` — how it is built (≈ 197 KB)

Rarely needed in the course. Main chapters:

| § | Chapter | What you find there |
|---|---|---|
| 1 | Introduction | Scope of the design document. |
| 2 | Platform Git Capabilities | What each coding agent allows with git. |
| 3 | Architecture Overview | Repository structure, plugin manifests, mono-plugin architecture. |
| 4 | Git-Integrated Skill Designs | Git mechanics of `/gse-plan`, `/gse-produce`, `/gse-review`, `/gse-fix`, `/gse-deliver`, `/gse-pause`, `/gse-resume`, `/gse-status`, `/gse-health`. |
| 5 | Skill Designs | Per-activity design notes (learn, backlog, adopt mode, Lightweight mode, tests, devil's advocate, orchestrator decision logic, deploy, audit…); § 5.16 State Schemas & Design Mechanics (schemas of `.gse/` files, Sprint Freeze mechanics). |
| 6 | Methodology Deployment: Cross-Platform Parity | How the same method is shipped to each agent; § 6.3 opencode: AGENTS.md Embedding. |
| 7 | Hooks Design | The deterministic guardrails (e.g. blocking a commit on `main`). |
| 8 | Non-Git Project Handling | What happens without git. |
| 9 | Marketplace & Distribution | Distribution channels. |
| 10 | Shared Project State (`.gse/`) | The shared state folder; § 10.1 Sprint Plan Lifecycle (`plan.yaml`). |
| 11-14 | Generator Script Design · File Inventory · Implementation Priorities · Open Questions | Maintainer material. |

---

## 4. The 24 activities — `gse-one/src/activities/<name>.md`

In opencode each activity is the command `/gse-<name>`.
You rarely need to type it: write your intention to the agent and it calls the right command and options. [gse-commands](gse-commands.md) gives, for every command and option, the sentence to write.

**In the order of a sprint**

| Command | File | What it does |
|---|---|---|
| `/gse-go` | `go.md` | Single entry point: detects project state and proposes/runs the next activity; adopts an existing project; recommends the mode. |
| `/gse-hug` | `hug.md` | Builds or updates your user profile (expertise, language, involvement…); initialises git and `.gse/`. |
| `/gse-collect` | `collect.md` | Inventories existing artefacts (this project, other sources). |
| `/gse-assess` | `assess.md` | Gap analysis: what is covered, partial, missing with respect to the goals. |
| `/gse-plan` | `plan.md` | Builds or adjusts the sprint plan (`.gse/plan.yaml`): tasks, budget, sprint branch. When a sprint opens, first shows your advisor's tickets (GitHub issues labelled `gse-advisor`): you accept, keep or decline each one; it also shows the last alignment report and proposes again every task the previous sprint did not deliver. |
| `/gse-reqs` | `reqs.md` | Elicits and writes functional and non-functional requirements with acceptance criteria. Before writing one, looks for an active requirement of the same feature and proposes to add, modify or replace it (Step 1.5 — Search Existing Requirements); a replaced requirement is retired, never deleted. |
| `/gse-design` | `design.md` | The decisions that structure the sprint (architecture, data, technologies and infrastructure, cross-cutting concerns), components, interfaces, shared state; decisions logged. `--decision` records one at any time. |
| `/gse-preview` | `preview.md` | Shows what will be built before building it (description or scaffold). |
| `/gse-tests` | `tests.md` | Test strategy, test environment, tests, test campaigns and evidence. |
| `/gse-produce` | `produce.md` | Implements a task on its own branch (in its own worktree in Full mode); for a code task with Given / When / Then criteria, the acceptance test comes first (run red, committed), then the code; then it runs the tests. |
| `/gse-review` | `review.md` | Multi-perspective review of the sprint's branch diff, incl. devil's advocate; findings RVW-NNN. |
| `/gse-fix` | `fix.md` | Fixes review findings on a fix branch, traced to the findings; a code defect starts with a failing regression test. |
| `/gse-deliver` | `deliver.md` | Merges, tags, writes release notes, cleans branches; closes (freezes) the sprint. |
| `/gse-compound` | `compound.md` | End-of-sprint capitalization on 3 axes: project, methodology, competencies. In Full mode, then prepares the next sprint's folder and writes the alignment report (Step 4.5 — Sprint Consolidation). |
| `/gse-integrate` | `integrate.md` | Routes what compound captured (project rules, upstream issues, learning notes). |

`/gse-produce` in detail, as set in `.gse/config.yaml`: `git.strategy` is `worktree` in Full (a feature branch in its own worktree, see [git-worktree-guide](git-worktree-guide.md)), `branch-only` in Lightweight (a feature branch, no worktree), `none` in Micro (no branch). The acceptance test comes first when `testing.strategy` resolves to ATDD: with the default `auto`, a code task that traces a REQ with Given / When / Then criteria, never in Micro (`produce.md` Step 3.1 — Acceptance Test First).

**At any time**

| Command | File | What it does |
|---|---|---|
| `/gse-status` | `status.md` | Where am I: sprint, current activity, artefacts (requirements active and retired), the last requirements ↔ tests check, health, branches and worktrees. |
| `/gse-health` | `health.md` | Health dashboard (8 dimensions in Full, 3 in Lightweight). |
| `/gse-pause` | `pause.md` | Commits pending work and saves a checkpoint to resume later. |
| `/gse-resume` | `resume.md` | Reloads the last checkpoint, checks worktrees, tells you where you stopped. |
| `/gse-backlog` | `backlog.md` | View and manage the unified list of work items (pool vs sprint). |
| `/gse-task` | `task.md` | Ad-hoc task outside the normal flow, on its own branch; `--spike` for a throw-away experiment. |
| `/gse-learn` | `learn.md` | Learning session on a topic (quick, deep, roadmap of competencies). |
| `/gse-audit` | `audit.md` | Checks the project for drift from the method (missing evidence, skipped steps). |
| `/gse-deploy` | `deploy.md` | Deploys the project to a server (Solo / Instructor / Learner roles). |

Each activity file has the same skeleton: frontmatter (`description`), options, prerequisites,
`## Workflow` with numbered steps. Search a step by its title: `git -C ~/ai4se/gensem grep -n "^### Step" -- gse-one/src/activities/NAME.md`.

---

## 5. The agents — `gse-one/src/agents/`

The orchestrator is the session itself (on opencode, `AGENTS.md`). Some work runs in a **sub-agent**: a separate session with a fresh context, without the conversation history (orchestrator, « Context Architecture »):

- `/gse-review`: one sub-agent per perspective, in parallel, read-only, plus the devil's advocate (another model preferred);
- `/gse-tests`: the test-strategist, on the strategy and on the TST- specs;
- `/gse-reqs`: the requirements-analyst; `/gse-design`: the security-auditor; `/gse-preview`: the ux-advocate (the skill text says « sub-agent — adopt this role »);
- `/gse-produce`: one generic sub-agent per task, one after the other;
- `/gse-compound`: one isolated sub-agent.

In the order you meet them.

| File | Role |
|---|---|
| `gse-orchestrator.md` | The main identity: runs the lifecycle, the 16 principles, the decision tree behind `/gse-go`. |
| `coach.md` | Watches the collaboration on 8 axes (pedagogy, velocity, engagement…) and gives advice. |
| `requirements-analyst.md` | Checks that requirements are complete, testable, traceable (reqs, review). |
| `architect.md` | Evaluates architecture decisions (design, review). |
| `security-auditor.md` | Vulnerabilities and risks (design, review). |
| `ux-advocate.md` | User experience and accessibility (preview, review). |
| `test-strategist.md` | Test coverage, strategy and evidence quality (tests, review). |
| `code-reviewer.md` | Code quality, security, maintainability (review). |
| `devil-advocate.md` | Challenges the agent's own work: hallucinations, unverified claims (review, deliver). |
| `guardrail-enforcer.md` | Reference rules for guardrails (Soft / Hard / Emergency); applied by the hooks (code) and by the « Step 0 » checks written in each skill (applied by the model); not spawned (its « Activated by » line). |
| `deploy-operator.md` | Safe, step-by-step deployment (deploy). |
| `gse-orchestrator-lite.md` | Condensed orchestrator for one other agent (Codex) — ignore in the course. |

Reviewer agents write findings as `RVW-NNN` with a `perspective:` and a severity
HIGH / MEDIUM / LOW (CRITICAL only by escalation — spec § 2 P15 — Agent Fallibility).

---

## 6. The 16 principles — `gse-one/src/principles/`

The rules GSE-One follows, grouped by what they change for you. Each file is short and can be read whole.

### You decide

| # | Principle | File | What you see |
|---|---|---|---|
| P4 | Human-in-the-Loop | `human-in-the-loop.md` | For every important decision the agent stops and asks you; small ones it makes alone. |
| P7 | Risk Classification | `risk-classification.md` | Each decision is sorted by risk: Auto (the agent decides and logs it), Inform (it decides and tells you in one line), Gate (it stops, you choose). Your profile moves the threshold. |
| P8 | Consequence Visibility | `consequence-visibility.md` | At a Gate, each option shows its consequences now, in 3 months and in 1 year. |

### The agent is checked

| # | Principle | File | What you see |
|---|---|---|---|
| P15 | Agent Fallibility | `agent-fallibility.md` | The agent says how sure it is (Verified / High / Moderate / Low) and never states a guess as a fact. |
| P16 | Adversarial Review | `adversarial-review.md` | The agent challenges its own work and your choices (devil's advocate); after 3, 5 or 8 proposals you accepted as is in a row (beginner, intermediate, expert), it asks you to challenge one. |
| P11 | Guardrails | `guardrails.md` | Three levels: Soft advises; Hard blocks until you choose « Override — proceed anyway » with a one-sentence reason (recorded as a DEC-); Emergency refuses a dangerous action, with no override (force push, a secret in a commit, destroying data or a server). |
| P13 | Hooks | `hooks.md` | Automatic actions on project events, of two kinds. Built into the coding agent as code, the model cannot skip them (§ 8): a commit on `main` and a force push are blocked, a push with open review findings gets a warning, the dashboard is rebuilt after a state file changes. Applied by the GSE-One agent from its instructions: a commit at `/gse-pause`, a health check before delivery, and the five others listed in `hooks.md`. |

### Everything is written and linked

| # | Principle | File | What you see |
|---|---|---|---|
| P3 | Artefacts Are Everything | `artefacts-are-everything.md` | Everything that matters is a file: code, requirements, design, tests, plans, decisions, lessons. |
| P6 | Traceability | `traceability.md` | Each artefact has an ID (REQ-, DES-, TST-, TASK-, RVW-, DEC-…) and links to where it comes from: you can follow a requirement to its tests and its code. |
| P1 | Iterative & Incremental | `iterative-incremental.md` | Work goes in sprints; each sprint has its folder (`docs/sprints/sprint-NN/`). Requirements, design overview and test strategy are carried over to the next sprint, so the latest folder holds the complete current state. |
| P12 | Version Control | `version-control.md` | `main` is protected; one branch per task (in its own worktree in Full mode); merging is a Gate. |

### Plan within a budget

| # | Principle | File | What you see |
|---|---|---|---|
| P5 | Planning at Every Level | `planning-at-every-level.md` | The agent plans before it acts: the project as an ordered backlog (goals in `docs/intent.md`), then one sprint at a time, then each task. It does not plan a sequence of sprints. |
| P10 | Complexity Budget | `complexity-budget.md` | Each sprint has a budget of complexity points (1 point ≈ one hour of work with the agent); what does not fit goes to the backlog. |

### It adapts to you

| # | Principle | File | What you see |
|---|---|---|---|
| P9 | Adaptive Communication | `adaptive-communication.md` | The agent explains with examples from your domain, at your level (your profile): it translates, it does not simplify. |
| P14 | Knowledge Transfer | `knowledge-transfer.md` | The agent gives 2-3 sentence tips during the work and proposes a learning session at natural pauses (`/gse-learn`); your progress is noted in a competency map. |
| P2 | Agile Terminology | `agile-terminology.md` | Shared agile words (sprint, backlog, user story, acceptance criterion…); the project glossary has the final word. |

The spec (§ 2 — Core Principles) uses longer titles, e.g. "P7 — Risk-Based Decision
Classification", "P14 — Knowledge Transfer (Coaching)".

---

## 7. Search recipes (for the tutor and for you)

Every recipe is a **`git grep`** command that works from any folder — in your terminal and in
the tutor window alike (the tutor has no other search tool; `git grep` searches only the
files tracked in the clone). `-n` prints line numbers; `-e A -e B` searches A **or** B;
`-F` searches the text literally; the files to search come after `--`. Replace `NAME` and
`TERM` by the activity name or the word you look for. Find the heading line number first,
then read from that line to the next heading of the same level (the tutor uses its read
tool with that line as offset; in your terminal, open the file at that line).

| Question | Search | Then read |
|---|---|---|
| Table of contents of the spec | `git -C ~/ai4se/gensem grep -n -e "^## " -e "^### " -- gse-one-spec.md` | — |
| Gates, Auto / Inform / Gate | `git -C ~/ai4se/gensem grep -n -e "^### P7" -e "Gate decision" -- gse-one-spec.md` | spec § 2 P7 — Risk-Based Decision Classification; P8 — Consequence Visibility |
| Modes Full / Lightweight / Micro | `git -C ~/ai4se/gensem grep -n -e "^### 13.2" -e "Micro mode" -- gse-one-spec.md` | spec § 13.2 — Lightweight Mode (the comparison matrix) |
| How the mode is chosen | `git -C ~/ai4se/gensem grep -n -e "Complexity assessment" -e "Step 6" -- gse-one-spec.md` | spec § 14.3 — Orchestrator Decision Logic |
| Sprint freeze ("sprint is frozen") | `git -C ~/ai4se/gensem grep -n "Sprint Freeze" -- gse-one-spec.md gse-one/src/activities/task.md gse-one/src/activities/reqs.md gse-one/src/activities/deliver.md` | spec § 14.3, guardrail list "Sprint Freeze (Hard…)" |
| Backup tags, restore after a bad merge | `git -C ~/ai4se/gensem grep -n "gse-backup" -- gse-one-spec.md` | spec § 10.6 — Safety and Recovery |
| Pause / resume, checkpoints | `git -C ~/ai4se/gensem grep -n -e "^### 12.5" -e "checkpoint" -- gse-one-spec.md`; read `gse-one/src/activities/pause.md`, `gse-one/src/activities/resume.md` | spec § 12.5 — Checkpoint Format |
| Deploy | `git -C ~/ai4se/gensem grep -n "^### 3.8" -- gse-one-spec.md`; `git -C ~/ai4se/gensem grep -n -e "^### " -e "Learner" -- gse-one/src/activities/deploy.md` | spec § 3.8 — Deployment; `deploy.md` (Phase/Step structure) |
| Review severities HIGH / MEDIUM / LOW | `git -C ~/ai4se/gensem grep -n -e "^### 6.5" -e "CRITICAL" -- gse-one-spec.md` | spec § 6.5 — Test Review Layering; P15 — Agent Fallibility |
| When is FIX added? | `git -C ~/ai4se/gensem grep -n -F "[FIX]" -- gse-one-spec.md` | spec § 14 — Standard Activity Groups (LC02 row) |
| Delivery blocked by findings or tests | `git -C ~/ai4se/gensem grep -n -e "^### 9.3.1" -e "HIGH findings" -e "open HIGH" -- gse-one-spec.md gse-one/src/activities/deliver.md` | spec § 9.3.1 — Test-Specific Guardrails; `deliver.md` |
| Guardrail levels | `git -C ~/ai4se/gensem grep -n -e "^## 9\." -e "^### 9\." -- gse-one-spec.md` | spec § 9 — Guardrails |
| Commit on `main` blocked | `git -C ~/ai4se/gensem grep -n "Protect main" -- gse-one-spec.md` | spec § 2 P13 — Event-Driven Behaviors (Hooks) |
| Artefact IDs (REQ, DES, TST, RVW, DEC, TASK…) | `git -C ~/ai4se/gensem grep -n "Artefact ID allocation" -- gse-one-spec.md` | spec § 2 P6 — Traceability |
| Decision journal, DEC entries | `git -C ~/ai4se/gensem grep -n "^## 11\." -- gse-one-spec.md` | spec § 11 — Decision Journal |
| Files in `.gse/` and `docs/sprints/` | `git -C ~/ai4se/gensem grep -n "^### 12.1" -- gse-one-spec.md` | spec § 12.1 — Project Layout |
| `status.yaml`, `plan.yaml`, `backlog.yaml` fields | `git -C ~/ai4se/gensem grep -n -e "^### 12.3" -e "^### 12.4" -- gse-one-spec.md`; `git -C ~/ai4se/gensem grep -n "^### 5.16" -- gse-one-implementation-design.md` | spec § 12.3-12.4; design § 5.16 — State Schemas & Design Mechanics |
| Complexity budget, points | `git -C ~/ai4se/gensem grep -n -e "^## 8\." -e "Complexity budget" -- gse-one-spec.md` | spec § 8 — Complexity Budget; § 16 Glossary |
| Health score dimensions | `git -C ~/ai4se/gensem grep -n "^### 7.1" -- gse-one-spec.md` | spec § 7.1 — Health Score |
| HUG profile questions | `git -C ~/ai4se/gensem grep -n "^### 3.2.1" -- gse-one-spec.md` | spec § 3.2.1 — HUG Profile Dimensions |
| Spikes | `git -C ~/ai4se/gensem grep -n -e "--spike" -- gse-one-spec.md gse-one/src/activities/task.md` | spec § 3.1 — Orchestration & Session (`/gse-task`) |
| Requirements carried over, retired, sprint consolidation | `git -C ~/ai4se/gensem grep -n -e "Carried-over requirements" -e "^### Step 4.5" -e "^### Step 1.5" -- gse-one-spec.md gse-one/src/activities/compound.md gse-one/src/activities/reqs.md` | spec § 2 P1 — Iterative & Incremental Lifecycle; `compound.md` Step 4.5 — Sprint Consolidation; `reqs.md` Step 1.5 — Search Existing Requirements |
| Lifecycle LC00-LC03 | `git -C ~/ai4se/gensem grep -n "^## 14\." -- gse-one-spec.md` | spec § 14 — Lifecycle Flow diagram |
| Compound axes (Axe 1/2/3) | `git -C ~/ai4se/gensem grep -n "^### 3.9" -- gse-one-spec.md` | spec § 3.9 — Capitalization; `gse-one/src/activities/compound.md` |
| Devil's advocate | `git -C ~/ai4se/gensem grep -n "^### P16" -- gse-one-spec.md` | spec § 2 P16 — Adversarial Self-Review and User Pushback |
| Confidence levels (Verified / High / Moderate / Low) | `git -C ~/ai4se/gensem grep -n "^### P15" -- gse-one-spec.md` | spec § 2 P15 — Agent Fallibility (Self-Awareness) |
| A step of an activity | `git -C ~/ai4se/gensem grep -n -e "^### Step" -e "^#### Step" -- gse-one/src/activities/NAME.md` | that step only |
| A term | `git -C ~/ai4se/gensem grep -n -i "TERM" -- gse-one-spec.md` (add `-m 20` to see only the first 20 hits) | spec § 16 — Glossary first |
| opencode install problems | `git -C ~/ai4se/gensem grep -n -e "^## " -e "^### " -- INSTALL-OPENCODE.md` | § 7 — Troubleshooting |
| What the plugin installed in your project | in your terminal, in the project folder (not a `git grep`): `ls .opencode/*/` | § 8 below |

**Rules for the tutor.** Search with a precise pattern, read at most the one or two
sections found, cite them ("spec § 9.2 — Levels"), and say when the course or the spec
does not cover the question. The clone is pinned to v0.93.7, the version the course uses; a project may run
a newer patch (`cat .opencode/VERSION`).

---

## 8. What the plugin installs in opencode (by category)

Source: `INSTALL-OPENCODE.md` § 3 — Files written (Mode A, the course install: `<project>/.opencode/`, `AGENTS.md`, `opencode.json`).
**Code acts without the model (hooks, scripts); instructions are applied by the model (`AGENTS.md`, skills, agents).**

| What is installed | What it is | When it acts | Who triggers it |
|---|---|---|---|
| `AGENTS.md` | The orchestrator, between the `GSE-ONE START` / `GSE-ONE END` markers. It is not a command. | On every request | opencode adds it to every request |
| `.opencode/skills/` + `.opencode/commands/` | The 24 activities | When you type `/gse-<name>` | You: the skill's instructions are loaded into the agent's context |
| `.opencode/agents/` | The specialised agents (`mode: subagent`) | When an activity needs one (§ 5) | The orchestrator, through opencode's task tool; each runs in its own session |
| `.opencode/plugins/gse-guardrails.ts` | The hooks: plain code, it does not go through the model | Before each bash command: blocks a direct commit on `main` (exceptions: a record-only commit under `.gse/`, `docs/sprints/`…, the first commit, protection switched off in `.gse/config.yaml`) and a force push (`-f`, `--force`, `--force-with-lease`, `+refspec`). After a `git push`: appends « WARNING: N open review findings » to the result the model reads — the push has already happened, so the real block is `/gse-deliver`'s pre-flight. After an edit of a GSE-One state file: rebuilds `docs/dashboard.html` | opencode, automatically. The rules match the command text: a command run another way (for example from a script) can slip through |
| `.opencode/templates/` (30 files) | Starting files for `.gse/` (config, profile, status, plan, backlog, decisions, sources, checkpoint), sprint artefacts (`sprint/…`, including the alignment report; test-campaign, intent, learning-note), deployment (`Dockerfile.node` / `python` / `static` / `streamlit`, `deploy.json`), plus `MANIFEST.yaml` | When an activity creates a file | The activity copies the template |
| `.opencode/tools/` (5 Python scripts) | `dashboard.py` regenerates `docs/dashboard.html`; `project-audit.py` runs `/gse-audit` (also headless for CI, exit codes 0-3 by severity) and the requirements ↔ tests check of each sprint end; `deploy.py` and `coolify_client.py` serve `/gse-deploy`; `counters.py` keeps the agent's self-check counters (e.g. fix attempts on the same problem). New REQ and TST numbers are not allocated by a script: the agent takes the highest number in all sprints + 1 | When an activity runs them (the dashboard after edits) | The activity, through a shell command |
| `.opencode/references/` (3 files) | Operations notes for `/gse-deploy` (Hetzner, SSH, private repository) | During `/gse-deploy` | The activity reads them |
| `opencode.json` (deep-merged) | Permissions: skills allowed; task tool allowed only for the GSE agents plus « general »; bash denies `git push --force *` | On every tool call | opencode |
| `~/.gse-one` | A one-line registry giving the install path | When a skill looks for a tool, template or reference | The skill's shell command |
| `.opencode/VERSION` | The installed GSE-One version | When you or an activity reads it (`cat .opencode/VERSION`) | — |
