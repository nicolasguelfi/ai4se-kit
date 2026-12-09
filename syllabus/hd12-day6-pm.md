# HD12 — Day 6 afternoon: closure, demo and final review, closing

*AI for Software Engineering (AI4SE), edition 2 — Friday 11 December 2026, 13:45-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 6 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:45 | 15 | Your last sprint goes on |
| 14:00 | 30 | The last task: empty shells and README (sheet « Deliver, Then Freeze », step 1) |
| 14:30 | 30 | PRACTICE-26 — Deliver, tag `demo`, push: the closure at 15:00 |
| 15:00 | 90 | Your demo and final review, in plenary: each participant, about 11 minutes |
| 16:30 | 15 | Open discussion: the training |
| 16:45 | 15 | Evaluation questionnaire, then certificates and resources |

## Learning goals

At the end of this half-day you can:

1. Find the empty shells of your own app and state its known limits in the README.
2. Say in one line each where your project stands on AI, personal data, licences and secrets.
3. Show your app in about 6 minutes: the problem, the app live, one GSE-One moment.
4. Review your own week: what you keep, change and drop, and the first thing you will do differently on Monday.

## Deliver, then freeze

### Key ideas

**The last task of your last sprint** (from about 14:00), done through GSE-One like any task, on its task branch. An *empty shell* looks finished but does nothing — a button with no action, a function that raises `NotImplemented`, a `TODO`, fake data. Find them before your audience does: remove them, or list them as known limits. Then `/gse-deliver` delivers everything, README included.

**The closure (15:00)**: deliver, tag `demo`, push; then the **freeze** — no more change to the app's code. Once delivered, the sprint is closed: a limit found now is said in the demo and becomes the first task of the next sprint (`/gse-task` opens it — this is also how you keep developing after the course).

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

**Ethics and compliance, one line each** (recall: [hd01 § EU AI Act and rules for this week](hd01-day1-am.md#eu-ai-act-and-rules-for-this-week)). *AI Act* (Regulation (EU) 2024/1689): the risk level of what you build, and transparency — people must know they deal with an AI. *Personal data* (GDPR): keep the fewest; demo with made-up data. *Licences*: may you use your dependencies this way (`npm view react license`, `pip show requests`)? *Secrets*: never in git — `git log --all --oneline -- .env` prints nothing; a leaked key is revoked, not just deleted. « Not sure, because… » is a valid answer. These lines are one point of your final review.

Saying your limits yourself is part of the delivery.

### Exercise — Deliver, Then Freeze (about 30 minutes)

*Code review, living documentation, delivery*

**Goal:** A version you can present, honest about its limits.

**Steps:**

1. First, the last task of your last sprint, through GSE-One like any other (on its task branch): hunt the empty shells (`git grep -n -E "NotImplemented|TODO|FIXME"`, click every button, run your demo); write the README project card (pitch, how to run it, live address — CalcApp's if not deployed, "Known limits", an "Ethics and compliance" section: AI in the app? Personal data, licences, secrets — one line each).
2. When the trainer calls it, `/gse-deliver` of your last sprint, after its `/gse-review`: a HIGH finding stops the merge until you decide (fix it, or accept the risk as a recorded decision). Choose the merge strategy at the Gate.
3. Push the delivery, then mark it as the demo version (a tag, not a commit): `git push origin main --tags`, `git tag demo main`, `git push origin demo`.
4. This is the closure. Then the freeze: no more change to the app's code. Your demo and final review follow (slide « Your Demo and Final Review »).
5. A limit found after the delivery? Say it yourself in the demo; it becomes the first task of the next sprint.

**Done when:** The tag `demo` is on GitHub, on the delivered commit, and its README shows the project card and the known limits.

**Mid-point:** The delivery is on `main`, tagged `demo` and pushed; the freeze starts.

**If stuck:** A HIGH finding blocks the merge? Small: fix it now. Otherwise accept the risk at the Gate and list it in the known limits. Then your tutor window → raise your hand.

**Debrief:** How many empty shells did you find? Which limit would you rather say yourself than have a visitor find? After the course: the delivered sprint is closed; `/gse-task` (or `/gse-plan`) opens the next one — new task branches, a new `/gse-deliver`.

### Frequent errors

- Adding "one last feature" after 15:00 → it is the one that breaks the demo; write it in the backlog.
- Writing the README after `/gse-deliver` → the sprint is closed; it would need a new sprint. Write it before the delivery, as the last task.
- Forgetting to push the tag → `git push origin demo`; check the tag on GitHub.
- `.env` found in the history → do not just delete the file: tell the trainer and revoke the key.

### Links

GSE-One: `§ 3.7 — Quality` (`/gse-review` before delivery); `§ 10.4 — Merge Strategy (Gate Decision)`; `§ 10.6 — Safety and Recovery` (backup tags); `§ 9 — Guardrails`. Glossary: deliver, freeze, empty stub, known limits, tag, project card, AI Act, licence, secret, personal data.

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

*Link given in class.* 15 minutes, in the room: it is the main way this course improves. Anything else: a GitHub issue on `nicolasguelfi/gensem`, label `ai4se-ed2` (public: no key, client code or personal data).

## Certificates and what you keep

- Your work in `~/ai4se`: FreeSelfApp, CalcApp with its tags, and your mini-project on GitHub.
- The course kit: the syllabus of the 12 half-days, the glossary, the FAQ (CC BY 4.0) — `~/ai4se/ai4se-kit/syllabus`.
- GSE-One, open source, for opencode, Claude Code, Cursor, Codex CLI and Gemini CLI — `github.com/nicolasguelfi/gensem`.
- After the course you only need your own model key.
- Your certificate of attendance, handed out at the end.

Thank you — build with discipline.

## References

Derby, Larsen (2006), *Agile Retrospectives: Making Good Teams Great*. · European Union (2016), *Regulation (EU) 2016/679 (General Data Protection Regulation)*. · European Union (2024), *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*, amended by Regulation (EU) 2026/1744. · Meli, McNiece, Reaves (2019), *How Bad Can It Git?*, NDSS.
