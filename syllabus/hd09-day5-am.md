# HD09 — Day 5 morning: deployment; your mini-project in short sprints

*AI for Software Engineering (AI4SE), edition 2 — Thursday 10 December 2026, 09:00-12:15.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 5 morning.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 5 | Agenda; update the kit and GSE-One (CalcApp); check your project (`tutor check`) |
| 09:05 | 20 | Deployment (theory) |
| 09:25 | 10 | Deployment — how GSE-One solves it |
| 09:35 | 10 | The sprint session opens: back to your project (`/gse-resume`) |
| 09:45 | 15 | Your card in your project, is it ready? (finish it if not); your stack: choose it, start from it (an existing project keeps its technology); collect and assess |
| 10:00 | 45 | PRACTICE-23 Your first sprint: your trainer's advice, the plan, then the requirements (on two models: optional appendix « Compare Two Models », hd12) |
| 10:45 | 15 | Break |
| 11:00 | 75 | Your sprints go on, at your own pace: 3 points, deliver, push |
| 12:15 | 60 | Lunch |

## Learning goals

At the end of this half-day you can:

1. Describe the path from code to a running service: build, image, container, server, address.
2. Say where configuration and secrets live, and what to do when a secret has leaked.
3. Tell a build log from a runtime log, and explain why you roll back before you debug.
4. Run short sprints on your own project in Full mode, the cycle you ran on CalcApp: decide on your trainer's advice, then plan, requirements, tests, production, review, delivery.

## Welcome: back to your project

### Key ideas

**Today.** 09:00 update the kit and GSE-One, then check your project (`tutor check`, until « All OK. ») · 09:05 deployment (the last new cycle of the course) · 09:45 your card ready, your stack, then collect and assess · 10:00 your sprints of 3 points: your trainer's advice, the plan, then the requirements · then your sprints at your own pace · 15:50 deliver your current sprint, save the day (`/gse-pause`, push) · 16:00 your day review, about 7 minutes each. Deploying your project is an optional appendix (end of hd12), once you have delivered an increment.

**Update the kit and GSE-One** (09:00, about 3 minutes). You are in a terminal; opencode is not open yet.

1. Start opencode in CalcApp: `cd ~/ai4se/calcapp && opencode`
2. In opencode: « Run "~/ai4se/ai4se-kit/tutor update", then "~/ai4se/ai4se-kit/tutor gse" in this folder. Show me what each command printed. »
3. CalcApp says « already at … » or shows a commit « chore: GSE-One … ». Then type `/exit`. Your own project is brought up to date by « Check your project ».

Manual variant — you are in a terminal:

```bash
~/ai4se/ai4se-kit/tutor update
cd ~/ai4se/calcapp && ~/ai4se/ai4se-kit/tutor gse
```

**Check your project** — everyone, every morning, in a terminal, opencode closed. Your mini-project: `cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor check`. A project you already had: go to its folder, then `~/ai4se/ai4se-kit/tutor check`. It changes nothing; it checks, in order: git, that your tutor window can read the folder, the GitHub repository (public), `.env` kept out of git, your card, GSE-One (started, at the course version, committed), the label `gse-advisor` and your trainer on the repository, and that everything is pushed. Every line must say `OK`. A `TO DO` line gives its fix command: run it, then run the check again, until the last line says `All OK.` A `LATER` line is checked once the lines above it are `OK`. Go on when the last line says « All OK. » — on day 5, when only « label gse-advisor » and « trainer » still say « TO DO »: « Invite your trainer » (next).

**Invite your trainer** — everyone, once, on day 5. Before you start, check: you are in the terminal, in your project's folder, and `tutor check` says `OK` on every line except « label gse-advisor » and « trainer ». Not yet? « Check your project ». Then invite your trainer to your repository — your trainer receives an e-mail:

```bash
# in your project's folder (step 2 of « Check Your Project »)
r=$(gh repo view --json nameWithOwner -q .nameWithOwner)
gh label create gse-advisor --color 5319E7 --force
# invites the trainer
gh api -X PUT "repos/$r/collaborators/nicolasguelfi"
```

Check again — the last line must say « All OK. »: `~/ai4se/ai4se-kit/tutor check`. « trainer invited » is OK: your trainer accepts it. Why: `/gse-plan` shows only the issues labelled `gse-advisor`, and only a collaborator can label an issue — without them, your trainer's advice never reaches you. (One command does both: `~/ai4se/ai4se-kit/tutor invite`.)

