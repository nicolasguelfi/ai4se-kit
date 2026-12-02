# HD06 — Day 3 afternoon: first use of GSE-One — discover, plan, requirements and design

*AI for Software Engineering (AI4SE), edition 2 — Thursday 3 December 2026, 13:30-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 3 afternoon.*

This afternoon you use GSE-One for the first time, on your own CalcApp, in **Full** mode. Each exercise puts into practice a cycle of this morning (hd05). Keep your orientation page open in a browser tab (opened just before your first `/gse-go`).

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:30 | 65 | PRACTICE-11 Set Up CalcApp (20: Phases 1-6 — toolchain and clean CalcApp if needed, tutor and starter update, push, GSE-One install, orientation page), then PRACTICE-12 — Discover GSE-One on your CalcApp (exercise 40, debrief 5) — cycle: defining your GenSEM |
| 14:35 | 50 | PRACTICE-13 — Plan the sprint with GSE-One (opener and recall 12, exercise 35, debrief 3) — technical planning, again |
| 15:25 | 15 | Break |
| 15:40 | 65 | PRACTICE-14 — Requirements and design (opener and recall 5, exercise 55, debrief 5) — requirements elicitation and non-functional requirements |
| 16:45 | 15 | Day close: hands-up quiz, laptops closed (the save is the last step of the requirements and design sheet) |

## Learning goals

At the end of this half-day you can:

1. Install GSE-One in a project and start it with `/gse-go`, then find where it keeps its state (`.gse/`).
2. Pass a Gate with the 3-question grid, and change or refuse at least one proposal per activity.
3. Validate a sprint plan and compare it with a plan written by hand.
4. Obtain testable functional requirements and at least one measurable non-functional requirement, then a validated design, with the links between them.

## Discover GSE-One

### Key ideas

**Opening of the session (13:30, 20 min): six phases, in order.** Only Phases 1 and 2 can be skipped; Phases 3 to 6 are for everyone.

**Phase 1 — Install Your Toolchain.** Installed on day 1? Go to Phase 2. Otherwise do the day-1 installation (hd02-day1-pm.md « Installation in the room »), then the check — all green:

```bash
cd ~/ai4se/gse-check && sh ~/ai4se/ai4se-kit/check-learner.sh
```

**Phase 2 — Start From a Clean CalcApp.** Keeping your day-2 CalcApp (v0.1 on main)? Go to Phase 3. Otherwise:

1. Close every terminal window (this also stops opencode and npm run dev).
2. Open a new terminal, as on day 1 (Windows: the Ubuntu app).
3. Copy these lines into it, one after the other:

```bash
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-day2      # your old CalcApp, kept aside
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
cd calcapp && git switch -C main p3-start && git tag v0.1      # « have diverged »: expected
git merge --no-edit origin/main      # README.md conflicts: keep the tag's (next line)
git checkout --ours README.md && git add README.md && git commit --no-edit
npm ci && npm run test:run           # every test green
```

Done when the last line shows every test passed. Your old CalcApp stays in ~/ai4se/calcapp-day2: nothing is deleted.

**Phase 3 — Update Tutor and Starter.** For everyone. After Phase 2 the merge prints « Already up to date »: normal.

```bash
~/ai4se/ai4se-kit/tutor update   # it prints a fix: line for GSE-One? run that line
~/ai4se/ai4se-kit/tutor          # in a second terminal: your tutor window
cd ~/ai4se/calcapp && git switch main
git fetch origin
git merge --no-edit origin/main ||       # conflict on README.md? the next line keeps yours
  { git checkout --ours README.md && git add README.md && git commit --no-edit; }
npm ci && npm run test:run
```

The merge brings the starter's last fix: the tests pass on Node 26, and the copies of the tests that GSE-One keeps in `.worktrees/` are left out.

**Phase 4 — Push CalcApp to GitHub.** Your own repository, which the trainer can follow. Copy these lines, one after the other:

```bash
cd ~/ai4se/calcapp && git switch main
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) \
  && gh repo rename calcapp-day2 -R "$r" --yes   # old calcapp kept as calcapp-day2
gh repo create calcapp --public --source=. --remote=mine
r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)    # your-login/calcapp
gh repo set-default "$r" && gh label create gse-advisor --color 5319E7
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"     # invites the trainer
git push mine --all && git push mine --tags
gh repo view calcapp --json url -q .url      # your repository address
```

