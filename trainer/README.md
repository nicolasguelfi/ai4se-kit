# Trainer tools

Not used by learners. `setup-learner.sh` and the tutor never read this folder.

**User manual for the trainer as advisor:** [`ADVISOR-MANUAL.md`](ADVISOR-MANUAL.md).

## advisor.py — the advisor board

A read-only view of every learner's project, for the trainer: one local HTML page, one row per learner and
project, the rows that need attention first. It reads what is **pushed** to each repository — the git history
and the state GSE-One keeps in `.gse/` — and nothing else. Nothing runs on the learners' machines.

```bash
# then fill it
cp ~/ai4se/ai4se-kit/trainer/roster.example.csv ~/somewhere-private/roster.csv
python3 ~/ai4se/ai4se-kit/trainer/advisor.py --roster ~/somewhere-private/roster.csv
open ~/somewhere-private/advisor.html
```

Run it again whenever you want a fresh view: it fetches the latest pushed state each time
(`--no-fetch` reuses the cache, `--no-http` skips the calls to the live applications,
`--stale-min 120` sets after how many minutes without a push a project is flagged quiet).

| Column | Read from |
|---|---|
| Last push | git: the most recent commit on any branch, commits since midnight |
| Where they are | `.gse/config.yaml` (mode), `.gse/plan.yaml` (sprint, steps done, step in progress, steps left), `.gse/status.yaml` |
| Tasks | `.gse/backlog.yaml`: tasks of the sprint by status; points consumed on the budget |
| Tests | `.gse/backlog.yaml`: produced tasks with passing test evidence — **as declared**, tests are not re-run |
| Alerts | nothing pushed for a while · produced tasks without test evidence · failing tests · open review findings · over budget · `.gse/` ignored by git · repository not readable · live app not answering |
| Delivery checks (in Alerts) | the last `docs/sprints/sprint-NN/release.md`: *tag missing* (its `tag` is not on GitHub) · *delivered, not pushed* (its `commit` is not on GitHub) · *live behind* (`.gse/deploy.json` `last_deploy_at` older than that delivery — a proxy, confirm it) · *delivered, not pushed* also when an advisor ticket closed « Delivered in vX.Y.Z » has no such tag on GitHub (needs `gh` signed in) · *course file not ignored* (`.env` or `.env.training` not matched by `.gitignore`, checked with git itself; `env-training.txt` alone is a note); notes: task branches of `.gse/backlog.yaml` not on GitHub yet (normal in Full mode until `/gse-deliver`), version tags no release notes cite |
| Live app | the `url` column of the roster, or `.gse/deploy.json`; one HTTP call |

**Privacy.** The roster and the page hold names: keep both outside any repository. The clones are stored in
`.advisor-cache/` next to the roster; delete the folder after the course.

**Private repositories.** A learner's private repository is readable once the learner has invited the trainer
(GitHub → Settings → Collaborators) and the trainer's `git` is signed in (`gh auth login`). On a personal
GitHub account an invited collaborator can also write: the tool itself never writes.

**Limits.** It sees only what was pushed: ask for a push before each break. Figures are what the learner's
GSE-One state declares. Needs PyYAML for the full view (`pip install pyyaml`).

## advisor_tickets.py — advice the learner decides on (GSE-One 0.93.4+)

You advise, the learner decides. You never write in a learner's repository: your advice is a GitHub issue
labelled `gse-advisor` on it. GSE-One shows those issues to the learner when they open their next sprint
(`/gse-plan`) — accept into the sprint, keep in the pool, or decline with a reason — and writes the decision
back on the issue (declined: closed; accepted: closed when the task is delivered).

```bash
python3 ~/ai4se/ai4se-kit/trainer/advisor_tickets.py session --roster ~/somewhere-private/roster.csv
# or opencode, codex, gemini: the session files work for any agent
cd ~/somewhere-private && claude
```

The session files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, written next to the roster) point your coding agent
to [`ADVISOR-SESSION.md`](ADVISOR-SESSION.md): refresh the board, inspect a project read-only, propose at most
three tickets per project, ask you, and create only the ones you accept. By hand:

```bash
python3 advisor_tickets.py create --repo owner/calcapp --title "Reject titles made only of spaces" --body-file advice.md --dry-run
# every ticket and the learner's decision
python3 advisor_tickets.py list --roster ~/somewhere-private/roster.csv
```

The clones of the board have their push URL disabled, so a session cannot push to a learner's repository
even where you are an invited collaborator.

## advisor_watch.sh — between two rounds

Read-only: every minute it reads each roster repository with `git ls-remote` and prints one line per push or
deleted branch, per repository newly shared with you by a roster learner, and per pending invitation (it never
accepts one). Its state lives next to the roster (`watch/state/`), so a restart does not repeat old pushes.

```bash
bash ~/ai4se/ai4se-kit/trainer/advisor_watch.sh --roster ~/somewhere-private/roster.csv
```

Options: `--project LABEL` (only the rows with this project label), `--since YYYY-MM-DD` (only repositories
created since that date), `--interval SECONDS`, `--state DIR`. Bash 3.2 or later (the macOS one works).

## Collecting the learners' opencode sessions (`tutor sessions`)

