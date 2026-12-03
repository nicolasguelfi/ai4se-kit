# HD07 — Day 4 morning: tests, production, review; measuring quality

*AI for Software Engineering (AI4SE), edition 2 — Friday 4 December 2026, 09:00-12:15.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 4 morning.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 15 | Agenda (2), then the test strategy session opens: opener, `tutor update`, PRACTICE-15 Resume (`/gse-resume`), the quality kit (13) |
| 09:15 | 120 | Test strategy, production, review, one lesson before each practice: PRACTICE-16 Test strategy (steps 1-5), PRACTICE-17 Produce (steps 6-8), then after the break PRACTICE-18 Review (steps 9-11) (lessons 10, practice 80 + 30 around the break) — verification and validation in practice |
| 10:45 | 15 | Break |
| 11:30 | 15 | Debrief of the review triage |
| 11:45 | 30 | PRACTICE-19 — Measuring quality (theory 10, GSE-One 3, exercise 12, debrief 5) |

First step of the session (09:02): `~/ai4se/ai4se-kit/tutor update`; if it prints a `fix:` line, run that line; open your tutor window (`~/ai4se/ai4se-kit/tutor`) in a second terminal; then `cd ~/ai4se/calcapp && opencode` and `/gse-resume`.

## Learning goals

At the end of this half-day you can:

1. Write a short test strategy yourself, then compare it with the one GSE-One proposes, and keep or refuse its points.
2. Read a review report critically: agree with the triage, fix first what matters, refuse with a reason.
3. Read four quality signals (lint, tests, coverage, build) on your machine and in continuous integration.
4. Say what coverage does not tell you.

## Welcome: the quality kit is already there

### Key ideas

You merged the quality kit of the starter on day 2 (`git merge origin/main`): every push to your own repository already runs lint, tests with coverage and the build on GitHub. Check it — stay on your branch, `ci.yml` is on every branch since day 2:

```bash
cd ~/ai4se/calcapp
ls .github/workflows        # ci.yml: the CI, merged from the starter on day 2
npm run test:coverage       # the tests, then the coverage table
```

*Or ask opencode:* "In my project ~/ai4se/calcapp, check that it has a continuous-integration workflow for GitHub and a script that measures test coverage; then run the tests with coverage and show me the coverage table."

Then open the Actions tab of your repository on GitHub: one CI run per push since day 3. No `ci.yml`? (only if you never merged `origin/main`): `git fetch origin && git merge --no-edit origin/main && npm ci`, then `git push mine --all`.

`origin` is the course starter you cloned on day 2; `mine` is your own repository (day 3).

## Verification and validation in practice — your strategy, then GSE-One

### Key ideas

Yesterday's cycle (hd05): verification and validation, test levels, test cases from equivalence classes and boundaries, the oracle problem. This morning you apply it before the agent does: five lines of strategy on paper, then `/gse-tests` (strategy derived from the requirements), `/gse-produce` (on a feature branch: the acceptance test first, run red and committed, then the code and its unit tests; tests run, evidence kept), `/gse-review` (several reviewers, findings RVW-… ranked HIGH / MEDIUM / LOW). As on day 2, you are the judge: at least one reasoned refusal.

### Exercise — Test Strategy, Production, Review (about 2 hours, in two parts)

*Verification and validation*

**Goal:** The tasks of your sprint, tested according to the strategy you decided, then reviewed.

**Steps:**

