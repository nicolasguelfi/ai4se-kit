#!/bin/bash
# Read-only watcher for the learners' repositories, between two advisor rounds (bash 3.2 or later).
# Every INTERVAL seconds it prints one line per event:
#   PUSH <repo> <branch> <sha> — <first line of the commit message>
#   BRANCH-DELETED <repo> <branch>
#   NEW-REPO <repo>      a repository shared with you by a roster learner, not in the roster yet
#   INVITATION <repo>    a pending invitation (never accepted by this script)
#   WATCH-ERROR <repo>   the repository could not be read for FAIL_LIMIT rounds in a row
# It never writes to any repository and never accepts an invitation. State lives in STATE, so a restart
# does not announce old pushes again. Stop it with Ctrl-C.
#
# Usage: advisor_watch.sh --roster ROSTER [--state DIR] [--project LABEL] [--since YYYY-MM-DD] [--interval SECONDS]
#   --project  watch only the roster rows with this project label (default: every row)
#   --since    announce only repositories created on or after this date (default: all)
set -u
export GIT_TERMINAL_PROMPT=0

ROSTER=""
STATE=""
PROJECT=""
SINCE=""
INTERVAL=60
FAIL_LIMIT=5
SHA_LEN=7
MSG_LEN=100

usage() { sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//'; }

while [ $# -gt 0 ]; do
  case "$1" in
    --roster) ROSTER="$2"; shift 2 ;;
    --state) STATE="$2"; shift 2 ;;
    --project) PROJECT="$2"; shift 2 ;;
    --since) SINCE="$2"; shift 2 ;;
    --interval) INTERVAL="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

[ -n "$ROSTER" ] || { usage >&2; exit 2; }
[ -f "$ROSTER" ] || { echo "Roster not found: $ROSTER" >&2; exit 2; }
[ -n "$STATE" ] || STATE="$(cd "$(dirname "$ROSTER")" && pwd)/watch/state"
mkdir -p "$STATE"
SEEN="$STATE/_seen"
touch "$SEEN"

# Roster rows as owner/name, one per line (the repo column may be a GitHub address); local folders are skipped.
roster_repos() {
  python3 -I - "$ROSTER" "$1" <<'PY'
import csv, re, sys
path, project = sys.argv[1], sys.argv[2]
with open(path, encoding="utf-8") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for row in rows:
        repo = (row.get("repo") or "").strip()
        label = (row.get("project") or "").strip() or repo.rstrip("/").split("/")[-1]
        if project and label != project:
            continue
        m = re.fullmatch(r"(?:https://github\.com/)?([\w.-]+)/([\w.-]+?)(?:\.git)?/?", repo)
        if m:
            print(f"{m.group(1)}/{m.group(2)}")
PY
}

discover() {
  local owners known full id who
  owners=$(roster_repos "" | cut -d/ -f1 | sort -u)
  known=$(roster_repos "")
  gh api --paginate "user/repos?affiliation=collaborator&sort=created&direction=desc&per_page=100" \
     --jq ".[] | select(.created_at >= \"${SINCE}\") | .full_name" 2>/dev/null | while read -r full; do
    [ -z "$full" ] && continue
    echo "$owners" | grep -qixF "${full%%/*}" || continue
    echo "$known" | grep -qixF "$full" && continue
    grep -qxF "repo $full" "$SEEN" && continue
    echo "repo $full" >> "$SEEN"
    echo "NEW-REPO $full — shared with you, not in the roster"
  done
  gh api --paginate user/repository_invitations \
     --jq '.[] | select(.expired == false) | "\(.id) \(.repository.full_name) \(.inviter.login)"' 2>/dev/null \
     | while read -r id full who; do
    [ -z "$id" ] && continue
    grep -qxF "inv $id" "$SEEN" && continue
    echo "inv $id" >> "$SEEN"
    echo "INVITATION $full from $who — accept it yourself on GitHub"
  done
}

watch_repo() {
  local r="$1" f raw rc cur prev n sha ref msg
  f="$STATE/${r//\//_}"
  raw=$(git ls-remote --heads "https://github.com/${r}.git" 2>/dev/null); rc=$?
  if [ $rc -ne 0 ]; then
    n=$(( $(cat "$f.fail" 2>/dev/null || echo 0) + 1 ))
    echo "$n" > "$f.fail"
    [ "$n" -eq "$FAIL_LIMIT" ] && echo "WATCH-ERROR $r: cannot read it for $FAIL_LIMIT rounds"
    return
  fi
  rm -f "$f.fail"
  cur=$(printf '%s\n' "$raw" | sort)
  if [ ! -f "$f" ]; then printf '%s\n' "$cur" > "$f"; return; fi
  prev=$(cat "$f")
  [ "$cur" = "$prev" ] && return
  comm -13 <(printf '%s\n' "$prev") <(printf '%s\n' "$cur") | while read -r sha ref; do
    [ -z "$sha" ] && continue
    msg=$(gh api "repos/$r/commits/$sha" --jq '.commit.message' 2>/dev/null | head -n 1 | cut -c1-"$MSG_LEN")
    echo "PUSH $r ${ref#refs/heads/} ${sha:0:$SHA_LEN} — ${msg:-?}"
  done
  comm -23 <(printf '%s\n' "$prev" | awk '{print $2}' | sort) <(printf '%s\n' "$cur" | awk '{print $2}' | sort) \
    | while read -r ref; do
    [ -n "$ref" ] && echo "BRANCH-DELETED $r ${ref#refs/heads/}"
  done
  printf '%s\n' "$cur" > "$f"
}

while true; do
  discover
  for r in $(roster_repos "$PROJECT"); do
    watch_repo "$r"
  done
  sleep "$INTERVAL"
done
