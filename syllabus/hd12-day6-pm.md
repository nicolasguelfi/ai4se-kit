# HD12 — Day 6 afternoon: demo and final review, closing

*AI for Software Engineering (AI4SE), edition 2 — Friday 11 December 2026, 15:00-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 6 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 15:00 | 90 | Your demo and final review, in plenary: each participant, about 11 minutes |
| 16:30 | 15 | Open discussion: the training |
| 16:45 | 15 | Evaluation questionnaire, then certificates and resources |
|  |  | Appendix — Compare two models (optional, during your first sprint) |
|  |  | Appendix — Deploy your project (optional, once you have delivered an increment) |

## Learning goals

At the end of this half-day you can:

1. Show your app in about 6 minutes: the problem, the app live, one GSE-One moment.
2. Say where your project stands on AI, personal data, licences and secrets.
3. Review your own week: what you keep, change and drop, and the first thing you will do differently on Monday.

## Your demo and final review (15:00)

### Key ideas

**Each participant, about 11 minutes, in plenary:** a demo of about 6 minutes, a review of about 4 minutes, 1 minute to change screens. Run your app from the `demo` tag (`git switch --detach demo`), live address or laptop.

**Your demo, in this order:**

1. The problem: who is the user, what is the problem?
2. Your app, live, from the demo version.
3. One GSE-One moment: a Gate you changed, a finding, a refusal.

**Your review: choose 4 or 5 points** (the ethics point and the Monday point are expected):

- Your card and your result: what you delivered, what went to the backlog.
- Your sprints: points planned and points delivered.
- Your best moment and your worst moment with the AI.
- Quality: your tests, what the review found, the empty parts you found.
- Ethics and rules: AI in your app? Personal data, licences, secrets?
- Your way of working: what you keep, change and drop (a plan before code, tests first, a branch per task, the Gate grid, a README with its limits…).
- Monday morning: the first thing you will do differently at work — one concrete action, and how you will know it worked.
- If the project went on: your next 3 tasks.

Your app breaks during the demo? Show your requirements and your tests instead: the process is what is judged, not the size.

## Open discussion: the training (16:30)

Laptops closed, 15 minutes. What helped you most this week? What was too fast, or too slow? What would you remove, and what would you add? GSE-One: what would you change in it? Who in your company should follow this training?

## Evaluation questionnaire (16:45)

The questionnaire: <https://www.dlh.lu/survey/start/cd539ce4-dceb-4c86-bc09-2518e38ac650> (also as a QR code on the slide). 15 minutes, in the room: it is the main way this course improves. Anything else: a GitHub issue on `nicolasguelfi/gensem`, label `ai4se-ed2` (public: no key, client code or personal data).

## Certificates and what you keep

- Your work in `~/ai4se`: FreeSelfApp, CalcApp with its tags, and your mini-project on GitHub.
- The course kit: the syllabus of the 12 half-days, the glossary, the FAQ (CC BY 4.0) — `~/ai4se/ai4se-kit/syllabus`.
- GSE-One, open source, for opencode, Claude Code, Cursor, Codex CLI and Gemini CLI — `github.com/nicolasguelfi/gensem`.
- After the course you only need your own model key.
- Your certificate of attendance, handed out at the end.

Thank you — build with discipline.

## Appendix — Compare two models (optional)

### Key ideas

**Optional, during your first sprint**, right after `/gse-plan`: the same `/gse-reqs` on two models.

**Two models, one grid.** The same `/gse-reqs` on the course model (A: `openrouter/deepseek/deepseek-v4.1-flash`) and on the backup model (B: `openrouter/minimax/minimax-m3.1-flash`, chosen in opencode with `/models`), with the same answers, then:

| Criterion | Model A (course) | Model B (backup) |
|---|---|---|
| Number of requirements | … | … |
| Testable ones (Given / When / Then) | … | … |
| Non-functional requirement forgotten | … | … |
| Questions it asked you | … | … |
| Cost (tokens, $ spent) | … | … |

**Compare the structure, not the words.** A longer, more fluent list is not a better one: count what can be tested, what is missing, and what the model asked before writing.

### Exercise — Compare Two Models (about 45 minutes)

*Driving an agent and requirements elicitation*

**Goal:** Keep the better version of your requirements, by giving the same instruction to two models.

**For:** Optional: those who want to compare two models, during their first sprint.