1. Find the requirement you test first. Ask opencode: « In my project ~/ai4se/calcapp, show me the first task of my sprint, the requirement it implements and its acceptance criteria. » **Yours alone:** you wrote your requirements yesterday; your neighbour's may differ.
2. `/gse-tests --strategy`: GSE-One proposes the test strategy of your sprint and writes it in `docs/sprints/sprint-01/test-strategy.md`, with its three reasons and the alternative it rejected (Rationale / Alternative considered). It asks nothing: read it.
3. Understand it. Ask opencode: « In my project ~/ai4se/calcapp, explain the levels of this strategy with one example from my first requirement. » Unit = one function alone (e.g. the total of 42.50 and 7.50 is 50.00); integration = parts together (e.g. the form saves an expense and the list shows it); acceptance = what the user checks (the Given / When / Then of your requirement). Ask « why? » at least once.
4. Question it. Ask opencode: « Which edge cases does this strategy cover, and which not: amount 0, negative amount, empty list, 1,000 expenses? » Then decide: accept it, or refuse one point — tell opencode which, and why. **Your own decision:** note it in the tracking sheet.
5. After `/gse-tests --strategy`, GSE-One may offer to start producing: answer **« Stop here, I continue in the next practice. »**
6. `/gse-produce`, once for each task of your sprint (2 or 3). Before any code, it writes the acceptance test, shows it failing and commits it alone (commit `gse(…/test)`): read it — is it the Given / When / Then of your requirement? (e.g. « Given an amount of 0, when I save, then the expense is refused ».) If it is not, tell opencode before it writes the code: it never changes that test silently. **Yours alone:** your tasks and your tests are not your neighbour's.
7. After each task, read its summary: how many tests pass? Then follow the manual testing procedure it gives you in the browser (e.g. add 42.50 Food and 7.50 Transport: the total shows 50.00). Ask opencode: « In my project ~/ai4se/calcapp, why did the acceptance test of this task fail before the code and pass after? What would we have missed without it? » A red test left for later blocks the delivery: fix it now.
8. When your tasks are produced, GSE-One may offer visual tests (`/gse-tests --visual`) or the review: answer **« Stop here, I continue in the next practice. »**
9. Part 2 (after the break): `/gse-review`. It checks what your sprint changed from several points of view (requirements, design, code, security, tests, user experience, then a devil's advocate) and writes its findings, ranked HIGH / MEDIUM / LOW, in `docs/sprints/sprint-01/review.md`. Then ask opencode: « Show me the 3 most severe findings of the review, and for each one, why it is that severe for CalcApp. » **Yours alone:** your findings depend on your own code.
10. Do you agree with the triage? For each of the 3 findings, decide: fix it, refuse it, or keep it as a known limit. Before refusing, discuss with opencode: « I think this finding is wrong, or not worth fixing, because … Convince me otherwise, or tell me what I am missing. » Refuse at least one finding, with a written reason. **Your own decision:** note it in the tracking sheet; a task with a HIGH or MEDIUM finding goes to `/gse-fix` before delivery. Also tell opencode your refusal and its reason: at `/gse-fix` you take it out of the fix plan, or choose « Accept the risk » for a HIGH finding (recorded as a DEC- in `.gse/decisions.md`).
11. After your triage, GSE-One may offer to fix or to deliver: answer **« Stop here, I continue in the next practice. »**

**Done when:** Every task of the sprint is produced, the tests are green, `review.md` exists, and your triage is noted with at least one reasoned refusal.

**Mid-point:** Your test strategy is validated.

**If stuck:** Your tutor window → restart from the tag `p6-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.

**Going further:** Before `/gse-tests --strategy`, sketch your own strategy in 5 lines, then compare. During `/gse-review`, classify the findings HIGH / MEDIUM / LOW and say which one you would fix first and why; ask the devil's advocate to challenge one assumption of the agent's own code.

**Debrief:** What did the review find that you missed by hand on day 2? What do you fix first, what do you refuse?

**What to remember:**

- GSE-One proposes the strategy; you question it (why? which edge cases?) and decide.
- Three levels: unit (one function), integration (parts together), acceptance (what the user checks).
- Edge cases (0, -5, empty, 1,000 items) are where bugs live.
- The acceptance test is written and seen red before any code.
- A red test left for later blocks the delivery: fix it now.
- Read what the agent produced; try it by hand in the browser.
- A review finds what you missed by hand: edge cases, security, types.
- Some findings are wrong: refusing with a reason is part of the job.
- Each finding gets a decision: fix, refuse, or keep as a known limit.

### Frequent errors

- Skipping the paper strategy → you can no longer tell what the agent added or forgot.
- Accepting every finding → some are false; refuse with one sentence of reason.
- Red tests left "for later" → the delivery will be blocked: fix now, on the branch.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 6.1 — Test Strategy Framework`; `§ 6.3 — Test Execution and Evidence`; `§ 6.5 — Test Review Layering`; `§ 3.7 — Quality` (`/gse-review`). Glossary: test strategy, test evidence, finding, triage.

## Measuring quality

### Key ideas

**Signals, not opinions.** "All done, tests pass" from the agent is a claim; a green signal is a fact. Four signals on CalcApp: lint (`npm run lint`: rule breaks, suspicious code, without running it), tests (`npm run test:run`: the behaviour you specified still holds), coverage (`npm run test:coverage`: which lines the tests executed), build (`npm run build`: the app compiles and packages).

**Coverage is not quality** (Inozemtseva & Holmes, 2014). Coverage counts the lines a test executed, not what it checked: a test with no assertion gives 100 % and proves nothing; files no test loads may not even appear in the table; low coverage is a warning, high coverage is not a proof. Better check: break the code — does a test fail? (the mutant trick of day 2).

**Continuous integration** (Fowler, 2006): the same checks, on a clean machine, at every push — install, lint, tests with coverage, build, green or red. Red means: stop and fix before anything else is merged.

**Real case: green tests, red build.** In our rehearsal of this exercise, `npm run test:run` was green and the 7-reviewer `/gse-review` had passed, yet the CI went red at the build step: `tsc -b` (the first half of `npm run build`) found a type error — `tests/policy/lint.test.ts` cannot find module `node:child_process`. Vitest runs the tests without type-checking, and the reviewers read the code without compiling it; only the build looked at the types. Coverage that evening: 99 % of statements. The CI caught what the review missed (GSE-One fixed it later as finding RVW-033). The lesson: **each check sees a different thing — green tests ≠ green build.** Before you say "done", run `npm run build`, and read the CI.

### How GSE-One solves it (concept only)

*The problem:* the agent says "done"; nothing says how healthy the project is.

- `/gse-health` scores the project on up to 8 dimensions: tests passing, review findings, git hygiene, requirements coverage, traceability…
- In Lightweight mode it keeps 3 of them: tests, review findings, git hygiene.
- Tests leave evidence; the review reads the results of your tools, not the agent's word.

### Exercise — Measure Your CalcApp (about 15 minutes)

*Measuring quality*

**Goal:** Three measures of the quality of your code (the quality kit was checked this morning).

**Steps:**

1. Open a second terminal (opencode keeps the first one): `cd ~/ai4se/calcapp/.worktrees/<your first task's folder>` — its worktree, the task's own folder with its own branch (`git worktree list` shows it: the sprint code lives there until `/gse-deliver`), then `npm run lint`: how many problems? **Yours alone:** the count depends on the code your agent wrote for your requirements; zero is possible.
2. In the same folder, `npm run test:coverage`: which percentage? Which source files are missing from the table, and why? (e.g. if no test imports `ExpenseForm.tsx`, it does not show 0 %: it is not listed at all.) **Your own answer:** your table differs from your neighbour's.
3. Back in opencode (first terminal), reason about what coverage hides: « In my project ~/ai4se/calcapp, including my tasks' worktrees (their own folders under .worktrees/), which source files does no test load, and which test runs the total computation without checking its result (for example, that 42.50 Food + 7.50 Transport gives 50.00)? » Ask « why? » at least once, until you understand why a high percentage is not a proof.
4. In the second terminal, `gh run list --limit 3`: your last CI runs, ✓ green or X red. Then `gh run view` and pick the last run: which steps ran? **Yours alone:** the colour depends on your last push.
5. If your last run is red, or if you wonder why the CI checks more than the tests, ask opencode: « In my project ~/ai4se/calcapp, my last CI run on GitHub is green / red: explain which checks it runs and how the tests can be green while the build is red. »
6. Back in opencode: `/gse-health`; compare with your three numbers. Its scores (0 to 10 per dimension) come from what GSE-One recorded — tests, review findings, git — not from lint or coverage. Ask: « Which of my health scores reflects my lint count, my coverage percentage and my CI colour, and which of these measures does it not see at all? »
7. Note your measures: ask opencode « In my project ~/ai4se/calcapp, add to `docs/tracking.md` my lint count, my coverage percentage, the colour of my last CI run and my overall health score. » **Your own decision:** add one sentence — which measure you trust most, and why.
8. If GSE-One offers to go on (fix, deliver): answer **« Stop here, I continue in the next practice. »**

**Done when:** The three numbers and the CI colour are in the tracking sheet (ask opencode to note them in `docs/tracking.md`).

**If stuck:** No CI run? Your work is not pushed: `git push mine --all`. Then your tutor window → raise your hand.

**Going further:** In `/gse-health`, compare the test pass rate with the requirements coverage: which requirement has no test yet? Add it to the backlog with `/gse-backlog add "test for REQ-00x"`.

**Debrief:** What does coverage not tell you? Hint: a file that no test uses is missing from the table. And are green tests a green build? (Each check sees a different thing.)

**What to remember:**

- Lint, coverage and CI are three different signals.
- A high coverage is not a proof: a test can run code without checking its result.
- Green tests can come with a red build: read the whole CI run.

### Links

GSE-One: `§ 7 — Project Health Dashboard`; `§ 6.4 — Coverage Model`. Glossary: lint, coverage, continuous integration, health score.

## References

Fowler (2006), *Continuous Integration*, martinfowler.com. · Inozemtseva, Holmes (2014), *Coverage Is Not Strongly Correlated with Test Suite Effectiveness*, ICSE.
