# HD09 — Day 5 morning: deployment; your mini-project in short sprints

*AI for Software Engineering (AI4SE), edition 2 — Thursday 10 December 2026, 09:00-12:15.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 5 morning.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 5 | Agenda |
| 09:05 | 20 | Deployment (theory) |
| 09:25 | 10 | Deployment — how GSE-One solves it; how we deploy in this course; receive the course file |
| 09:35 | 10 | The sprint session opens: back to your project (`tutor update`, `/gse-resume`) |
| 09:45 | 60 | PRACTICE-23 Short sprints: your trainer's advice, the plan, then the requirements on two models (PRACTICE-24) |
| 10:45 | 15 | Break |
| 11:00 | 75 | The sprint goes on; deployment waves 1 (11:00) and 2 (11:40) deploy CalcApp with the trainer (PRACTICE-25) |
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

**Today.** 09:05 deployment (the last new cycle of the course) · 09:45 your sprints of 3 points: your trainer's advice, the plan, then the requirements on two models · 11:00 the sprint goes on; deployment waves 1 and 2 · 13:15 waves 3 and 4; your sprints go on, at your own pace · 15:50 deliver your current sprint, save the day (`/gse-pause`, push) · 16:00 your day review, about 7 minutes each.

**Back to your project** (09:35, first step of the sprint session). Yesterday you framed it and started it in Full mode. Pick it up where you stopped:

```bash
~/ai4se/ai4se-kit/tutor update     # in the tutor window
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

### How we deploy in this course

- **Your repository.** Your own CalcApp repository becomes `origin` (`mine` until now; the starter becomes `starter`). Push `main`: the server builds what is on GitHub, not what is on your laptop.
- **Your identifier.** `v` + your number in the tracking sheet, e.g. `v07`. Your app lives at `https://calcapp-v07.<course domain>` — never your name: the address is public.
- **The course file.** The trainer sends it to you at 09:35, before your wave, as a private Teams message (`env-training.txt`); you paste it into CalcApp's `.env` right away (next section). Git ignores it: never commit it.
- **The command.** `/gse-deploy`, role Learner: it checks the file and your remote, builds the image, starts the container, gets the HTTPS certificate and calls the app until it answers (1-3 min). Run it again after a fix: it reuses your app.
- **Your logs.** `/gse-deploy --logs` shows the last 100 lines of your running app (`--lines 300` for more). A build that fails leaves no running app: run `npm run test:run && npm run build` on your laptop, the server runs the same steps.
- **The waves.** 5 learners at the deployment table: 11:00, 11:40, 13:15, 14:00; the others go on with their sprint.
- **The token.** The course file holds a token that gives power over the whole server: deploy only your own app. After the course the token is revoked and every app removed.

### Receive the course file now (09:35)

**The trainer:** sends `env-training.txt` (a copy of `.env.training`: some mail and chat apps hide files whose name starts with a dot) as a private Teams message to each learner, all at the same time, then walks around to check each `.env`.

**You, one command at a time:**

1. In Teams, open the trainer's private message and the file `env-training.txt`; select all its text and copy it.
2. In your terminal (never in opencode): `nano ~/ai4se/calcapp/.env`
3. Paste. On the line `DEPLOY_USER=`, write `v` + your number in the tracking sheet (e.g. `DEPLOY_USER=v07`). Save: Ctrl+O, Enter, then Ctrl+X.
4. Check: `cd ~/ai4se/calcapp && git status` does not list `.env`; `grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env` prints `1`.

