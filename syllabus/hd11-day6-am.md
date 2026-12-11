# HD11 — Day 6 until the closure: your last sprints, deliver, freeze

*AI for Software Engineering (AI4SE), edition 2 — Friday 11 December 2026, 09:00-15:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 6 morning.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 15 | Agenda (2), then the session opens: PRACTICE-24 « Your Last Sprints », back to your project (`tutor update`, `tutor check` until « All OK. », `/gse-resume`, then `/gse-plan --strategic`) (13) |
| 09:15 | 75 | Your last sprints, at your own pace: 3 points, deliver, push |
| 10:30 | 15 | Break |
| 10:45 | 120 | Your last sprints go on |
| 12:45 | 60 | Lunch |
| 13:45 | 15 | Your last sprint goes on |
| 14:00 | 30 | The last task: empty shells and README (sheet « Deliver, Then Freeze », step 1), then your final demo slides (sections « Prepare your final demo » and « Finish your demo slides ») |
| 14:30 | 20 | PRACTICE-25 — Deliver, tag `demo`, push |
| 14:50 | 10 | PRACTICE-26 — Hand in your sessions (sheet « Hand In Your Sessions »): the closure at 15:00 |

## Learning goals

At the end of this half-day you can:

1. Open each sprint with your trainer's advice, and decide on it with a reason.
2. Finish rather than start: hold the closure time by cutting scope.
3. Deliver with GSE-One in Full mode, after its review, and decide on a HIGH finding.
4. Find the empty shells of your own app and state its known limits in the README.
5. Say in one line each where your project stands on AI, personal data, licences and secrets.

## Welcome and the finish line

### Key ideas

**Today.** 09:15 your last sprints, at your own pace · from about 14:00, the last task: empty shells and README, then your final demo slides with opencode · 14:30 deliver, tag `demo`, push · 14:50 hand in your sessions: the **closure** at 15:00, then no more change · 15:00 your demo and final review, about 11 minutes each · 16:30 open discussion on the training · 16:45 the evaluation questionnaire, certificates, resources. First, in a terminal: `~/ai4se/ai4se-kit/tutor update`, then in your project folder `~/ai4se/ai4se-kit/tutor check` until the last line says « All OK. » (run each fix it gives); then `opencode`, `/gse-resume` and `/gse-plan --strategic`.

**Each sprint opens with `/gse-plan --strategic`**: your trainer's advice (accept, keep for later, or decline with a reason), the tasks not delivered, then 3 points. Each sprint ends with `/gse-deliver` and a push.

**Finish, do not start.** Finish the task in progress; start a new one only if it fits before the closure. `/gse-status`: what is left? Move what will not make it to the backlog. Every task's tests green before the delivery. Note the moments you will show in your demo: a Gate you changed, a finding, a refusal. A small thing that works beats a big one that does not run.

The last task, the delivery and the closure: section « Deliver, then freeze » below.

### Frequent errors

- Starting a big task after lunch → it will not be delivered at 15:00; put it in the backlog and show it in your demo slides (« Delivered »: in the backlog).
- A sprint not pushed → the trainer cannot read it, and you lose the advice for your next sprint.

### Links

GSE-One: `§ 8 — Complexity Budget`; `§ 3.4 — Backlog`; `§ 3.7 — Quality` (`/gse-review` before delivery). Glossary: complexity budget, backlog, deliver.

## Deliver, then freeze

### Key ideas

**The last task of your last sprint** (from about 14:00), done through GSE-One like any task, on its task branch. An *empty shell* looks finished but does nothing — a button with no action, a function that raises `NotImplemented`, a `TODO`, fake data. Find them before your audience does: remove them, or list them as known limits. Then `/gse-deliver` delivers everything, README included.

**The closure (15:00)**: deliver, tag `demo`, push, hand in your sessions; then the **freeze** — no more change to the app's code. Once delivered, the sprint is closed: a limit found now is said in the demo and becomes the first task of the next sprint (`/gse-task` opens it — this is also how you keep developing after the course).

**README: your project card.** The last task of your sprint. What a reader sees first on GitHub:

```markdown
# <Project name>
<One sentence: who it is for, which problem it solves.>

## Run it
<the commands to install and start it>

## Live
<the address — CalcApp's if this project is not deployed>

## Known limits
- <what does not work yet; each empty shell you kept>

## Ethics and compliance
- AI: <does the app use AI? risk level under the AI Act; how users are told>
- Personal data: <which, where, why, how long — or "none">
- Licences: <this repository's licence; dependencies checked; any doubt>
- Secrets: <.env never committed; history checked>
```