Done when the last line prints your address, https://github.com/your-login/calcapp. Push again before each break and every evening. The invitation gives the trainer your repository: as advisor, the trainer can then label the tickets that `/gse-plan` reads (`gse-advisor`). If a line fails, send the address to the trainer by a Teams direct message or an e-mail to nicolas.guelfi@ros.lu (with your GitHub account name). The repository is public: no key, no password. The `gh repo rename` line does nothing if you have no `calcapp` repository yet; otherwise your old one is kept, renamed `calcapp-day2`, and nothing is deleted. No GitHub account, or gh not logged in? Installation step 6 of day 1 (kit hd02-day1-pm.md). Other push problems: [recovery](recovery.md) « Pushing CalcApp to your GitHub fails ».

**Phase 5 — Install GSE-One in CalcApp.** GSE-One is installed **per project**: the same command as on day 1, run inside your CalcApp folder this time.

```bash
git switch -c chore/gse-one main
curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh \
  | GSE_PLATFORM=opencode sh
cat .gse/registry      # prints .opencode
cp ~/ai4se/ai4se-kit/syllabus/tracking-sheet.md docs/tracking.md   # your tracking sheet, days 3-4
git add . && git commit -m "chore: install GSE-One"
git switch main && git merge --no-ff --no-edit chore/gse-one
```

The new files are part of your project: committed on a branch, merged into `main` (since yesterday evening `main` holds your v0.1, and it only receives merges). `/gse-go` is the single entry point: it profiles you (expertise, language, how much you want to be involved), proposes a mode at a Gate, and chooses the next activity. Its state lives in `.gse/`: `profile.yaml` (you), `status.yaml` (where the project is), `backlog.yaml` (the work items), `plan.yaml` (the current sprint).

**Phase 6 — Open Your Orientation Page.** Open this address in your browser, and keep the tab open until day 6: https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/orientation.md

Or ask opencode (tutor window): « Show me the orientation page of the course kit. » Do it before your first `/gse-go`. « Where am I? »: the activities of a sprint in order, and the commands to find your place. « When the agent drifts »: the 6 steps to try, in order.

The plugin's details are in syllabus/gse-guide.md (§ 8 what was installed, § 4 commands, § 5 agents); keep it open until day 6. Then the sheet below.

### Exercise — Discover GSE-One on Your CalcApp (about 40 minutes)

*Defining your GenSEM, now with GSE-One*

**Goal:** Bring your CalcApp under GSE-One and pass your first Gate.

**Steps:**

1. In a terminal: `cd ~/ai4se/calcapp && opencode` (GSE-One is installed: Phase 5); type `/gse-go` and answer the profile questions in plain language — for « Learning goals » answer « the GSE-One method », and turn the « Contextual tips » on.
2. Then tell opencode: « Ensure that, in your outputs, messages and questions, you explain clearly any GSE-One concept you use, since I am learning it. » Say it again after each restart of opencode.
3. At the mode Gate, before choosing, ask opencode: « What would change for my CalcApp between the Lightweight, Standard and Full modes? » Then choose Full (the mode of this course); apply the 3-question grid, then tell opencode in one sentence what you answered and chose, and ask it to note it in `docs/tracking.md`, in the table of this exercise (GSE-One logs the decision itself; the sheet keeps your reasons).
4. After the mode Gate, `/gse-go` may offer to go on (collect, assess, plan): answer **« Stop here, I continue in the next practice. »** Planning the sprint is the next exercise.
5. Ask opencode: « Show me my GSE-One profile and tell me how it changes the way you will work with me. » Do you recognise yourself? **Yours alone:** each profile is different. Then type `/gse-status`.
6. Ask the agent to commit straight on `main`. Look for its Gate: the agent refuses by itself, explains the protect-main guardrail and offers safe paths (a branch, …). Pick one, and note the Gate. (The hook would block the commit only if the agent tried anyway.)

**Done when:** `/gse-status` shows the project in Full mode, and the guardrail Gate (refusal + safe options) is noted in the tracking sheet.

**Mid-point:** The profile questions are done.

**If stuck:** Your tutor window → restart from the tag `p3-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Ask opencode: « Which lifecycle mode and which git strategy did my choices set in GSE-One? » Then type `/gse-health` and name its two weakest dimensions.

**Debrief:** Which principles from this morning did you see: a Gate, a guardrail, the memory in files?

**What to remember:**

- At a Gate, you decide: read the options with the 3 questions before you choose.
- A guardrail protects main by itself: the agent refuses, explains, and offers a safe path.
- GSE-One remembers in files (.gse/profile.yaml, status.yaml), not in the conversation.

### Frequent errors

- `/gse-go` is not recognised → opencode was started before the install, or in another folder: quit, `cd ~/ai4se/calcapp`, restart `opencode`.
- The agent proposes to commit on `main` → refuse. GSE-One itself refuses at a Gate and offers safe paths (a branch, …); its hook blocks the commit only if the agent tries anyway. Work on the task branches GSE-One creates: `main` only receives their merges.
- You accept every Gate without reading → apply the grid; a Gate you always accept is not a Gate. GSE-One's coach notices it too (see the real case after this exercise).

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 0.2 — Quickstart — Your First 20 Minutes`; `§ 3.2 — Onboarding` (profile); `§ 9.3 — Git-Specific Guardrails`; `§ 12.4 — Status State File`. Glossary: Gate, profile, mode, guardrail, `.gse/`.

