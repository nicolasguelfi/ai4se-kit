# HD09 — Day 5 morning: deployment; your mini-project in short sprints

*AI for Software Engineering (AI4SE), edition 2 — Thursday 10 December 2026, 09:00-12:15.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 5 morning.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 5 | Agenda; update the kit and GSE-One in each project |
| 09:05 | 20 | Deployment (theory) |
| 09:25 | 10 | Deployment — how GSE-One solves it |
| 09:35 | 10 | The sprint session opens: back to your project (`/gse-resume`) |
| 09:45 | 15 | Your stack: choose it, start from it (an existing project keeps its technology) |
| 10:00 | 45 | PRACTICE-23 Your first sprint: your trainer's advice, the plan, then the requirements on two models (PRACTICE-24) |
| 10:45 | 15 | Break |
| 11:00 | 75 | Your sprints go on, at your own pace: 3 points, deliver, push |
| 12:15 | 60 | Lunch |

## Learning goals

At the end of this half-day you can:

1. Describe the path from code to a running service: build, image, container, server, address.
2. Say where configuration and secrets live, and what to do when a secret has leaked.
3. Tell a build log from a runtime log, and explain why you roll back before you debug.
4. Run short sprints on your own project in Full mode, the cycle you ran on CalcApp: decide on your trainer's advice, then plan, requirements, tests, production, review, delivery.
5. Compare two models on the same instruction with a grid — the structure, not the words.

## Welcome: back to your project

### Key ideas

**Today.** 09:00 update the kit and GSE-One · 09:05 deployment (the last new cycle of the course) · 09:45 your stack · 10:00 your sprints of 3 points: your trainer's advice, the plan, then the requirements on two models · then your sprints at your own pace · 15:50 deliver your current sprint, save the day (`/gse-pause`, push) · 16:00 your day review, about 7 minutes each. Deploying your project is an optional appendix (end of hd12), once you have delivered an increment.

**Update the kit and GSE-One** (09:00, about 3 minutes). You are in a terminal; opencode is not open yet.

1. Start opencode in your project: `cd ~/ai4se/miniproject && opencode`
2. In opencode: « Run "~/ai4se/ai4se-kit/tutor update". Then run "~/ai4se/ai4se-kit/tutor gse" in each of these folders: "~/ai4se/calcapp", "~/ai4se/miniproject". Show me what each command printed. »
3. Each project says « already at … » or shows a commit « chore: GSE-One … ». Then type `/exit`: opencode reads GSE-One again at its next start, at « Back to your project ».

Manual variant — you are in a terminal, run this block, then go on with the theory:

```bash
~/ai4se/ai4se-kit/tutor update
cd ~/ai4se/calcapp && ~/ai4se/ai4se-kit/tutor gse
cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor gse
```

**Back to your project** (09:35, first step of the sprint session). Yesterday you framed it and started it in Full mode. Pick it up where you stopped:

```bash
PROJECT=~/ai4se/miniproject        # your project's folder (created yesterday; an existing project: its own folder)
cd "$PROJECT"
opencode
/gse-resume                        # in opencode
```

Project outside `~/ai4se`? Once: `~/ai4se/ai4se-kit/tutor add "$PROJECT"`, right after the `PROJECT=` line — so your tutor window can read it. `/gse-resume` should say: Full mode, card validated, next step the plan.

## Deployment

### Key ideas

**From code to a service.** Code (your repository, at a tag) → build (install, test, compile) → image (all it needs to run, frozen) → container (the image, running on a server) → address (a name and HTTPS). "It works on my machine" is not a service: another machine, other versions, and nobody there to restart it. Build once, deploy the same image everywhere, so that what you tested is what runs; every step is a script, not a memory (Humble & Farley, 2010).

**Image and container** (Merkel, 2014). An *image* is a frozen package: system, runtime, your built app. A *container* is one running copy of an image, isolated; restart it and it starts fresh. The *Dockerfile* is the recipe of the image, versioned with the code. CalcApp's starter ships a tested one, in two stages — build with Node, run with a small web server, so neither the source code nor Node reaches production (simplified here):

```dockerfile
# stage 1: build
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run test:run && npm run build
# stage 2: run
FROM nginx:1.28-alpine
COPY docker/nginx.conf.template /etc/nginx/templates/default.conf.template
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 3000
HEALTHCHECK CMD wget -q -O /dev/null http://127.0.0.1:3000/
```

