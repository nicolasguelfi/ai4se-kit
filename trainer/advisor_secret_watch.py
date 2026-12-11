#!/usr/bin/env python3
"""AI4SE advisor — read-only secret-leak watcher for the roster repositories.

  python3 -I advisor_secret_watch.py --roster /private/place/roster.csv --state /private/place/secret-watch \
      --token-file /private/place/.env.training [--since 2026-12-07] [--interval 180] [--once]

Every cycle: mirror-fetch each roster repository (all branches, tags, pull refs), scan the
commits not scanned before (added lines and added file names), and print ONE line per finding:

    LEAK <repo> <commit7> <file> <kind>

It never prints a secret, a line of a file, or the course token. The course token is read from
the trainer's file only to search for its exact value. Nothing is ever written to a learner
repository: the mirrors have their push URL disabled and are only fetched.

Other lines: "OK ..." once at start (baseline), "WARN ..." when a repository cannot be read
three cycles in a row, "INFO ..." when a new repository of a roster account is taken in
(only with --since: other public repositories of the roster accounts pushed since that date).

On a LEAK line: tell the trainer at once, with the repository, commit, file and kind only. Revoking the
key is the trainer's decision. Never push to, rewrite or open an issue on a learner's repository because
of a leak. The state folder (mirrors, scanned.json) and the roster stay outside any repository.
Needs: python 3.8+, git; gh (logged in) only with --since.
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
import time

ENV_NAME = re.compile(
    r"(^|/)(\.env(\.(?!example$|sample$|template$|dist$)[^/]*)?|env[.-]training[^/]*|[^/]*\.pem|id_rsa|id_ed25519)$"
)
PATTERNS = [
    ("coolify-variable-with-value", re.compile(r"COOLIFY_API_TOKEN\s*[=:]\s*[\"']?[A-Za-z0-9|_-]{20,}")),
    ("coolify-shaped-token", re.compile(r"(?<![A-Za-z0-9])[0-9]{1,6}\|[A-Za-z0-9]{36,}")),
    ("github-token", re.compile(r"(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,}")),
    ("anthropic-key", re.compile(r"sk-ant-[A-Za-z0-9_-]{24,}")),
    ("openai-key", re.compile(r"sk-(proj-)?[A-Za-z0-9_-]{40,}")),
    ("aws-access-key", re.compile(r"(?<![A-Z0-9])AKIA[0-9A-Z]{16}(?![A-Z0-9])")),
    ("private-key-block", re.compile(r"-----BEGIN (RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY")),
    ("slack-token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{20,}")),
    ("hetzner-or-generic-token-assignment", re.compile(
        r"(?i)(HCLOUD_TOKEN|HETZNER_API_TOKEN|API_TOKEN|SECRET_KEY|ACCESS_TOKEN)\s*[=:]\s*[\"']?[A-Za-z0-9+/_-]{32,}")),
]


def git(d, *args, timeout=180):
    return subprocess.run(["git", "-C", d, *args], capture_output=True, text=True, errors="replace", timeout=timeout)


def out(line):
    print(line, flush=True)


def load_token(path):
    try:
        for line in open(path, encoding="utf-8", errors="replace"):
            if line.startswith("COOLIFY_API_TOKEN="):
                value = line.split("=", 1)[1].strip().strip("\"'")
                return value if len(value) >= 20 else ""
    except OSError:
        pass
    return ""


def roster_repos(roster):
    """owner/name of every GitHub repository of the advisor roster (id,name,repo[,...]; # = comment)."""
    with open(roster, encoding="utf-8") as fh:
        lines = [l for l in fh if l.strip() and not l.lstrip().startswith("#")]
    repos = []
    for r in csv.DictReader(lines):
        r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
        m = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)?([\w.-]+/[\w.-]+?)(?:\.git)?/?", r.get("repo", ""))
        if m:
            repos.append(m.group(1))
    return list(dict.fromkeys(repos))


def extra_repos(accounts, known, since):
    """Other public repositories of the roster accounts, pushed since `since` (ISO date)."""
    found = []
    for account in accounts:
        r = subprocess.run(["gh", "api", "--paginate", f"users/{account}/repos?per_page=100&type=owner",
                            "--jq", ".[] | [.full_name, (.pushed_at // \"\")] | @tsv"],
                           capture_output=True, text=True, timeout=120)
        if r.returncode:
            continue
        for row in r.stdout.splitlines():
            name, _, pushed = row.partition("\t")
            if name and name.lower() not in known and pushed >= since:
                found.append(name)
    return found