**Back to your project** (09:35, first step of the sprint session). In the folder you checked: `opencode`, then `/gse-resume` in opencode. It should say: Full mode, stopped before `/gse-collect`.

**Your path to the first sprint** — everyone, in this order: « Check your project » · « Invite your trainer » (day 5) · « Back to your project » · « Your card in your project » · « Is your card ready? » · « Finish your card » (only after « NOT READY ») · « Choose your stack » and « Start from your stack » (a new project) or « Existing project: keep your technology » (a project you already had) · « Collect and assess » · then your sprints. Missed day 4? First the sheet « Your Project Card », then steps 1 to 3 of the sheet « Start Your Mini-Project in Full Mode » (hd08).

## Deployment

### Key ideas

**From code to a service.** Code (your repository, at a tag) → build (install, test, compile) → image (all it needs to run, frozen) → container (the image, running on a server) → address (a name and HTTPS). "It works on my machine" is not a service: another machine, other versions, and nobody there to restart it. Build once, deploy the same image everywhere, so that what you tested is what runs; every step is a script, not a memory (Humble & Farley, 2010).

**Image and container** (Merkel, 2014). An *image* is a frozen package: system, runtime, your built app. A *container* is one running copy of an image, isolated; restart it and it starts fresh. The *Dockerfile* is the recipe of the image, versioned with the code. Each course stack ships a tested one, in two stages: stage 1 builds and tests your app with all the tools; stage 2 starts from a fresh image and keeps only what runs it — stage 1 is thrown away, and a failing test means no image. The TypeScript stack (simplified here):

```dockerfile
# stage 1: build
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run test:run && npm run build
# stage 2: run
FROM node:22-alpine
ENV PORT=3000 DATA_DIR=/data
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY --from=build /app/dist ./dist
EXPOSE 3000
HEALTHCHECK CMD wget -q -O /dev/null http://127.0.0.1:3000/
CMD ["npm", "start"]
```

The Python stack has the same two stages: stage 1 (python:3.12-slim + uv) installs the locked libraries, runs `uv run --frozen pytest -q`, then removes the test tools (`uv sync --frozen --no-dev`); stage 2 copies the app and its libraries into a fresh python:3.12-slim and runs `python -m app` on port 8000. In the TypeScript stack Node does two jobs — build tool in stage 1, server in stage 2; a site with no server of its own, like CalcApp, uses Node only to build and a small web server (nginx) to run.

**The server and the address.** A *server* is a machine that runs your containers day and night — not your laptop. Your container listens on a *port* (TypeScript stack: `3000`, Python stack: `8000`); the server routes the address to it. A *domain* points to the server, and a certificate gives *HTTPS* so the browser trusts it. A *deployment platform* does the chores: it fetches your repository, builds the image, runs the container, routes the domain and restarts the container when it crashes. Your part: a Dockerfile that builds, an app that listens on the expected port, and a configuration kept out of the code.

**Configuration and secrets.** Same image, different places: what changes between your laptop and the server is the *configuration*, read from *environment variables* (`PORT`, a database address, an API key) (The Twelve-Factor App, factor III). *Secrets* — keys, passwords, tokens — never go in the code: `.env` is in `.gitignore`, and a committed `.env.example` lists the names only. A pushed secret is public: deleting the commit is not enough, because clones and forks keep it — **revoke the key**. Meli et al. (2019) found secrets leaked in over 100,000 public GitHub repositories, with thousands of new ones every day.