**The server and the address.** A *server* is a machine that runs your containers day and night — not your laptop. The container listens on a *port* (CalcApp: `3000`); the server routes the address to it. A *domain* points to the server, and a certificate gives *HTTPS* so the browser trusts it. A *deployment platform* does the chores: it fetches your repository, builds the image, runs the container, routes the domain and restarts the container when it crashes. Your part: a Dockerfile that builds, an app that listens on the expected port, and a configuration kept out of the code.

**Configuration and secrets.** Same image, different places: what changes between your laptop and the server is the *configuration*, read from *environment variables* (`PORT`, a database address, an API key) (The Twelve-Factor App, factor III). *Secrets* — keys, passwords, tokens — never go in the code: `.env` is in `.gitignore`, and a committed `.env.example` lists the names only. A pushed secret is public: deleting the commit is not enough, because clones and forks keep it — **revoke the key**. Meli et al. (2019) found secrets leaked in over 100,000 public GitHub repositories, with thousands of new ones every day.

**Logs: what really happened.** The *build log* is written while the image is built: it shows the install, test or compile step that failed (day 4's CI again). The *runtime log* is written while the container runs: crashes, errors, the requests it received. The app writes to its standard output and the platform collects it (Twelve-Factor, factor XI). Read for the first error, not the last line. A *health check* is an address the platform calls to know the container is alive — but **healthy ≠ the right version**: compare the commit that is live with the one you pushed.

**When it breaks: roll back.** Roll back first, debug after: redeploy the last version that worked. That is only possible if you kept it — tagged releases, the previous image, one change per deployment. Data is the hard part: a changed database does not go back by itself. Teams measure how often a change fails and how long it takes to restore the service (Forsgren et al., 2018). A deployment you cannot undo is a bet.

### How GSE-One solves it (concept only)

*The problem:* going live takes many steps a beginner does not know, and a half-done deployment is hard to resume.

- `/gse-deploy` guides the whole path in one flow, from the server to the live address.
- It writes a Dockerfile only if your project has none, picked by project type and shown to you first: CalcApp's own Dockerfile is kept.
- Its state is a file, `.gse/deploy.json`: the steps already done are skipped on a re-run, so an interrupted deployment resumes.
- After deploying, it checks that the app answers — and that the live version is the one you pushed.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 3.8 — Deployment`; the activity `~/ai4se/gensem/gse-one/src/activities/deploy.md` (Phase 6 — Deploy Application). Glossary: container, image, Dockerfile, environment variable, secret, logs, health check, rollback.

## Your mini-project in short sprints

### Key ideas

**Each sprint, in Full mode — the cycle you ran on CalcApp:** plan (`/gse-plan`) → requirements (`/gse-reqs`) → design if needed (`/gse-design`) → tests (`/gse-tests`) → production (`/gse-produce`) → review (`/gse-review`) → fix if needed (`/gse-fix`) → delivery (`/gse-deliver`) → capitalisation (`/gse-compound`). A short sprint may deliver only some artefacts: the first one often delivers only the plan and the requirements. Each sprint 3 complexity points (one to two hours; set once in `.gse/config.yaml`, the default is 10), opened by `/gse-plan --strategic` and closed by `/gse-deliver` and a push (in opencode: « Push every branch of this project to "origin" and show me the result. »; manual variant, in a second terminal: `cd ~/ai4se/miniproject && git push --all origin`), then the next one — often 4 to 8 sprints in all; every extra idea goes to `/gse-backlog`. The 3-question grid at every Gate; push before each break and every evening. No common milestone: each learner goes at their own pace. Day 5: your current sprint delivered and pushed before the day review (16:00) · day 6: your last sprint delivered at the closure (15:00), then the freeze.

**Choose your stack** (09:45). Your card was written before the two course stacks existed. In opencode:

1. Your card in this project — everyone, first: « Check that "docs/project.md" exists in this project. If it is missing, copy it from "~/ai4se/miniproject/docs/project.md". Commit it with the message "docs: add my project card" if it is new, then show me its headings. » (an existing project worked in its own folder on day 4: its card stayed in `~/ai4se/miniproject`). Manual variant, in a second terminal, in your project folder: `mkdir -p docs && cp -n ~/ai4se/miniproject/docs/project.md docs/project.md && git add docs/project.md && git commit -m "docs: add my project card"`.
2. Then: « Read "docs/project.md" and the guides of the course stacks: "~/ai4se/ai4se-kit/starters/webapp-ts/STACK.md" and "~/ai4se/ai4se-kit/starters/webapp-py/STACK.md". Which stack fits my project best, and why? Give me the main reason against the other one too. » Read the answer, decide yourself, and write your choice and your reason in the tracking sheet.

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

**Your commands, in one file.** Every prompt and command of days 5 and 6, in order, the deployment appendix included: download it from the slide « Your Commands, in One File ».

**From one sprint to the next: one list of requirements.** Your requirements are carried over from sprint to sprint: the latest `docs/sprints/sprint-NN/reqs.md` always holds all of them, so you never rewrite the earlier ones. At the end of a sprint, the capitalisation prepares the next sprint's folder (requirements, design overview, test strategy) and writes an alignment report, `alignment.md`: does every requirement still have its test? When you open the next sprint, the plan shows that report in a few lines and proposes again every task the last sprint did not deliver. In a later sprint, say what you need, e.g. "Users must also be able to sort the list by date." (You can also type /gse-reqs directly.) Before writing a requirement, the agent looks for one of the same feature and proposes, in the approval Gate, to add a new one, modify the existing one, or replace it — a replaced requirement is retired, kept but no longer active. Asking for a new requirement right after a delivery first offers « Start next sprint now »: the delivered sprint is closed.

**Your trainer as advisor, at every sprint.** The trainer reads what you pushed, during the sprints and in the evening, and may leave advice (GitHub issues labelled `gse-advisor`). `/gse-plan` shows it when the next sprint opens: decide each one with the 3-question grid — accept, keep for later, or decline with a reason.

**Two models, one grid.** The same `/gse-reqs` on the course model (A: `openrouter/deepseek/deepseek-v4.1-flash`) and on the backup model (B: `openrouter/minimax/minimax-m3.1-flash`, chosen in opencode with `/models`), with the same answers, then:

| Criterion | Model A (course) | Model B (backup) |
|---|---|---|
| Number of requirements | … | … |
| Testable ones (Given / When / Then) | … | … |
| Non-functional requirement forgotten | … | … |
| Questions it asked you | … | … |
| Cost (tokens, $ spent) | … | … |

**Compare the structure, not the words.** A longer, more fluent list is not a better one: count what can be tested, what is missing, and what the model asked before writing.

### Exercise — Your Mini-Project in Short Sprints (a day and a half, in short sprints)

*All topics, on your mini-project (Full mode)*

**Goal:** Apply the cycle you learned on CalcApp, on your own, in Full mode — in short sprints that may each deliver only some artefacts, with your trainer as advisor.

**Steps:**

1. Each sprint is small — 3 complexity points, one to two hours. Once, before your first sprint, type in opencode: « Set my sprint budget to 3 complexity points in ".gse/config.yaml". » (the default is 10). `/gse-plan --strategic` opens each sprint: first your trainer's advice (GitHub issues labelled `gse-advisor`) — decide each one with the 3-question grid: accept, keep for later, or decline with a reason; then choose the tasks: the plan also proposes again the tasks that the last sprint did not deliver, and shows `alignment.md` (does every requirement still have its test?). What does not fit goes to the backlog (`/gse-backlog`).
2. First sprint: `/gse-reqs` — 2 to 5 requirements with Given / When / Then acceptance criteria, at least one of them a measurable non-functional requirement (sheet « Compare Two Models »: you run it on two models). Your requirements stay from one sprint to the next. In later sprints, run `/gse-reqs` only for a new or changed requirement: GSE-One first looks for an existing requirement on the same feature, and at the approval Gate it proposes to add, modify or replace it — you decide.
3. Then the rest of the cycle, as on CalcApp: `/gse-design` if a task needs an architecture choice, `/gse-tests` (the test strategy), `/gse-produce` task by task (its branch, its acceptance test first, seen failing, then the code), `/gse-review`, and `/gse-fix` if the review finds HIGH or MEDIUM problems. A short sprint may stop earlier: the first one often delivers only the plan and the requirements.
4. At every Gate, the 3-question grid: at least one change or one refusal per activity, in the tracking sheet.
5. `/gse-deliver` closes the sprint: the finished tasks go to `main` (an unfinished task: « Deliver partial », the next `/gse-plan` offers it again); `/gse-compound` writes down its lessons, prepares the folder of the next sprint and writes `alignment.md`, which the next `/gse-plan` shows. Push (`git push --all origin`): your trainer reads your project and can leave advice, which you see when you open a later sprint. Then open the next sprint, at your own pace.
6. Day 5, before the day review: deliver your current sprint (an unfinished task: « Deliver partial »), then `/gse-pause` and push. Then your day review: about 7 minutes, 4 or 5 questions of the slide « Your Day Review ».
7. Day 6: the same rhythm until the closure; the last sprint holds the empty-shell hunt and the README, then the delivery (sheet « Deliver, Then Freeze »).

**Done when:** Every sprint delivered on `main` and pushed. End of day 5: your day review given. Day 6, at the closure: your last sprint delivered on `main`.

**Mid-point:** Day 5, the day review — what works, what is still open, your first sprint of day 6.

**If stuck:** Your tutor window (project outside `~/ai4se`? in its folder, `~/ai4se/ai4se-kit/tutor add "$PWD"`) → your orientation page, "When the agent drifts" → raise your hand. No recovery tag: the project is yours.

**Debrief:** Your day review (day 5) and your final review (day 6): how many sprints did you deliver? Which advice did you accept, keep or decline, and why?

### Exercise — Compare Two Models (about an hour, with the plan)

*Driving an agent and requirements elicitation*

**Goal:** Keep the better version of your requirements, by giving the same instruction to two models.

**Steps:**

1. After `/gse-plan`, copy your project next to it, for the second model: `cp -R . "../$(basename "$PWD")-model-b"`.
2. Model A, in your project — the course model `openrouter/deepseek/deepseek-v4.1-flash`: run `/gse-reqs` and write down your answers to its questions.
3. Model B, in the copy: start `opencode`, type `/models`, pick `openrouter/minimax/minimax-m3.1-flash`, then `/gse-reqs` with the same answers.
4. Fill the grid for each model: number of requirements, testable ones (Given / When / Then), the non-functional requirement it forgot, the questions it asked, the cost (sidebar: tokens, $ spent).
5. Compare the structure, not the words. Keep the better version: if it is B, copy its `docs/sprints/sprint-01/reqs.md` over yours and ask the agent to check it against your plan.

**Done when:** The grid is filled for both models and the version you keep is noted in the tracking sheet.

**If stuck:** `/models` does not show the model? Type part of its name to filter the list. A "Select variant" screen appears? Keep Default (Esc). Then your tutor window → raise your hand.

**Debrief:** Which model asked the better questions? Did the cheaper run lose anything that matters? Compare the structure, not the words.

### Frequent errors

- A plan over 10 points "because each task is small" → move tasks to the backlog now, not tomorrow at 11:00.
- Running model B in your own project instead of the copy → it overwrites model A's requirements; keep the copy for B.
- Judging the models on style or length → count testable requirements and forgotten qualities instead.
- A new requirement that repeats an existing one → when the agent proposes « modify » or « replace », check the existing requirement before choosing « add ».
- Forgetting the budget → GSE-One plans sprints of 10 points; set it to 3 once, before your first sprint.

### Links

GSE-One: `§ 14 — Standard Activity Groups (Lifecycle Phases)`; `§ 8 — Complexity Budget`; `§ 3.6 — Engineering` (`/gse-reqs`, `/gse-produce`); `§ 3.7 — Quality` (`/gse-review`); `§ 3.4 — Backlog`. Glossary: modes, complexity budget, backlog, requirement, acceptance criteria, finding, sprint consolidation, alignment report, retired, sprint freeze.

## References

Forsgren, Humble, Kim (2018), *Accelerate*. · Humble, Farley (2010), *Continuous Delivery*. · Meli, McNiece, Reaves (2019), *How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories*, NDSS. · Merkel (2014), *Docker: Lightweight Linux Containers for Consistent Development and Deployment*, Linux Journal. · Wiggins (2011), *The Twelve-Factor App*, 12factor.net.