def ensure_mirror(base, repo):
    d = os.path.join(base, repo.replace("/", "_") + ".git")
    if not os.path.isdir(d):
        r = subprocess.run(["git", "clone", "-q", "--mirror", f"https://github.com/{repo}.git", d],
                           capture_output=True, text=True, timeout=600)
        if r.returncode:
            return None
        git(d, "remote", "set-url", "--push", "origin", "DISABLED")
    return d


def scan_repo(d, repo, state, token):
    """Fetch, then scan commits not yet scanned. Returns (findings, new_commit_count) or None on error."""
    r = git(d, "fetch", "-q", "--prune", "origin")
    if r.returncode:
        return None
    seen = state.setdefault(repo, [])
    seen_set = set(seen)
    all_commits = git(d, "rev-list", "--all").stdout.split()
    new = [c for c in all_commits if c not in seen_set]
    findings = []
    for c in new:
        names = git(d, "show", "--format=", "--name-only", "--diff-filter=AM", "-m", "--first-parent", c).stdout.splitlines()
        for n in sorted(set(names)):
            if ENV_NAME.search(n):
                findings.append((c[:7], n, "secret-like-file-name"))
        patch = git(d, "show", "--format=", "--unified=0", "--no-color", "-m", "--first-parent", c).stdout
        current = "?"
        for line in patch.splitlines():
            if line.startswith("+++ "):
                current = line[6:] if line.startswith("+++ b/") else line[4:]
                continue
            if not line.startswith("+"):
                continue
            if token and token in line:
                findings.append((c[:7], current, "COURSE-TOKEN-exact-value"))
            for kind, rx in PATTERNS:
                if rx.search(line):
                    findings.append((c[:7], current, kind))
    seen.extend(new)
    return sorted(set(findings)), len(new)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--roster", required=True)
    ap.add_argument("--state", required=True, help="folder for mirrors and the state file")
    ap.add_argument("--token-file", default="")
    ap.add_argument("--since", default="", help="also take in the other public repositories of the roster accounts "
                    "pushed since this date (YYYY-MM-DD, e.g. the first day of the course); default: roster only")
    ap.add_argument("--interval", type=int, default=180)
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args()

    os.makedirs(a.state, exist_ok=True)
    state_file = os.path.join(a.state, "scanned.json")
    state = json.load(open(state_file)) if os.path.exists(state_file) else {}
    token = load_token(a.token_file) if a.token_file else ""
    repos = roster_repos(a.roster)
    accounts = sorted({r.split("/")[0] for r in repos})
    known = {r.lower() for r in repos}
    failures = {}
    cycle = 0
    first = True
    while True:
        if cycle % 5 == 0:
            try:
                extras = extra_repos(accounts, known, a.since) if a.since else []
            except Exception:  # network cut, timeout, bad answer: try again at the next listing
                extras = []
            for extra in extras:
                known.add(extra.lower())
                repos.append(extra)
                if not first:
                    out(f"INFO new repository of a roster account taken in: {extra}")
            if not a.once:
                repos = [r for r in dict.fromkeys(roster_repos(a.roster) + repos)]
                known = {r.lower() for r in repos}
        total_new = 0
        total_hits = 0
        unread = []
        for repo in repos:
            try:
                d = ensure_mirror(a.state, repo)
                res = scan_repo(d, repo, state, token) if d else None
            except Exception:  # a timeout or a network cut on one repository must not stop the watch
                res = None
            if res is None:
                failures[repo] = failures.get(repo, 0) + 1
                unread.append(repo)
                if failures[repo] == 3:
                    out(f"WARN cannot read {repo} for 3 cycles in a row: its commits are not being checked")
                continue
            failures[repo] = 0
            findings, n = res
            total_new += n
            total_hits += len(findings)
            for commit, name, kind in findings:
                out(f"LEAK {repo} {commit} {name} {kind}")
        json.dump(state, open(state_file, "w"))
        if first:
            note = "" if token else " — course token file not readable: exact-value search OFF"
            out(f"OK secret watch armed: {len(repos)} repositories, {total_new} commit(s) scanned at start, "
                f"{total_hits} finding(s), {len(unread)} unreadable{note}")
            first = False
        if a.once:
            return
        cycle += 1
        time.sleep(a.interval)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
