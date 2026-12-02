# HD10 — Day 5 afternoon: your sprints go on; milestone, delivery at 16:15

*AI for Software Engineering (AI4SE), edition 2 — Thursday 10 December 2026, 13:15-17:00.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 5 afternoon.*

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 13:15 | 105 | The sprint goes on; deployment waves 3 (13:15) and 4 (14:00) (PRACTICE-25, sheet « Deploy CalcApp », hd09) |
| 15:00 | 15 | Break |
| 15:15 | 60 | Sprints; milestone: the trainer validates plans and requirements, one by one |
| 16:15 | 15 | Deliver your current sprint (`/gse-deliver`; « Deliver partial » for an unfinished task) |
| 16:30 | 10 | Save the day: `/gse-pause`, then `git push --all origin` (last step of the session) |
| 16:40 | 20 | Debrief, laptops closed: your sprints and the milestone, the deployment |

## Learning goals

At the end of this half-day you can:

1. Produce your tasks one by one in Full mode, each on its branch, its acceptance test first, then review them.
2. Cut scope early to hold a delivery date, and keep what you cut in the backlog.
3. Defend your plan and requirements in two minutes, then deliver your current sprint — partially if needed.
4. Say what got stuck in a deployment, and which log you read first.

## The sprint goes on

### Key ideas

**This afternoon.** 13:15 your sprints go on, deployment waves 3 (13:15) and 4 (14:00) · 15:00 break · 15:15 your sprints go on while the trainer validates plans and requirements, one by one · 16:15 deliver your current sprint (`/gse-deliver`) · 16:30 save the day: `/gse-pause`, push · 16:40 debrief: your sprints and the milestone, the deployment.

The steps are those of sheet « Your Mini-Project in Short Sprints » (hd09): `/gse-produce` task by task, each task on its branch, its tests run; the 3-question grid at every Gate; extra ideas to `/gse-backlog`.

## Milestone: plan and requirements

### Key ideas

**What the trainer checks, in two minutes:**

1. Each sprint holds in about 3 points; each task traces to a requirement.
2. 2 to 5 requirements, each with Given / When / Then.
3. At least one measurable non-functional requirement.
4. What is out of scope sits in the backlog.

**Delivered at 16:15? If not, cut now.** The validation runs from 15:15 to 16:15, one by one (twenty validations do not fit in fifteen minutes): keep working until your turn.

### Frequent errors

- Waiting for your turn without producing → the validation comes to you; keep going.
- Starting a new task at 16:00 → finish the one in progress, then deliver at 16:15.
- A requirement without acceptance criteria → `/gse-produce` will not start a task that no testable requirement covers.

### Links

GSE-One: `§ 14 — Standard Activity Groups (Lifecycle Phases)`; `§ 8 — Complexity Budget`; `§ 3.4 — Backlog`. Glossary: milestone, backlog, complexity budget, acceptance criteria.

## Deliver your current sprint (16:15)

### Key ideas

**Everyone runs `/gse-deliver`**: the finished tasks go to `main` with a version tag. A task not finished: choose « Deliver partial » at the Gate — the next `/gse-plan` offers it again, tomorrow morning. Then save the day (16:30): `/gse-pause`, `git push --all origin`. Tonight the trainer reads what you pushed and may leave advice for your next sprint.

## Debrief of the day

### Key ideas

**Your sprints and the milestone.** How many sprints did you deliver? Which advice did you accept, keep or decline — and why? Which Gate did you change, and why?

**The deployment.** What got stuck? Build log or runtime log: where did you look first? Was the live version the one you pushed?

The day is saved at 16:30, before the debrief: `/gse-pause`, then `git push --all origin`.