**Ethics and compliance, one line each** (recall: [hd01 § EU AI Act and rules for this week](hd01-day1-am.md#eu-ai-act-and-rules-for-this-week)). *AI Act* (Regulation (EU) 2024/1689): the risk level of what you build, and transparency — people must know they deal with an AI. *Personal data* (GDPR): keep the fewest; demo with made-up data. *Licences*: may you use your dependencies this way (`npm view react license`, `pip show requests`)? *Secrets*: never in git — `git log --all --oneline -- .env` prints nothing; a leaked key is revoked, not just deleted. « Not sure, because… » is a valid answer. These lines come back in the open discussion of the afternoon.

Saying your limits yourself is part of the delivery.

## Prepare your final demo

### Key ideas

**Your final demo: 7 minutes of slides, then about 3 minutes of your app live** (afternoon sheet, « Your demo and final review »). The slides are a Markdown file of your project, `docs/demo/slides.md`, written by opencode from what GSE-One recorded (`.gse/`, `docs/`) and from your code — about 20 minutes, after the README card and before the delivery.

In opencode, in your project:

« Add a doc task to this sprint: write my final demo slides in docs/demo/slides.md, in Markdown, one slide per part, slides separated by a line ---, from this project's GSE-One files (.gse/, docs/) and its code. 7 minutes in all:
1. Intro (1 min): the domain, the user, the goals of the product.
2. Delivered (2 min): three tables. Features: requirement id, name, delivered or in the backlog. Qualities: non-functional requirement id, quality, target, met or not. Artefacts: code, tests, specification and design documents, with their path.
3. Numbers (2 min): lines of code, tests and docs, counted with git ls-files and wc -l; the test coverage table (TypeScript: install @vitest/coverage-v8 at the version of vitest, then npx vitest run --coverage; Python: uv run --with pytest-cov pytest --cov=app --cov-report=term-missing, then delete .coverage). Put the commands you ran and their output in a last slide « Appendix »; invent no number.
4. GSE-One (2 min): two empty lists, « Strengths » and « Weaknesses ». I write them myself.
Show me the file, then commit it with the files the coverage tool changed. »

## Finish your demo slides

### Key ideas

About 10 minutes. Part 4 with your own words, and the check of the numbers — in opencode, one prompt at a time:

« Help me write part 4 « GSE-One » of docs/demo/slides.md: ask me one question at a time for 3 strengths and 3 weaknesses of GSE-One, each with a moment I lived in this project. Write my answers in my own words; change nothing else in the file. »

« Check the numbers of part 3 of docs/demo/slides.md: run again the commands of its « Appendix » slide, show me their raw output next to the numbers of part 3, and correct part 3 and « Appendix » where they differ. Then commit docs/demo/slides.md with the message « docs: final demo slides ». »

Read the file in the Markdown preview (Ctrl+Shift+V; macOS: Cmd+Shift+V).

### Demo slides: manual variant

Write part 4 in your editor, then check the numbers in a terminal:

1. Write part 4 yourself: 3 strengths and 3 weaknesses of GSE-One, each with a moment you lived.
2. Check the sizes in a terminal:

```bash
# a project you already had: cd followed by its path
cd ~/ai4se/miniproject
# lines of code, tests and docs, in the files git keeps
echo "code:  $(git ls-files -- src server app | xargs cat | wc -l)"
echo "tests: $(git ls-files -- tests | xargs cat | wc -l)"
echo "docs:  $(git ls-files -- docs README.md | xargs cat | wc -l)"
```

3. Coverage, TypeScript stack:

```bash
# installs the coverage tool at the version of vitest
npm install -D "@vitest/coverage-v8@$(node -p "require('vitest/package.json').version")"
npx vitest run --coverage --coverage.include="src/**" --coverage.include="server/**"
git add package.json package-lock.json && git commit -m "test: add the coverage tool"
```

   Coverage, Python stack:

```bash
uv run --with pytest-cov pytest --cov=app --cov-report=term-missing
# removes the coverage data file
rm -f .coverage
```

4. Compare with part 3 and « Appendix », correct the file where the numbers differ, read it in the Markdown preview (Ctrl+Shift+V; macOS: Cmd+Shift+V), then save:

```bash
git add docs/demo/slides.md && git commit -m "docs: final demo slides"
```

### Exercise — Deliver, Then Freeze (about 20 minutes)

*Code review, living documentation, delivery*

**Goal:** A version you can present, honest about its limits.

**For:** Everyone.

**0. Before you start:** Your last sprint is open in opencode (slide « Back to Your Project: Next Sprint »), and its other tasks are finished or moved to the backlog (slide « Before the Closure: Finish, Do Not Start »).

**Steps:**

1. First, the last task of your last sprint, through GSE-One like any other (on its task branch): hunt the empty shells (`git grep -n -E "NotImplemented|TODO|FIXME"`, click every button, run your demo); write the README project card (pitch, how to run it, live address if deployed (appendix), "Known limits", an "Ethics and compliance" section: AI in the app? Personal data, licences, secrets — one line each).
2. When the trainer calls it, `/gse-deliver` of your last sprint, after its `/gse-review`: a HIGH finding stops the merge until you decide (fix it, or accept the risk as a recorded decision). Choose the merge strategy at the Gate.
3. Push the delivery, then mark it as the demo version (a tag, not a commit). In opencode: « Push the branch "main" with its tags to "origin", then create the tag "demo" on "main" and push it. Show me the result. » Manual variant, in a second terminal: `cd ~/ai4se/miniproject && git push origin main --tags && git tag demo main && git push origin demo`.
4. Then the freeze: no more change to the app's code. Next: hand in your sessions (sheet « Hand In Your Sessions »); that is the closure. Your demo and final review follow (slide « Your Demo and Final Review »).
5. A limit found after the delivery? Say it yourself in the demo; it becomes the first task of the next sprint.

**Done when:** The tag `demo` is on GitHub, on the delivered commit, and its README shows the project card and the known limits.

**Mid-point:** The delivery is on `main`, tagged `demo` and pushed; the freeze starts.

**If stuck:** A HIGH finding blocks the merge? Small: fix it now. Otherwise accept the risk at the Gate and list it in the known limits. Then your tutor window → raise your hand.

**Debrief:** How many empty shells did you find? Which limit would you rather say yourself than have a visitor find? After the course: the delivered sprint is closed; `/gse-task` (or `/gse-plan`) opens the next one — new task branches, a new `/gse-deliver`.


### Exercise — Hand In Your Sessions (about 10 minutes)

*Reproducibility, data protection*

**Goal:** Your trainer receives the opencode sessions of your mini-project, password-protected, to study how GSE-One and the agent worked with you.

**For:** Everyone, once the tag « demo » is pushed.

**0. Before you start:** The tag `demo` is on GitHub (sheet « Deliver, Then Freeze »); the trainer has given the room's zip password; if your project never deployed on the course server, the course file your trainer sent you is at hand (you will paste only its `COOLIFY_API_TOKEN=` line).

**Steps:**

1. Open a plain terminal — not opencode, not the tutor window: the password you type must never land in a session. Run `~/ai4se/ai4se-kit/tutor update`.
2. `cd ~/ai4se/miniproject` (your mini-project's folder, the one with the `.env`).
3. `~/ai4se/ai4se-kit/tutor sessions`. It lists the opencode sessions of this project, sub-agent sessions included. Read the list, then type `yes`.
4. Type the room's password twice (nothing shows while you type).
5. Only if it asks « Course key: »: paste the `COOLIFY_API_TOKEN=…` line of the course file (nothing shows; it is not saved).
6. Read the end. It must say « Received: the server stored exactly your file. » It also says how many times the course key appears in your sessions: if it is not 0, tell your trainer.

**Done when:** The command printed « Received: the server stored exactly your file. »

**If stuck:** « zip not found » (Ubuntu/WSL): `sudo apt-get install -y zip`, then step 3 again. The sending failed: your zip is kept in `~/ai4se/sessions-export/`; in the same folder, `~/ai4se/ai4se-kit/tutor sessions --send` sends it again. « no opencode session found »: you are not in your mini-project's folder. Then raise your hand.

**Debrief:** What will your trainer see in your sessions that your code alone does not show?

### Frequent errors

- Adding "one last feature" after 15:00 → it is the one that breaks the demo; write it in the backlog.
- Writing the README after `/gse-deliver` → the sprint is closed; it would need a new sprint. Write it before the delivery, as the last task.
- Forgetting to push the tag → `git push origin demo`; check the tag on GitHub.
- `.env` found in the history → do not just delete the file: tell the trainer and revoke the key.

### Links

GSE-One: `§ 3.7 — Quality` (`/gse-review` before delivery); `§ 10.4 — Merge Strategy (Gate Decision)`; `§ 10.6 — Safety and Recovery` (backup tags); `§ 9 — Guardrails`. Glossary: deliver, freeze, empty stub, known limits, tag, project card, AI Act, licence, secret, personal data.

## References

European Union (2016), *Regulation (EU) 2016/679 (General Data Protection Regulation)*. · European Union (2024), *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*, amended by Regulation (EU) 2026/1744. · Meli, McNiece, Reaves (2019), *How Bad Can It Git?*, NDSS.