Never paste this file into opencode or any chat, never commit it: it can change every app on the server. It is revoked after the course.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 3.8 — Deployment`; the activity `~/ai4se/gensem/gse-one/src/activities/deploy.md` (Phase 6 — Deploy Application). Glossary: container, image, Dockerfile, environment variable, secret, logs, health check, rollback.

## Your mini-project in short sprints

### Key ideas

**Each sprint, in Full mode — the cycle you ran on CalcApp:** plan (`/gse-plan`) → requirements (`/gse-reqs`) → design if needed (`/gse-design`) → tests (`/gse-tests`) → production (`/gse-produce`) → review (`/gse-review`) → fix if needed (`/gse-fix`) → delivery (`/gse-deliver`) → capitalisation (`/gse-compound`). A short sprint may deliver only some artefacts: the first one often delivers only the plan and the requirements. Each sprint 3 complexity points (one to two hours; set once in `.gse/config.yaml`, the default is 10), opened by `/gse-plan --strategic` and closed by `/gse-deliver` and a push, then the next one — often 4 to 8 sprints in all; every extra idea goes to `/gse-backlog`. The 3-question grid at every Gate; push before each break and every evening. No common milestone: each learner goes at their own pace. Day 5: your current sprint delivered and pushed before the day review (16:00) · day 6: your last sprint delivered at the closure (15:00), then the freeze.

**Start from your stack** (first sprint, before any code). Your project uses one of the two course stacks, ready for the course server ([deploying your mini-project](deploy-target.md)). In your project folder:

```bash
cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor update && ~/ai4se/ai4se-kit/tutor stack
```

Then one of the two — TypeScript:

```bash
~/ai4se/ai4se-kit/tutor stack ts && npm install && npm run test:run
```

or Python:

```bash
~/ai4se/ai4se-kit/tutor stack py && uv sync && uv run pytest
```

Then save it: `git add . && git commit -m "chore: start from the course stack" && git push origin main`.

It never overwrites your files and never touches `docs/`, `.gse/`, `.opencode/` or `AGENTS.md`. Then, in opencode: « Read STACK.md and follow it for every change. »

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

1. Each sprint is small — 3 complexity points, one to two hours. Once, before your first sprint, type in opencode: « Set my sprint budget to 3 complexity points in .gse/config.yaml. » (the default is 10). `/gse-plan --strategic` opens each sprint: first your trainer's advice (GitHub issues labelled `gse-advisor`) — decide each one with the 3-question grid: accept, keep for later, or decline with a reason; then choose the tasks: the plan also proposes again the tasks that the last sprint did not deliver, and shows `alignment.md` (does every requirement still have its test?). What does not fit goes to the backlog (`/gse-backlog`).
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

## Deployment waves

### Key ideas

Waves of 5 learners deploy CalcApp with the trainer, at the deployment table, while the others go on with their sprint: wave 1 at 11:00, wave 2 at 11:40, wave 3 at 13:15, wave 4 at 14:00. CalcApp first, so you learn the path on an app that is known to build.

### Exercise — Deploy CalcApp (about 40 minutes per wave)

*Deployment*

**Goal:** CalcApp online at its own address, to learn the path before your project.

**Steps:**

1. Before your wave, in `~/ai4se/calcapp` on `main`: make your own repository the one that gets deployed (`git remote rename origin starter`, then `git remote rename mine origin`), then `git push origin main`. The server builds what is on GitHub, not what is on your laptop.
2. Your `.env` is ready since this morning (slide « Receive the Course File Now »). Check it: `git status` does not list `.env`, and `grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env` prints 1.
3. In opencode: `/gse-deploy`. It says « Training mode detected » (no role question: your `.env` is already set), checks your git state and remote, then builds and starts CalcApp (1-3 min). A warning about uncommitted `.gse/` files only: accept it.
4. Open the address it gives (it starts with `https://calcapp-` followed by your identifier, e.g. `https://calcapp-v07.`) and do one calculation.
5. `/gse-deploy --logs`: find your own visit in the log, then the other lines — who else is calling your app?
6. Write your address in the tracking sheet.
7. Your own project, on your own, when it builds on your laptop: `cd ~/ai4se/miniproject`, then check that the repository is public (`gh repo view --json visibility` says `PUBLIC`) and that `git check-ignore .env` prints `.env`. The server rules are in `~/ai4se/ai4se-kit/syllabus/deploy-target.md`: one container, ARM64, 512 MB.
8. Copy the course file and push: `cp ~/ai4se/calcapp/.env .env`, then `git push origin main`.
9. In opencode: `/gse-deploy` (« Training mode detected », no role question). It uses the Dockerfile of your stack, as it is. After the first successful deployment, run `~/ai4se/ai4se-kit/tutor data` once: your app's database is then kept on the server. Open the address 2-3 minutes after each deployment and reload the page: right after a deployment, the old version still answers.
10. It failed? Read `/gse-deploy --logs` first (`--lines 300` for more), fix, push, `/gse-deploy` again. It works? Write its address as « Live » in the tracking sheet and in your README.

**The trainer:**

- Welcome the wave of 5 at the deployment table.
- Check each `.env`: `git status` does not list it, and `DEPLOY_USER` is v + two digits.
- A failed deployment: read `/gse-deploy --logs` with the learner, then fix together.
- Write each CalcApp address in the tracking sheet.
- Help only once the learner has read `/gse-deploy --logs`.
- Write each project address as « Live » in the tracking sheet.

**Done when:** CalcApp answers at its HTTPS address, you found your own visit in its logs, and the address is in the tracking sheet.

**If stuck:** The build failed? Run `npm run test:run && npm run build` on your laptop: the server runs the same steps. Fix, push, run `/gse-deploy` again (it reuses your app). A 503 page (« Service Unavailable »): the container is starting, wait one minute. Then the trainer, at the deployment table.

**Debrief:** At the end of the day, debrief of the deployment: what got stuck, where you read your logs, and what the robots in your log were looking for.

## References

Forsgren, Humble, Kim (2018), *Accelerate*. · Humble, Farley (2010), *Continuous Delivery*. · Meli, McNiece, Reaves (2019), *How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories*, NDSS. · Merkel (2014), *Docker: Lightweight Linux Containers for Consistent Development and Deployment*, Linux Journal. · Wiggins (2011), *The Twelve-Factor App*, 12factor.net.