## Plan the sprint with GSE-One

### Key ideas

The technical planning cycle of day 2, now with the method. A sprint is a cycle sized by a **complexity budget** in points, not a calendar period. GSE-One collects what exists (collect), finds what is missing (assess), then proposes a plan (plan): tasks, each with its size, its branch and its order. The plan is a Gate: nothing is built before you validate it. `.gse/plan.yaml` is a living plan, kept up to date during the sprint.

### Exercise — Plan the Sprint with GSE-One (about 35 minutes)

*Technical planning, now with GSE-One*

**Goal:** A sprint plan you validated, with at least one change of your own.

**Steps:**

1. In opencode (in `~/ai4se/calcapp`), type `/gse-go`: it chains collect (what the project already has), assess (what is missing) and plan. Read what each activity tells you; if a word is unclear, ask: « What did collect just find in my project, and why do you need it before planning? »
2. Ask opencode: « In my project ~/ai4se/calcapp, show me the sprint plan: its tasks, their order and their complexity points, and explain how you estimated the points. » Count the tasks. Example: the day-2 plan of CalcApp had 7 tasks (T1 expense type … T7 styling); one sprint holds only 2 or 3.
3. Before the plan Gate, discuss the scope: « If I keep only these 2 or 3 tasks, what can I demo tomorrow, and what do I lose? Which task is the riskiest? » Ask « why? » until you understand its order.
4. At the plan Gate, apply the grid and change at least one thing: split, reorder or remove a task. Keep only 2 or 3 tasks in this sprint (you deliver it tomorrow afternoon) and move the rest to the backlog. **Your own decision:** your plan will differ from your neighbour's.
5. Compare with the `docs/plan.md` you wrote by hand on day 2. Ask opencode: « Compare your sprint plan with my docs/plan.md: what did you add, what did I have that you missed? »
6. When your plan is validated, GSE-One may offer to go on (requirements, design): answer **« Stop here, I continue in the next practice. »**

**Done when:** `/gse-status` shows a validated plan of 2 or 3 tasks, and your change is noted in the tracking sheet.