Learner side, in the mini-project folder: `tutor sessions` lists the sessions whose folder is the project (or inside
it, e.g. `.worktrees/`) plus their sub-agent sessions, asks a typed « yes », exports each one raw with
`opencode session export`, writes `index.json` (ids, titles, times, model, tokens, cost, kit / GSE-One / opencode
versions, and how many times the project's `COOLIFY_API_TOKEN` appears — never its value), and zips everything with
`zip -e` (password given in the room, typed twice, never on the command line) into
`~/ai4se/sessions-export/sessions-vNN-YYYYMMDD-HHMM.zip`. Nothing is committed or pushed.
It then sends the zip, authenticated by the course key of the project's `.env` (`COOLIFY_API_TOKEN`);
`tutor sessions --send` sends the newest zip again. The address can be overridden with `AI4SE_UPLOAD_URL`.

Upload contract the server must follow: `POST <address>`, header `Authorization: Bearer <course key>`, header
`X-Label: vNN`, header `Content-Type: application/zip`, raw zip as body; answer `201` with the JSON
`{"sha256": "<hex>", "size": <bytes>}` of what was stored. The client says « received » only when both match.
Classic zip encryption is weak: keep the collection private, and revoke the course key after the closure.

Open one archive: `unzip sessions-v07-….zip` (asks for the room password).

## metrics_export.py — process counters, without identity or free text

Read-only, same roster and same read-only clones as the board; nothing runs on the learners' machines and
nothing more is asked of them. For each roster repository that holds a GSE-One state, it writes counters only:
sprints, activities done and skipped with the minutes between them, complexity budget, tasks by status and
type, decisions by tier and type, review findings by severity, plus the GSE-One version and mode and three
closed categories of the profile (IT expertise, project domain, team context).
The activity timeline and the budget exist for the current sprint only (GSE-One resets them at each sprint);
for past sprints the trace is the list of sprint documents, the tasks (archived backlog included) and the review.

```bash
python3 ~/ai4se/ai4se-kit/trainer/metrics_export.py --roster ~/somewhere-private/roster.csv
```

It writes two files next to the roster: `metrics.json` (no name, e-mail, course identifier, repository,
branch, date or free text; each project has a random identifier) and `metrics-ids.json` (private, mode 600:
random identifier ↔ learner and repository). The second file is what lets you remove one learner's data on
request and recognise the same project in a later run: keep it with the roster, never with the metrics.
With few learners the three categories together may still point to one person: share aggregated results,
not the per-project file. Options: `--out`, `--ids`, `--cache`, `--no-fetch`. Needs PyYAML.

## sessions_metrics.py — counters of the handed-in opencode sessions, without identity or text

Read-only, on the archives collected from `tutor sessions` (zip files, or folders where you unzipped them).
Run it in a plain terminal, not inside an agent session: for zip files it asks once for the room password
(never on the command line, never saved) and reads them in memory, so nothing decrypted is written to disk.

```bash
python3 ~/ai4se/ai4se-kit/trainer/sessions_metrics.py --out ~/somewhere-private/sessions-metrics.json ~/somewhere-private/upload-collected/ai4se-sessions/*.zip
```

Per learner: kit / GSE-One / opencode versions and, per session, agent, model, tokens, cost, duration, outcome,
numbers of user and assistant messages, tool calls by tool, shell commands, and how many times each `/gse-…`
command was typed. Never a name, a course identifier, a folder, a session title or id, a date or any text of
the exchanges: the sessions are read in full to count, only the counts leave. Each learner has a random
identifier; the table random identifier ↔ course identifier goes to `sessions-metrics-ids.json` next to the
output (private, mode 600). When a learner sent several archives, only the newest is counted. Standard library
only. `--password-file FILE` reads the password from the first line of a private file instead of asking.
Its identifiers are not those of `metrics_export.py`: the two files are not linked to each other.

## advisor_secret_watch.py — secret leaks in the learners' repositories

Read-only: it keeps a mirror of each roster repository (push URL disabled), fetches it every `--interval`
seconds (180) and scans only the commits not scanned before — added lines and added file names. One line per
finding, never the secret itself:

```bash
python3 -I ~/ai4se/ai4se-kit/trainer/advisor_secret_watch.py --roster ~/somewhere-private/roster.csv --state ~/somewhere-private/secret-watch --token-file ~/somewhere-private/.env.training
```

`LEAK <repo> <commit7> <file> <kind>` — kinds: the exact value of the course key (read from `--token-file`,
only to search for it), a `COOLIFY_API_TOKEN` assignment, a Coolify-shaped token, GitHub, Anthropic, OpenAI,
AWS or Slack keys, a private-key block, a generic token assignment, a secret-like file name (`.env*`,
`env-training*`, `*.pem`, `id_rsa`…; `.env.example` and the like excepted). `OK …` once when armed, `WARN` when a
repository stays unreadable three cycles in a row, `INFO` when `--since YYYY-MM-DD` takes in another public
repository of a roster account. `--once` makes one pass. On a `LEAK`: the trainer decides (revoke the key); never
push to, rewrite or open an issue on the learner's repository. Delete the state folder after the course.

## Course VM template (Ubuntu)

Scripts and guide (in French) to finalise the Ubuntu VM template before creating one
instance per learner: [`vm-template/README.md`](vm-template/README.md).
