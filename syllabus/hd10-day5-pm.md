# HD10 — Day 5 afternoon: your sprints go on; your day review

*AI for Software Engineering (AI4SE), edition 2 — Thursday 10 December 2026, 13:15-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 5 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:15 | 105 | Your sprints go on, at your own pace (3 points, deliver, push) |
| 15:00 | 15 | Break |
| 15:15 | 35 | Your sprints go on |
| 15:50 | 10 | Deliver your current sprint (`/gse-deliver`; « Deliver partial » for an unfinished task), then save the day: `/gse-pause`, `git push --all origin` |
| 16:00 | 60 | Your day review: each participant, about 7 minutes |

## Learning goals

At the end of this half-day you can:

1. Produce your tasks one by one in Full mode, each on its branch, its acceptance test first, then review them.
2. Keep a steady rhythm — 3 points, deliver, push — and move what does not fit to the backlog.
3. Deliver your current sprint, partially if needed, and save your day.
4. Tell what works, what is still open and what the AI got wrong, in about 7 minutes.

## Your sprints go on

### Key ideas

**This afternoon.** 13:15 your sprints go on, at your own pace · 15:00 break · 15:15 your sprints go on · 15:50 deliver your current sprint, then save the day · 16:00 your day review.

**Your rhythm: 3 points, deliver, push.** The steps are those of sheet « Your Mini-Project in Short Sprints » (hd09): `/gse-plan --strategic` opens each sprint, `/gse-produce` task by task, each task on its branch, its tests run; the 3-question grid at every Gate; `/gse-deliver` and a push close it; extra ideas go to `/gse-backlog`. There is no common step to reach: each learner goes at their own pace.

**Your trainer as advisor.** After each push the trainer may read your project and leave advice (GitHub issues labelled `gse-advisor`); you see it when you open a later sprint (`/gse-plan`).

### Frequent errors

- A sprint that grows past 3 points → move the extra tasks to the backlog; a delivered small sprint beats an open big one.
- Starting a new task at 15:45 → finish the one in progress, then deliver at 15:50.
- A requirement without acceptance criteria → `/gse-produce` will not start a task that no testable requirement covers.

### Links

GSE-One: `§ 14 — Standard Activity Groups (Lifecycle Phases)`; `§ 8 — Complexity Budget`; `§ 3.4 — Backlog`. Glossary: backlog, complexity budget, acceptance criteria.

## Deliver your current sprint, save your day (15:50)

### Key ideas

**Everyone runs `/gse-deliver`**: the finished tasks go to `main` with a version tag. A task not finished: choose « Deliver partial » at the Gate — the next `/gse-plan` offers it again, tomorrow morning. Then save the day: `/gse-pause` (GSE-One commits its state and saves a checkpoint that `/gse-resume` reloads tomorrow), then in opencode: « Push every branch of this project to "origin" and show me the result. » (manual variant, in a second terminal: `cd ~/ai4se/miniproject && git push --all origin`). Your day review shows what is on GitHub. Tonight the trainer reads what you pushed and may leave advice for your first sprint of tomorrow.

## Your day review (16:00)

### Key ideas

**Each participant, about 7 minutes, at the front, with your screen.** Choose 4 or 5 questions, at least one of each column:

| Your project | You and the AI |
|---|---|
| What works now? Show it in your app. | One proposal of GSE-One you accepted, and one you changed or declined: why? |
| How many sprints did you deliver, and how many points? | One piece of advice from your trainer: what did you decide? |
| One requirement you finished: which test shows that it works? | One mistake of the AI that you found: where, and how did you see it? |
| What is still open: questions of your card, your backlog? | What took more time than planned: the AI, a tool, your choice, your computer? |
| Your first sprint tomorrow, and what you will remove if time is short. | The cost of your day (opencode sidebar: tokens, cost). |

**The deployment** fits « What took more time than planned »: what got stuck, and where did you look first — build log or runtime log?
