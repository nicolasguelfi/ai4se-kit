# Orientation page — GSE-One in opencode

*AI4SE edition 2. Opened on day 3 afternoon, just before your first `/gse-go` (exercise « Discover GSE-One on Your CalcApp »); keep it open in a browser tab until day 6.*

## Where am I?

**The activities of a sprint, in order** (Full mode, CalcApp and your mini-project):
collect → assess → plan → requirements → design → preview → tests → production → review → fix → delivery → capitalisation.
Design and fix run when needed; a short sprint may stop earlier (the plan and the requirements only).

| You want to… | Type |
|---|---|
| know where the project is, what comes next | `/gse-status` |
| let GSE-One choose the next step | `/gse-go` |
| stop for today, keep everything | `/gse-pause` |
| start again tomorrow | `/gse-resume` |
| note an idea for later | `/gse-backlog` |
| see the health of the project | `/gse-health` |

- A sprint is finished after **delivery**, then **capitalisation** (`/gse-compound`).
- Modes: **CalcApp and your mini-project in Full mode**.
- GSE-One commands: `/gse-…` — the course is written for opencode (`/gse-…`); other agents: see the slide "Written for opencode".
- At every **Gate**, three questions: *Do I understand what is proposed? What do I lose if it is wrong? Would I have chosen differently?* — and at least one change or one refusal per activity; ask opencode to note your answers in the tracking sheet (`docs/tracking.md`).

## When the agent drifts

1. **Stop and discuss.** Ask the agent why; do not type over it.
2. **`/gse-status`** — where are we really?
3. **Refuse the change.** Say no, with one sentence of reason.
4. **`/gse-pause`, then `/gse-resume`** — a clean restart from the saved state.
5. **Go back to a safety tag**: `git tag --list 'gse-backup/*'`, then ask the trainer before resetting.
6. **Call the trainer** — always for the machine, the key, the server, or lost work.

**What to do if…**

- *The agent asks a question you do not understand* → answer "explain it more simply"; it adapts to your profile.
- *A command does nothing* → check you are in the project folder (`pwd`), then `cat .gse/registry` prints `.opencode`.
- *The agent wants to commit on `main`* → refuse: one branch per task; the guardrail blocks it anyway.
- *You are 15 minutes late on an exercise* → restart from the exercise's recovery tag (on the slide).
- *You are late on your mini-project (days 5-6, no recovery tag)* → `/gse-status`, move what will not fit to the backlog (`/gse-backlog`), then your tutor window.
- *You do not know what to do next* → `/gse-status`, then your tutor window.