**0. Before you start:** You are in opencode, in your project; `/gse-plan --strategic` of your first sprint is done and `/gse-reqs` is not (sheet « Your Mini-Project in Short Sprints », step 2).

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

- Running model B in your own project instead of the copy → it overwrites model A's requirements; keep the copy for B.
- Judging the models on style or length → count testable requirements and forgotten qualities instead.

## Appendix — Deploy your project (optional)

### Key ideas

**Optional, once you have delivered an increment** of your project; the others keep sprinting. No fixed time. A project started from one of the two course stacks deploys with the stack's Dockerfile as it is ([deploying your mini-project](deploy-target.md)); CalcApp, whose Dockerfile is ready and tested, is the fallback to learn the path. A project that kept its own technology first adapts to a stack contract (hd09, « Existing project »). The theory was on day 5 in the morning (hd09, « Deployment »).

### Existing project: adapt to a stack

For a project you already had (Node/TypeScript: `ts`; Python: `py`). You are in opencode, in your existing project:

1. « Run "~/ai4se/ai4se-kit/tutor stack ts --adapt" in this project and show me what it printed. » (or `py --adapt`; Python code not in `app/`: add `--set APP_MODULE=<your package>`). It copies only the deployment files (Dockerfile, `.dockerignore`, `STACK.md`, missing `.gitignore` lines), never your code, and lists what is not met yet.
2. « Read "STACK.md" and the "Dockerfile". Adapt my project so that this "Dockerfile" builds and runs it; change a contract value only in the "ARG" lines of the "Dockerfile". Explain each change. »
3. « Run "~/ai4se/ai4se-kit/tutor stack ts --check" and show me the result. » (or `py --check`), until it says « met ».

Manual variant, in a second terminal (opencode stays open in the first one), in your project folder: `~/ai4se/ai4se-kit/tutor stack ts --adapt` (or `py --adapt`); then the prompt of step 2 in opencode; then `~/ai4se/ai4se-kit/tutor stack ts --check` (or `py --check`) again until it says « met ».

« met »: your project deploys like the others, with the steps below.

### How we deploy in this course

- **Your repository.** Your project's public GitHub repository. Push `main`: the server builds what is on GitHub, not what is on your laptop. (CalcApp, the optional rehearsal of step 5: your own CalcApp repository becomes `origin`.)
- **Your identifier.** `v` + your number in the tracking sheet, e.g. `v07` — never `learner07`, never your name: the address is public. Your app lives at `https://<project folder>-v07.<course domain>`.
- **The course file.** Ask your trainer for it as soon as a sprint plans a deployment (day 5 or 6); it comes as a private Teams message (`.env.training`, or a copy named `env-training.txt`). You paste it into your project's `.env` (next section). Git ignores it: never commit it. Without it, `/gse-deploy` asks for your role and offers a paid server (« Solo »): stop and ask your trainer.
- **The command.** `/gse-deploy`, role Learner: it checks the file and your remote, builds the image, starts the container, gets the HTTPS certificate and calls the app until it answers (1-3 min). Run it again after a fix: it reuses your app.
- **Your logs.** `/gse-deploy --logs` shows the last 100 lines of your running app (`--lines 300` for more). A build that fails leaves no running app: run `npm run test:run && npm run build` on your laptop, the server runs the same steps.
- **The token.** The course file holds a token that gives power over the whole server: deploy only your own app. After the course the token is revoked and every app removed.

### Receive the course file

**The trainer:** writes `DEPLOY_USER=vXX` instead of `DEPLOY_USER=learnerXX` in `.env.training`, and sends that file (or a copy named `env-training.txt`: some mail and chat apps hide files whose name starts with a dot) as a private Teams message to each learner whose sprint plans a deployment, then checks their `.env`.

**You, one command at a time, in your terminal (never in opencode):**

