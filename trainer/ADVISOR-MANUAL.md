# Advisor manual — following and advising the learners' projects

For the trainer (or any external expert). You **advise**, the learner **decides**: you never write in their
repository. Your only way to act is an **advisor ticket**: a GitHub issue labelled `gse-advisor`, opened on
their repository. GSE-One (v0.93.4 and later) shows it to them when they open their next sprint
(`/gse-plan`): they **accept** it into the sprint, **keep** it for later, or **decline** it with a reason.
GSE-One writes their decision on the ticket: you read it from GitHub, without opening their files.

This manual is for you. [`ADVISOR-SESSION.md`](ADVISOR-SESSION.md) is the procedure your coding agent
(Claude Code, opencode…) loads by itself when you start it in your private folder: you never need to read it
to do the job.

Each command is alone in its block, to paste into **your Mac's** Terminal. Replace the names between `<…>`.
The tools are in `~/ai4se/ai4se-kit/trainer/` (or the kit's `trainer` folder on your Macs).

## 1. How it works, in one minute

| Step | Who | What |
|---|---|---|
| 1 | You | `advisor.py` reads what each learner has **pushed** to GitHub and writes an HTML page: one row per project, alerts first |
| 2 | You + your agent (Claude Code or opencode) | the agent inspects one project **read-only** and proposes at most 3 pieces of advice |
| 3 | You | you keep, edit or drop each proposal |
| 4 | Your agent | it creates only the tickets you accepted (`gse-advisor`) |
| 5 | The learner | when their next sprint opens, GSE-One asks **one question** for all your tickets: accept / keep / decline with a reason |
| 6 | GSE-One | it answers on each ticket; declined → closed at once; accepted → closed when the task is delivered |
| 7 | You | `advisor_tickets.py list` shows every ticket and its decision |

Timing: your advice is studied **at the learner's next sprint**, never in the middle of one (it does not
break their work in progress). A ticket opened during sprint 2 is seen when sprint 3 opens.

## 2. Once, before the course

Log `gh` into GitHub (to read private repositories and open tickets):

```bash
gh auth login
```

Check:

```bash
gh auth status
```

Create your **private** folder (outside any repository and outside Dropbox: the list holds names):

```bash
mkdir -p ~/ai4se-advisor
```

Copy the roster template:

```bash
cp ~/ai4se/ai4se-kit/trainer/roster.example.csv ~/ai4se-advisor/roster.csv
```

Fill it in (one line per repository; a learner with CalcApp and a mini-project has two lines):

```bash
open -e ~/ai4se-advisor/roster.csv
```

Where the addresses come from: learners send them by Teams direct message or e-mail (nicolas.guelfi@ros.lu) — CalcApp on day 3 morning (hd05), the mini-project on day 4 afternoon (hd08, exercise E18); the same channel carries their OpenRouter keys to them.

Columns: `id` (v01, v02… as in the tracking sheet), `name` (for you only), `repo` (`account/repo` or GitHub
address), `project` (optional), `url` (live application address, optional).

**Access to the repositories.** Only a collaborator can put the `gse-advisor` label on an issue. CalcApp invites you
from Phase 4 of hd06 (`gh api -X PUT repos/<login>/calcapp/collaborators/nicolasguelfi`, label created by the same block;
a restart from a `pN-start` tag invites you again). The mini-project (public) invites you on day 5, with the
same label (hd09, « Invite your trainer », after « Check your project »). Accept each invitation before leaving advice: by e-mail, on
github.com/notifications, or all at once:

```sh
for id in $(gh api user/repository_invitations -q '.[].id'); do gh api -X PATCH user/repository_invitations/$id; done
```

Prepare the folder for your coding agent (Claude Code, opencode, Codex or Gemini):

```bash
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py session --roster ~/ai4se-advisor/roster.csv
```

This writes `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` in `~/ai4se-advisor/`: your agent reads there the
procedure `trainer/ADVISOR-SESSION.md` (read-only, at most 3 tickets per project, your yes before each ticket). The procedure also makes the agent read GSE-One at the course tag (spec and activities) and the course rules, so method advice follows GSE-One and the course. A learner who deliberately tries another lifecycle (Lightweight, Micro) is left free: the agent advises inside that mode.

The agent keeps a private log, `advisor-log.md` next to the roster: each round's proposals, your answer word for word and your comments, each ticket created, the tickets kept for later, then the learners' decisions. When it shows several tickets at once, it uses a local board (an HTML file next to the roster, never published: it holds names), with a comment field per option and per question.

## 3. During the course — at each break or half-day

In this course each learner runs **short sprints** on the mini-project (about 3 points, one to two hours each,
often 4 to 8 in all), so your advice is read at **each sprint opening** — usually within the hour. Advice left
in the evening (day 4, day 5) is read the next morning, when the first sprint of the day opens (`/gse-plan --strategic`).

Ask the learners to **push** their work (the board only sees what is pushed): « `git push` before the break ».

Refresh the board:

```bash
python3 ~/ai4se/ai4se-kit/trainer/advisor.py --roster ~/ai4se-advisor/roster.csv
```

Open it:

```bash
open ~/ai4se-advisor/advisor.html
```

Alerts to look at first: nothing pushed for a while, produced tasks without test evidence, failing tests,
open review findings, over budget, `.gse/` ignored by git, repository not readable, live application not
answering.