**Logs: what really happened.** The *build log* is written while the image is built: it shows the install, test or compile step that failed (day 4's CI again). The *runtime log* is written while the container runs: crashes, errors, the requests it received. In the course, you have no Coolify dashboard: the runtime log is in opencode with `/gse-deploy --logs` (`--lines 300` for more); the build log is your trainer's — a failed build leaves no runtime log, and its usual cause is a test failing in stage 1 of the Dockerfile, so run the same tests on your machine (`npm run test:run` or `uv run pytest`). The app writes to its standard output and the platform collects it (Twelve-Factor, factor XI). Read for the first error, not the last line. A *health check* is an address the platform calls to know the container is alive — but **healthy ≠ the right version**: compare the commit that is live with the one you pushed.

**When it breaks: roll back.** Roll back first, debug after: redeploy the last version that worked. That is only possible if you kept it — tagged releases, the previous image, one change per deployment. Data is the hard part: a changed database does not go back by itself. Teams measure how often a change fails and how long it takes to restore the service (Forsgren et al., 2018). A deployment you cannot undo is a bet.

### How GSE-One solves it (concept only)

*The problem:* going live takes many steps a beginner does not know, and a half-done deployment is hard to resume.

- `/gse-deploy` guides the whole path in one flow, from the server to the live address.
- It writes a Dockerfile only if your project has none, picked by project type and shown to you first: CalcApp's own Dockerfile is kept.
- Its state is a file, `.gse/deploy.json`: the steps already done are skipped on a re-run, so an interrupted deployment resumes.
- After deploying, it checks that the app answers — and that the live version is the one you pushed.

**Deploying your project.** You deploy when a sprint plans it, once an increment is delivered. Ask your trainer
for the course file first, then follow [deploying your mini-project](deploy-target.md). Without the file,
`/gse-deploy` asks for your role and offers a paid server (« Solo »): stop and ask your trainer.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 3.8 — Deployment`; the activity `~/ai4se/gensem/gse-one/src/activities/deploy.md` (Phase 6 — Deploy Application). Glossary: container, image, Dockerfile, environment variable, secret, logs, health check, rollback.

## Your mini-project in short sprints

### Key ideas

**Each sprint, in Full mode — the cycle you ran on CalcApp:** plan (`/gse-plan`) → requirements (`/gse-reqs`) → design if needed (`/gse-design`) → tests (`/gse-tests`) → production (`/gse-produce`) → review (`/gse-review`) → fix if needed (`/gse-fix`) → delivery (`/gse-deliver`) → capitalisation (`/gse-compound`). A short sprint may deliver only some artefacts: the first one often delivers only the plan and the requirements. Each sprint 3 complexity points (one to two hours; set once in `.gse/config.yaml`, the default is 10), opened by `/gse-plan --strategic` and closed by `/gse-deliver` and a push (in opencode: « Push every branch of this project to "origin" and show me the result. »; manual variant, in a second terminal: `cd ~/ai4se/miniproject && git push --all origin`), then the next one — often 4 to 8 sprints in all; every extra idea goes to `/gse-backlog`. The 3-question grid at every Gate; push before each break and every evening. No common milestone: each learner goes at their own pace. Day 5: your current sprint delivered and pushed before the day review (16:00) · day 6: your last sprint delivered at the closure (15:00), then the freeze.

**Short sprints, long reviews.** The full review runs seven agents: with 3-point sprints its cost is almost fixed. Two sprints out of three, ask only for the devil's advocate review — in opencode: « For this sprint, run only the devil's advocate review, not the full review. The full review comes back every third sprint. » (`/gse-review --devil-only`); every third sprint, the full review (`/gse-review`). The agent does not remember this rhythm: count your sprints. While a review runs: see FAQ 20.

**Your card in your project** (09:45) — everyone, first. In opencode: « Check that "docs/project.md" exists in this project. If it is missing, copy it from "~/ai4se/miniproject/docs/project.md". If "git ls-files docs/project.md" lists nothing, commit it with the message "docs: add my project card". Then show me its headings. » (an existing project worked in its own folder on day 4: its card stayed in `~/ai4se/miniproject`). Manual variant, in a second terminal, in your project folder: `mkdir -p docs && cp -n ~/ai4se/miniproject/docs/project.md docs/project.md; git add docs/project.md && { git diff --cached --quiet -- docs/project.md || git commit -m "docs: add my project card"; }`.

**Is your card ready?** — everyone. In opencode: « Check my project card "docs/project.md" against this list, and change nothing: (1) the first line names the project, and every heading is filled: "User", "Problem", "Requirements", "Out of scope", "Open questions", "Technology", "Demo"; (2) 2 to 4 requirements, each with one concrete example with numbers that a test can check; (3) no open question changes the choice of the technology (the data to keep, the kind of screen, a special computation); (4) "Technology" names a technology. Answer "READY", or "NOT READY:" followed by the list of what is missing. » « READY »: « Choose your stack » (a new project) or « Existing project: keep your technology » (a project you already had). « NOT READY »: « Finish your card ».

**Finish your card** — only if the check said « NOT READY ». In opencode:

1. « Help me finish my project card "docs/project.md". Take the missing points of your last check one by one: ask me questions, challenge the scope, propose smaller options. Write my answers in "docs/project.md" after each point. Write no code. »
2. When every missing point is written: « Update "docs/intent.md" from "docs/project.md" so that GSE-One works on my finished card. Show me what changed, then commit both files with the message "docs: finish my project card". » Manual variant of the commit, in a second terminal, in your project's folder: `git add docs/project.md docs/intent.md && git commit -m "docs: finish my project card"`.
3. Check your card again (« Is your card ready? ») until it says « READY ».

**Choose your stack** — a new project, once your card is « READY ». Your card was written before the two course stacks existed. In opencode: « Read "docs/project.md" and the guides of the course stacks: "~/ai4se/ai4se-kit/starters/webapp-ts/STACK.md" and "~/ai4se/ai4se-kit/starters/webapp-py/STACK.md". Which stack fits my project best, and why? Give me the main reason against the other one too. » Read the answer, decide yourself, and write your choice and your reason in the tracking sheet.

**Start from your stack** (before your first sprint, before any code). Your project uses one of the two course stacks, ready for the course server ([deploying your mini-project](deploy-target.md)). You are in opencode, in your project.

1. Ask opencode to install the stack you chose, test it, then save it — TypeScript: « In "~/ai4se/miniproject", run "~/ai4se/ai4se-kit/tutor stack ts", then "npm install && npm run test:run". When every test passes, commit all the files with the message "chore: start from the course stack" and push the branch "main". Show me the result. » Python: « In "~/ai4se/miniproject", run "~/ai4se/ai4se-kit/tutor stack py", then "uv sync && uv run pytest". When every test passes, commit all the files with the message "chore: start from the course stack" and push the branch "main". Show me the result. »
2. Then: « Read "STACK.md" and follow it for every change. My project is described in "docs/project.md": the example of the starter is only a model. »

Manual variant — the whole path in the same terminal: in opencode, type `/exit`; run the block of your stack (its last line starts opencode again); then in opencode: « Read "STACK.md" and follow it for every change. My project is described in "docs/project.md": the example of the starter is only a model. » TypeScript:

```bash
cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor stack ts
npm install && npm run test:run
git add . && git commit -m "chore: start from the course stack" && git push origin main
opencode
```

Python:

```bash
cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor stack py
uv sync && uv run pytest
git add . && git commit -m "chore: start from the course stack" && git push origin main
opencode
```

`tutor stack` never overwrites your files and never touches `docs/`, `.gse/`, `.opencode/` or `AGENTS.md`.

**Existing project: keep your technology.** A project you already had does not install a starter (`tutor stack` refuses a folder that already holds application code). At your first `/gse-reqs`, add this requirement: « The app meets the deployment contract of the TypeScript course stack (or: the Python course stack): "~/ai4se/ai4se-kit/tutor stack ts --check" (or "~/ai4se/ai4se-kit/tutor stack py --check") says it is met. » Later, to deploy it: « Existing project: adapt to a stack », in the appendix at the end of hd12. Another language: you show your project on your laptop.

**Collect and assess** — everyone, once, before your first sprint. In opencode, type `/gse-collect`: GSE-One lists what your project holds (the card, the intent of day 4, the code of your stack or of your project). Then type `/gse-assess`: GSE-One compares it with your goals and first asks the open questions of your card that it must settle now — answer them. Read its summary — covered, partial, missing: your first sprint starts from it. These are GSE-One commands: type them in opencode only.

**Your commands, in one file.** Every prompt and command of days 5 and 6, in order, the deployment appendix included: download it from the slide « Your Commands, in One File ».

**From one sprint to the next: one list of requirements.** Your requirements are carried over from sprint to sprint: the latest `docs/sprints/sprint-NN/reqs.md` always holds all of them, so you never rewrite the earlier ones. At the end of a sprint, the capitalisation prepares the next sprint's folder (requirements, design overview, test strategy) and writes an alignment report, `alignment.md`: does every requirement still have its test? When you open the next sprint, the plan shows that report in a few lines and proposes again every task the last sprint did not deliver. In a later sprint, say what you need, e.g. "Users must also be able to sort the list by date." (You can also type /gse-reqs directly.) Before writing a requirement, the agent looks for one of the same feature and proposes, in the approval Gate, to add a new one, modify the existing one, or replace it — a replaced requirement is retired, kept but no longer active. Asking for a new requirement right after a delivery first offers « Start next sprint now »: the delivered sprint is closed.

**Your trainer as advisor, at every sprint.** The trainer reads what you pushed, during the sprints and in the evening, and may leave advice (GitHub issues labelled `gse-advisor`). `/gse-plan` shows it when the next sprint opens: decide each one with the 3-question grid — accept, keep for later, or decline with a reason.

### Exercise — Your Mini-Project in Short Sprints (a day and a half, in short sprints)

*All topics, on your mini-project (Full mode)*

**Goal:** Apply the cycle you learned on CalcApp, on your own, in Full mode — in short sprints that may each deliver only some artefacts, with your trainer as advisor.

**For:** Everyone, on your own project: a new project or a project you already had.

**0. Before you start:** Your first sprint: the slides from « Your Path to the First Sprint » to « Your Rhythm: 3 Points per Sprint » are done: `/gse-assess` is done and you are in opencode, in your project. A later sprint: the previous sprint is delivered with `/gse-deliver` and pushed. Day 6: the slide « Back to Your Project: Next Sprint » first.

**Steps:**

1. Each sprint is small — 3 complexity points, one to two hours. Once, before your first sprint, type in opencode: « Set my sprint budget to 3 complexity points in ".gse/config.yaml". » (the default is 10). `/gse-plan --strategic` opens each sprint: first your trainer's advice (GitHub issues labelled `gse-advisor`) — decide each one with the 3-question grid: accept, keep for later, or decline with a reason; then choose the tasks: the plan also proposes again the tasks that the last sprint did not deliver, and shows `alignment.md` (does every requirement still have its test?). What does not fit goes to the backlog (`/gse-backlog`).
2. First sprint: `/gse-reqs` — 2 to 5 requirements with Given / When / Then acceptance criteria, at least one of them a measurable non-functional requirement (optional: appendix « Compare Two Models », the same instruction on two models). Your requirements stay from one sprint to the next. In later sprints, run `/gse-reqs` only for a new or changed requirement: GSE-One first looks for an existing requirement on the same feature, and at the approval Gate it proposes to add, modify or replace it — you decide.
3. Then the rest of the cycle, as on CalcApp: `/gse-design` if a task needs an architecture choice, `/gse-tests` (the test strategy), `/gse-produce` task by task (its branch, its acceptance test first, seen failing, then the code), `/gse-review`, and `/gse-fix` if the review finds HIGH or MEDIUM problems. A short sprint may stop earlier: the first one often delivers only the plan and the requirements.
4. At every Gate, the 3-question grid: at least one change or one refusal per activity, in the tracking sheet.
5. `/gse-deliver` closes the sprint: the finished tasks go to `main` (an unfinished task: « Deliver partial », the next `/gse-plan` offers it again); `/gse-compound` writes down its lessons, prepares the folder of the next sprint and writes `alignment.md`, which the next `/gse-plan` shows. Push (`git push --all origin`): your trainer reads your project and can leave advice, which you see when you open a later sprint. Then open the next sprint, at your own pace.
6. Day 5, before the day review: deliver your current sprint (an unfinished task: « Deliver partial »), then `/gse-pause` and push. Then your day review: about 7 minutes, 4 or 5 questions of the slide « Your Day Review ».
7. Day 6: the same rhythm until the closure; the last sprint holds the empty-shell hunt and the README, then the delivery (sheet « Deliver, Then Freeze »).

**Done when:** Every sprint delivered on `main` and pushed. End of day 5: your day review given. Day 6, at the closure: your last sprint delivered on `main`.

**Mid-point:** Day 5, the day review — what works, what is still open, your first sprint of day 6.

**If stuck:** Your tutor window (project outside `~/ai4se`? in its folder, `~/ai4se/ai4se-kit/tutor add "$PWD"`) → your orientation page, "When the agent drifts" → raise your hand. No recovery tag: the project is yours.

**Debrief:** Your day review (day 5) and your final review (day 6): how many sprints did you deliver? Which advice did you accept, keep or decline, and why?

### Frequent errors

- A plan over 10 points "because each task is small" → move tasks to the backlog now, not tomorrow at 11:00.
- A new requirement that repeats an existing one → when the agent proposes « modify » or « replace », check the existing requirement before choosing « add ».
- Forgetting the budget → GSE-One plans sprints of 10 points; set it to 3 once, before your first sprint.

### Links

GSE-One: `§ 14 — Standard Activity Groups (Lifecycle Phases)`; `§ 8 — Complexity Budget`; `§ 3.6 — Engineering` (`/gse-reqs`, `/gse-produce`); `§ 3.7 — Quality` (`/gse-review`); `§ 3.4 — Backlog`. Glossary: modes, complexity budget, backlog, requirement, acceptance criteria, finding, sprint consolidation, alignment report, retired, sprint freeze.

## References

Forsgren, Humble, Kim (2018), *Accelerate*. · Humble, Farley (2010), *Continuous Delivery*. · Meli, McNiece, Reaves (2019), *How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories*, NDSS. · Merkel (2014), *Docker: Lightweight Linux Containers for Consistent Development and Deployment*, Linux Journal. · Wiggins (2011), *The Twelve-Factor App*, 12factor.net.