1. In Teams, open the trainer's private message and the file (`.env.training` or `env-training.txt`); select all its text and copy it. Never save `.env.training` or `env-training.txt` in your project's folder.
2. Go to your project folder: `cd ~/ai4se/miniproject` (or your project's folder).
3. Make git ignore `.env` and both names of the course file: `for f in .env .env.training env-training.txt; do grep -qxF "$f" .gitignore 2>/dev/null || printf '\n%s\n' "$f" >> .gitignore; done`. Check: `git check-ignore .env .env.training env-training.txt` prints the three names. Then `git add .gitignore && git commit -m "chore: ignore .env and the course file"` (it says « nothing to commit » when they were already there).
4. `nano .env`
5. Paste. On the line `DEPLOY_USER=`, the value is `v` + your two-digit number in the tracking sheet, and nothing else (e.g. `DEPLOY_USER=v07`). Save: Ctrl+O, Enter, then Ctrl+X.
6. Check: `git status` does not list `.env`; `grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env` prints `1`.

Wrong identifier already deployed (e.g. `myapp-learner07`)? Fix the line, then `/gse-deploy` creates the right app; tell your trainer, who removes the old one.

Never paste this file into opencode or any chat, never commit it: it can change every app on the server. It is revoked after the course.

### Exercise — Deploy Your Project (about 30 minutes)

*Deployment*

**Goal:** Your project online at its own address — optional, once you have delivered an increment.

**For:** Optional: those who want their project online. A project you already had first adapts to a stack (slide « Existing Project: Adapt to a Stack »).

**0. Before you start:** An increment is delivered with `/gse-deliver` and pushed (slide « Your Rhythm: Deliver, Then Push »); a new project uses one of the two course stacks (slide « Start From Your Stack »); the course file is in your project's `.env` (slide « Receive the Course File »).

**Steps:**

1. In opencode, in your project: « Check that this repository is public on GitHub and that ".env" is ignored by git. Show me the proof. » Manual variant, in a second terminal: `cd ~/ai4se/miniproject`, then `gh repo view --json visibility` says `PUBLIC` and `git check-ignore .env` prints `.env`. The server rules are in `~/ai4se/ai4se-kit/syllabus/deploy-target.md`: one container, ARM64, 512 MB.
2. In opencode: « Push the branch "main" to "origin" and show me the result. » (manual variant, in the second terminal: `cd ~/ai4se/miniproject && git push origin main`).
3. In opencode: `/gse-deploy` (« Training mode detected », no role question). It uses the Dockerfile of your stack, as it is. After the first successful deployment, once: « Run "~/ai4se/ai4se-kit/tutor data" in this project and show me the result. » (manual variant, in the second terminal: `cd ~/ai4se/miniproject && ~/ai4se/ai4se-kit/tutor data`): your app's database is then kept on the server. Open the address 2-3 minutes after each deployment and reload the page: right after a deployment, the old version still answers.
4. It failed? In opencode: `/gse-deploy --logs` first (`--lines 300` for more), fix, « Push the branch "main" to "origin" and show me the result. », then `/gse-deploy` again. It works? Write its address as « Live » in the tracking sheet and in your README.
5. Your project does not build yet? Learn the path on CalcApp. In a terminal: `/exit` opencode if it is open, then `cd ~/ai4se/calcapp && opencode`. In opencode: « On the branch "main", rename the git remote "origin" to "starter" and the remote "mine" to "origin", then push "main" to "origin". Show me the result. » Manual variant, in a second terminal: `cd ~/ai4se/calcapp && git switch main && git remote rename origin starter && git remote rename mine origin && git push origin main`. The server builds what is on GitHub, not what is on your laptop.
6. Copy the course file into CalcApp, in the second terminal only (this file never goes through opencode): `cp ~/ai4se/miniproject/.env ~/ai4se/calcapp/.env`; then `cd ~/ai4se/calcapp && git status` does not list `.env`, and `grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env` prints 1.
7. In opencode: `/gse-deploy`. It says « Training mode detected » (no role question: your `.env` is already set), checks your git state and remote, then builds and starts CalcApp (1-3 min). A warning about uncommitted `.gse/` files only: accept it.
8. Open the address it gives (it starts with `https://calcapp-` followed by your identifier, e.g. `https://calcapp-v07.`) and do one calculation.
9. `/gse-deploy --logs`: find your own visit in the log, then the other lines — who else is calling your app?
10. Write your address in the tracking sheet.

**Done when:** Your project (or CalcApp) answers at its HTTPS address, you found your own visit in its logs, and the address is in the tracking sheet.

**If stuck:** The build failed? Run your stack's tests and build on your laptop (STACK.md lists them): the server runs the same steps. Fix, push, run `/gse-deploy` again (it reuses your app). A 503 page (« Service Unavailable »): the container is starting, wait one minute. Then raise your hand.

**Debrief:** In your final review: what got stuck, where you read your logs, and what the robots in your log were looking for.

## References

Derby, Larsen (2006), *Agile Retrospectives: Making Good Teams Great*.