Start your agent in your private folder (either one):

```bash
cd ~/ai4se-advisor && claude
```

```bash
cd ~/ai4se-advisor && opencode
```

Then simply tell it, for example: « Inspect v03's project (calcapp) and propose advisor tickets. »
The agent reads the project without writing anything in it, shows you its proposals (problem, evidence, why
it matters, suggestion) and waits for your choice. It creates only those you keep.

It advises only when a project justifies it — a sprint just delivered or about to be planned, or a risk for the
demo; otherwise it says it waits. It also clones each project into `~/ai4se-advisor/work/` (push disabled),
runs its tests and starts the application, and compares what it measured with what `.gse/` declares (for
example, tests declared but not on any pushed branch). Each board recalls the project's subject, where it
stands, and screenshots once the application has screens.

Between two rounds, a read-only watcher tells you about each push, each repository newly shared by a roster
learner (to add to `roster.csv`) and each invitation waiting for you (it never accepts one). Run it in a second
terminal and stop it with Ctrl-C:

```bash
bash ~/ai4se/ai4se-kit/trainer/advisor_watch.sh --roster ~/ai4se-advisor/roster.csv
```

A second read-only watcher looks for secrets pushed by mistake (the course key, other API keys, `.env` files).
It prints one `LEAK` line per finding with the repository, commit, file and kind — never the secret. Revoking a
key is your decision; the agent never touches the learner's repository because of a leak:

```bash
python3 -I ~/ai4se/ai4se-kit/trainer/advisor_secret_watch.py --roster ~/ai4se-advisor/roster.csv --state ~/ai4se-advisor/secret-watch --token-file ~/ai4se-advisor/.env.training
```

The board also checks each delivery: tag missing on GitHub, delivery not pushed, live app older than the last
delivery, course file not ignored by git.

**Good advice** (what the agent aims for): at most 3 per project and per round; one problem per ticket;
precise evidence (file and line, commit, `.gse/` field); in English, the course language. Two kinds:
*product* (a bug, a missing test, a requirement not met) and *method* (a skipped review, tests declared but
absent, a decision not recorded, a sprint too big). A devil's-advocate-only review two sprints out of three is the course rule for
short sprints, not a skipped review.

Create a ticket **by hand**, without an agent — write the text to a file, then a dry run:

```bash
REPO="learner-account/calcapp"
TITLE="Add a test for division by zero"
BODY="$HOME/ai4se-advisor/ticket-1.md"
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py create --repo "$REPO" --title "$TITLE" --body-file "$BODY" --dry-run
```

The first three lines are an example: put the learner's repository, your title and your file. Then for real, in
the same terminal:

```bash
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py create --repo "$REPO" --title "$TITLE" --body-file "$BODY"
```

## 4. Following the decisions

All your tickets and each learner's decision:

```bash
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py list --roster ~/ai4se-advisor/roster.csv
```

One repository:

```bash
REPO="learner-account/calcapp"
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py list --repo "$REPO"
```

Reading it: « not studied yet » = the learner has not opened a new sprint yet; a comment « Accepted / Kept /
Declined … (GSE-One) » = their decision and their reason. A reasoned decline is a good outcome: the learner
decides. To discuss it, answer on the ticket or in the room.

## 5. What the learner sees

When their next sprint opens, GSE-One fetches your tickets and asks **one question** for all of them: for each,
accept into this sprint / keep for later / decline with a one-line reason. Each decision is recorded in their
journal (`.gse/decisions.md`, DEC-…). No question at all when there is no ticket. Without a GitHub repository
or without a signed-in `gh` on their side, the step is skipped with one information line (the ticket waits for
the next sprint).

## 6. Common problems

| Symptom | What to do |
|---|---|
| A board row says « cannot read the repository » | private repository without an invitation, or a wrong address in `roster.csv` |
| The board does not show today's work | the learner has not pushed: `git push` |
| `create` fails: insufficient rights | invitation not accepted yet: labels need you as a collaborator, even on the public CalcApp (accept it, see § 2) |
| You run hd06 Phase 4 yourself (rehearsal): the invite line answers HTTP 422 « Repository owner cannot be a collaborator » | normal: you own the repository and cannot invite yourself; the other lines are not affected |
| The learner never saw your tickets | no new sprint opened yet, or their `gh` is not signed in (`gh auth status` on their side), or their GSE-One is older than 0.93.4 (`tutor version`) |
| A ticket stays open after « Accepted » | normal: it closes when the matching task is delivered (`/gse-deliver`) |

## 7. Privacy and end of the course

- `roster.csv`, `advisor.html`, the boards and `advisor-log.md` hold names: they stay in your private folder,
  never in a repository, never published.
- Tickets are visible to anyone who can see the repository (public for CalcApp): no name, no grade, no personal
  judgement in them — only the technical or method problem.
- The repository copies (`~/ai4se-advisor/.advisor-cache/`, `~/ai4se-advisor/work/`) have push disabled;
  delete them after the course, with the watchers' state (`~/ai4se-advisor/watch/`, `~/ai4se-advisor/secret-watch/`).

Technical documentation: [`README.md`](README.md). Procedure followed by the agent:
[`ADVISOR-SESSION.md`](ADVISOR-SESSION.md).
