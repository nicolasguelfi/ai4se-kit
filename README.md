# ai4se-kit — learner kit for the AI4SE course

Kit for the learners of the course **"AI for Software Engineering" (AI4SE)**, used with
[opencode](https://opencode.ai) 2 and the [GSE-One](https://github.com/nicolasguelfi/gensem)
methodology plugin (version 0.93.7 or newer; the documentation clone read by the tutor is pinned to
**v0.93.7**).

It contains:

- **the tutor** — an AI assistant prepared by the trainer (not the trainer) that runs in its
  own opencode window, read-only, and helps you when you are stuck or lost;
- **the syllabus** (`syllabus/`) — the programme of the 12 half-days, one written sheet per
  half-day (published as the course goes), a GSE-One guide, a glossary, a FAQ, recovery
  procedures, a mini guide and cheat sheet for opencode (`syllabus/opencode-guide.md`) a mini guide for an editor next to opencode (`syllabus/ide-guide.md`, VSCodium) and a hello.py example of branch versus worktree, up to merging everything into main (`syllabus/git-worktree-guide.md`), what the course server accepts when you deploy your mini-project (`syllabus/deploy-target.md`), and the template of your mini-project card (`syllabus/project-card-template.md`);
- two scripts: `setup-learner.sh` (installation) and `check-learner.sh` (green/red checklist).

## Commands

| When | Command |
|---|---|
| Install (day 1) | `git clone https://github.com/nicolasguelfi/ai4se-kit ~/ai4se/ai4se-kit && sh ~/ai4se/ai4se-kit/setup-learner.sh` |
| Open the tutor window (a second terminal) | `~/ai4se/ai4se-kit/tutor` |
| Let the tutor read a folder outside `~/ai4se` | `~/ai4se/ai4se-kit/tutor add ~/path/to/your-project` |
| List the folders the tutor may read | `~/ai4se/ai4se-kit/tutor paths` |
| Stop the tutor reading a folder | `~/ai4se/ai4se-kit/tutor remove ~/path/to/your-project` |
| Update the kit (start of each half-day) | `~/ai4se/ai4se-kit/tutor update` |
| Show versions (kit, GSE-One clone, opencode) | `~/ai4se/ai4se-kit/tutor version` |
| List your opencode sessions (all projects), or print one | `~/ai4se/ai4se-kit/tutor history`, then `~/ai4se/ai4se-kit/tutor history ses_…` |
| Install or update GSE-One at the course version in a project (in its folder; commits it) | `~/ai4se/ai4se-kit/tutor gse` |
| Start your mini-project from a course stack (in your project folder; `tutor stack` lists them) | `~/ai4se/ai4se-kit/tutor stack ts` or `~/ai4se/ai4se-kit/tutor stack py`; existing project: `… --adapt`, then `… --check` |
| Check your project every morning: git, tutor window, GitHub, `.env`, card, GSE-One version, trainer (in its folder; changes nothing) | `~/ai4se/ai4se-kit/tutor check` |
| Let your trainer advise you on GitHub: label `gse-advisor` + invite the trainer (in your project folder, once) | `~/ai4se/ai4se-kit/tutor invite` |
| Hand your trainer the opencode sessions of your mini-project: zip them with the password given in the room and send the zip (in its folder, in a terminal, not in opencode; commits nothing) | `~/ai4se/ai4se-kit/tutor sessions` (if the sending failed: `~/ai4se/ai4se-kit/tutor sessions --send`) |
| Give your deployed app a durable `/data` folder (in your project, after `/gse-deploy`) | `~/ai4se/ai4se-kit/tutor data` |
| Check the machine | `sh ~/ai4se/ai4se-kit/check-learner.sh` (from your project folder) |

Kit cloned elsewhere than `~/ai4se/ai4se-kit`? The folder that holds the kit becomes the course folder (GSE-One clone, tutor's default readable folder, check): replace `~/ai4se` by it in the commands above.

Stuck during an exercise? → **your tutor window** (the right-hand terminal). After `tutor add`,
`tutor remove` or `tutor update`, close and reopen the tutor window.

## The `~/ai4se` folder

`~/ai4se` is a plain folder (not a git repository) that holds the course repositories side by
side — `ai4se-kit`, `gensem` (GSE-One v0.93.7, read by the tutor), your exercise projects… —
never one repository inside another.

## What `setup-learner.sh` does

Safe to run several times. It never reads or writes keys.

- creates `~/ai4se` if needed;
- clones GSE-One at tag `v0.93.7` into `~/ai4se/gensem` (or checks the tag of an existing clone);
- writes `~/.config/ai4se/tutor-paths` (default content: `~/ai4se`) if it does not exist;
- moves away the global `~/.config/opencode/agents/tutor.md` installed by the previous kit
  version (backup `tutor.md.bak.*`; there is no `@tutor` any more);
- sets the default opencode model in `~/.config/opencode/opencode.json` **only** if it has
  none and the course model is decided (one key added, backup kept).

## What the tutor can and cannot do

The tutor is the default agent of an opencode session opened in the kit folder by the `tutor`
launcher, with its own configuration (generated at each launch in
`~/.config/ai4se/tutor-opencode.json` from `opencode.base.json` and your folders list).

It **can**:

- read files in the kit, in the folders listed in `~/.config/ai4se/tutor-paths` (default
  `~/ai4se`, so also the GSE-One clone) and their sub-folders;
- find files by name (glob) and search text with `git grep` (tracked files only);
- run read-only commands: `git status / log / diff / show / grep`, `git branch` and `git tag`
  (list only), also as `git -C <folder> …` for the listed folders; `ls` on the listed folders;
  `opencode / node / npm --version`;
- read the history of every opencode session of the machine (all projects): `tutor history`
  lists them, `tutor history ses_…` prints one transcript. This goes through opencode's own
  commands: the opencode database, which also holds the model key, stays unreadable.

It **cannot**:

- edit or create files, run any other command, browse the web, or start sub-agents;
- read any folder that is not listed (refused: "Permission denied: external_directory" or
  "Blocked by configuration policy");
- read secrets, whatever the folder: `.env` and `.env.*` files (`.env.example` stays readable),
  `*.pem`, `*.key`, `id_rsa*`, `id_ed25519*`, `~/.ssh`, `~/.aws`, `~/.gnupg`, `.netrc`,
  `*credentials*`, `.git/config`, the opencode configuration and data folders. These are
  hard **policies** of the configuration: they win over any agent rule.

`git -C <folder>` and `ls <folder>` are accepted only for the listed folders and the kit
(`ls` alone or with simple options lists the kit folder); `..` in a path is refused.

## Files

| Path | Role |
|---|---|
| `tutor` | launcher (POSIX `sh`; needs only `git` and `opencode`) |
| `.opencode/agents/tutor.md` | the tutor agent: permissions + instructions |
| `opencode.base.json` | tutor session config: default agent, course model, secret policies |
| `opencode.learner.json` | work-session settings added by `setup-learner.sh` to `~/.config/opencode/opencode.json` (never overwriting yours): secrets unreadable, risky shell commands ask, sharing off |
| `syllabus/` | course content (CC BY 4.0) |
| `trainer/` | trainer-only tools (the advisor board); not used by learners |
| `VERSION` | kit version `YYYY-MM-DD.N` (the tutor uses it to remind you to update) |
| `~/.config/ai4se/tutor-paths` | your folders list (one per line, `~` allowed, `#` = comment) |
| `~/.config/ai4se/tutor-model` | optional: a model for the tutor only (`provider/model`) |

## Feedback

Problems with the course or GSE-One: open an issue on
[nicolasguelfi/gensem](https://github.com/nicolasguelfi/gensem/issues) with the label
`ai4se-ed2`. The repository is public — never paste keys, passwords, or confidential data.

## For the trainer

- The course model is the `"model"` line of `opencode.base.json` (`provider/model`). While it
  starts with `TODO` no model is written anywhere; once set and pushed, `tutor update` gives it
  to every tutor window, and re-running `setup-learner.sh` sets it as the global default for
  learners who have none. `AI4SE_MODEL=provider/model sh setup-learner.sh` sets it for one
  machine (written to `~/.config/ai4se/tutor-model` and, if absent, to `opencode.json`).
- `tutor config` only generates the tutor configuration and prints its path (debugging).
- The launcher runs `opencode --standalone`: the opencode background service shared with the
  work session may otherwise serve the tutor window with its own configuration (not verified).
- Overrides for tests: `AI4SE_HOME` (default `~/ai4se`), `AI4SE_GENSEM_URL`.

## Licences

- Scripts and configuration: [MIT](LICENSE).
- Course content in `syllabus/`: [CC BY 4.0](syllabus/LICENSE)
  (<https://creativecommons.org/licenses/by/4.0/>).