**If stuck:** Your tutor window → restart from the tag `p3-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Ask `/gse-plan` to fit the sprint in half the budget and see which task the agent defers; or evaluate a library first with `/gse-task --spike` (at most 3 points, not delivered) and compare its decision (DEC-) with the plan.

**Debrief:** What did GSE-One's plan see that your `docs/plan.md` missed — and the other way round? How many Gates did you accept as proposed? (After 3 in a row as a beginner, GSE-One shows a « Critical checkpoint » with your 3 most important recent decisions.)

**What to remember:**

- The plan is a contract you change at the Gate: split, reorder or remove.
- A sprint holds 2 or 3 tasks; everything else waits in the backlog.
- Accepting every proposal is not deciding: after 3 in a row, GSE-One stops you (Critical checkpoint).

### Real case — when the coach says "Discuss once"

In our rehearsal of this afternoon, the plan, requirements, design and preview Gates were all accepted with the recommended option. GSE-One's **coach** (a sub-agent that watches how you and the agent work together) then wrote:

> "Your coach again (medium, dismissible): you've now taken the recommended option 4 times in a row — past the point where it suggests a deliberate challenge. At the next checkpoint, pick 'Discuss' once … One genuine pushback re-calibrates the loop — it isn't a sign anything was wrong."

- *Why it matters:* four Gates passed and no decision taken — the plan, the requirements, the design and the preview were the agent's, not yours. Accepting every recommendation is rubber-stamping: a Gate you always accept is not a Gate.
- *What to do:* at the next Gate, ask the 3 questions of the grid, then choose **Discuss**, or change one thing (split, reorder or remove a task; add a requirement). In the rehearsal this gave two real changes: the CI task went back to the backlog, and a measurable non-functional requirement was added (1,000 expenses listed in under 200 ms).
- *Where to see it:* `.gse/status.yaml`, counter `consecutive_acceptances`. For a beginner the coach speaks from 3 in a row; one real pushback resets it to 0. It is a nudge, never a block.

### Links

GSE-One: `§ 3.5 — Discovery & Planning`; `§ 8 — Complexity Budget`; `§ 4.7 — Assess — Gap Analysis`. Glossary: sprint, complexity budget, backlog, task.

## Requirements and design

### Key ideas

This morning's cycles, requirements elicitation and non-functional requirements, in practice. `/gse-reqs` starts with a conversation in plain language, then writes requirements (REQ-…) with Given / When / Then acceptance criteria, functional and non-functional, and ends with a quality checklist. `/gse-design` shows you the decisions that structure the sprint — components, data, interfaces, technologies — and you choose at a Gate. Each one is written in `design.md` (DES-…), and the Gate is recorded in the decision journal `.gse/decisions.md` (DEC-…), which points to it. The small code choices inside one task are made by the agent during production and listed at its end: you can go back on each. `/gse-preview` shows what will be built before building it. `/gse-status` shows the chain requirement → design → task: traceability.

### Exercise — Requirements and Design (about an hour)

*Requirements elicitation and non-functional requirements*

**Goal:** The functional and non-functional requirements of CalcApp's next version, then a validated design.

**Steps:**

1. `/gse-reqs`: answer its questions in plain language — what should the next version of CalcApp do, for whom? Example: « As a user, I want the total of my expenses per category. » **Your own answer:** you decide what your CalcApp does next; your requirements are yours.
2. Check that every functional requirement has testable acceptance criteria (Given / When / Then). Example: Given the expenses 42.50 Food and 7.50 Transport, When I open the dashboard, Then the total shows 50.00. If one is vague, ask: « Rewrite this requirement with Given / When / Then criteria I can test. »
3. Add yourself at least one measurable non-functional requirement, for example "1,000 expenses are listed in less than 200 ms" or "the form works with the keyboard only". First ask opencode: « Which non-functional requirements matter for CalcApp, and how would we measure each one? » **Your own choice.**
4. `/gse-design`: a Gate. Before choosing, ask: « What are the consequences of each option for CalcApp, now and when it grows? » Then apply the grid. **Your own decision.**
5. `/gse-preview`: compare with what you had in mind; if it differs, say what you want changed.
6. `/gse-status`: check the chain requirement → design → task. Ask opencode: « Show me which task implements each of my requirements. »
7. Before you save, if GSE-One offers to go on (tests, production): answer **« Stop here, I continue in the next practice. »**
8. Save the day: `/gse-pause` (it commits GSE-One's state), then `git push mine --all && git push mine --tags`.

**Done when:** `reqs.md` holds at least 3 functional requirements and 1 measurable non-functional one; the design is validated; the links show in `/gse-status`.

**Mid-point:** The requirements are validated.

**If stuck:** Your tutor window → restart from the tag `p5-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Before `/gse-reqs`, write one requirement yourself with Given / When / Then, then compare it with the agent's; at the design Gate, ask for the consequences of one choice now, in 3 months and in 1 year.

**Debrief:** Which elicitation technique did the agent use? Which non-functional requirement was missing?

**What to remember:**

- Every requirement has Given / When / Then criteria that a test can check.
- A non-functional requirement is measurable (200 ms, keyboard only), or it is a wish.
- Requirement → design → task is a chain you can read in /gse-status.

### Frequent errors

- Requirements full of vague words ("fast", "easy") → ask the agent for a metric, a target and a measurement (hd05, non-functional requirements).
- No non-functional requirement at all → add one yourself; the agent rarely insists.
- The preview does not match your idea → say so now: it is the cheapest moment to change.

### Links

GSE-One: `§ 3.6 — Engineering` (`/gse-reqs`, `/gse-design`); `§ 5 — Preview`; `§ 11 — Decision Journal`. Glossary: requirement, acceptance criterion, design decision, preview, traceability.

## Hands-up quiz

1. "The app is fast." Requirement or wish? — *A wish, until it has a metric, a target and a measurement.*
2. Name two elicitation techniques, and when to use each. — *Interview for goals and the "why"; observation for the real work; prototype when the user cannot describe it.*
3. Verification or validation: a demo to the user? — *Validation: is it the right product?*
4. Why should the expected result of a test not come from the code? — *A test that copies the code copies its bugs: take it from the requirement.*
5. Which GSE-One file says where your project is? — *`.gse/status.yaml`, or simply `/gse-status`.*

Before you leave: the day is saved by the last step of the requirements and design sheet (`/gse-pause`, then push).
