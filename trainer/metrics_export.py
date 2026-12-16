#!/usr/bin/env python3
"""AI4SE process metrics — counters about how GSE-One was used in each learner's project.

Trainer side, read-only, same roster and same read-only clones as the advisor board (advisor.py):

  python3 metrics_export.py --roster /private/place/roster.csv             # fetch, then write metrics.json next to the roster
  python3 metrics_export.py --roster roster.csv --no-fetch                 # offline: reuse the advisor cache

Nothing runs on the learners' machines and nothing more is asked of them: it reads what GSE-One already
keeps in the pushed repository (`.gse/config.yaml`, `plan.yaml`, `status.yaml`, `backlog.yaml`,
`backlog-archive.yaml`, `profile.yaml`, `decisions.md`, and the sprint documents under `docs/sprints/` or
`docs/archive/`). The activity timeline and the budget exist for the current sprint only (GSE-One resets
them at each sprint); for past sprints the trace is the list of sprint documents, the tasks and the review.

What the output holds, per project:
  - counters and durations only: sprints, activities done and skipped, minutes between activities,
    complexity budget, tasks by status and type, decisions by tier and type, review findings by severity;
  - three closed categories of the learner's profile: IT expertise, project domain, team context;
  - the GSE-One version and mode.
What it never holds: a name, an e-mail, a course identifier (vNN), a repository address or name, a branch
name, a date, or any free text (sprint goal, titles, descriptions, decision texts, review findings).

Each project gets a random identifier. The table « random identifier <-> learner and repository » is
written to a SEPARATE private file next to the roster (metrics-ids.json): it is what lets you remove one
learner's data on request and recognise the same project in a later run. Keep it with the roster, never
with the metrics; delete it and the metrics can no longer be linked to anyone by you.

With few learners, the three categories together may still point to one person: share aggregated results,
not the per-project file. Needs: python 3.9+, git, PyYAML.
"""
from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ next to the kit's scripts
sys.path.insert(0, str(Path(__file__).resolve().parent))
import advisor  # noqa: E402  (same folder: roster, read-only clones, git show, YAML loading)

FORMAT = 1
EXPERTISE = {"beginner", "intermediate", "advanced", "expert"}
DOMAINS = {"web", "api", "cli", "data", "mobile", "embedded", "library", "scientific", "other"}
TEAMS = {"solo", "pair", "small-team", "large-team"}
MODES = {"micro", "lightweight", "full"}
TIERS = ("Gate", "Inform", "Auto")
DEC_TYPES = ("scope-shaping", "architectural", "methodology-deviation", "behavioral", "cosmetic")
SEVERITIES = ("CRITICAL", "HIGH", "MEDIUM", "LOW")
SPRINT_DOCS = {"plan-summary", "reqs", "design", "preview", "test-strategy", "tests", "review", "compound",
               "methodology-feedback", "release", "alignment", "audit", "assess"}
ACTIVITY = re.compile(r"^/?(?:gse[:-])?([a-z]{2,12})$")


def closed(value, allowed: set) -> str:
    """A value of a closed list, or « other » / « unknown »: free text never leaves the repository."""
    v = str(value or "").strip().lower()
    if not v:
        return "unknown"
    return v if v in allowed else "other"


def activity_name(x) -> str:
    """`/gse:plan`, `gse-plan` or `plan` -> `plan`; anything else (free text) -> `other`."""
    m = ACTIVITY.match(str(x or "").strip().lower())
    return m.group(1) if m else "other"


def number(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def count_by(values, allowed) -> dict:
    out = {k: 0 for k in allowed}
    for v in values:
        k = next((a for a in allowed if str(v).strip().lower() == a.lower()), None)
        if not str(v or "").strip():
            out["unknown"] = out.get("unknown", 0) + 1  # field absent (older entry format)
        elif k is None:
            out["other"] = out.get("other", 0) + 1
        else:
            out[k] += 1
    return out


def sprint_timeline(history: list) -> dict:
    """Per sprint: the ordered activities, with the minutes elapsed since the sprint's first activity."""
    per: dict = {}
    for h in history:
        if not isinstance(h, dict):
            continue
        s = h.get("sprint")
        s = int(s) if number(s) is not None else 0
        per.setdefault(s, []).append((advisor.parse_time(h.get("completed_at")), activity_name(h.get("activity"))))
    out = {}
    for s, rows in per.items():
        times = [t for t, _ in rows if t]
        start = min(times) if times else None
        steps = [{"order": i + 1, "activity": a,
                  "minutes_since_sprint_start": int((t - start).total_seconds() // 60) if (t and start) else None}
                 for i, (t, a) in enumerate(sorted(rows, key=lambda r: (r[0] is None, r[0] or 0)))]
        out[s] = {"activities": steps,
                  "span_minutes": int((max(times) - start).total_seconds() // 60) if times else None}
    return out


def decisions(text: str | None) -> dict:
    """Count DEC- entries by tier and type, per sprint. Only the closed fields are read."""
    per: dict = {}
    if not text:
        return per
    body = text.split("<!-- Begin DEC entries", 1)[-1]
    for block in re.split(r"^#{2,4}\s+DEC-\d+", body, flags=re.M)[1:]:
        field = lambda name: (re.search(rf"^\s*-\s*\*\*{name}:\*\*\s*([^\n<]*)", block, re.M) or [None, ""])[1].strip()
        s = field("Sprint")
        s = int(s) if s.isdigit() else 0
        d = per.setdefault(s, {"tiers": [], "types": [], "by": []})
        d["tiers"].append(field("Tier"))
        d["types"].append(field("Type"))
        d["by"].append(field("Decided by"))
    return {s: {"total": len(d["tiers"]), "by_tier": count_by(d["tiers"], TIERS),
                "by_type": count_by(d["types"], DEC_TYPES), "decided_by": count_by(d["by"], ("user", "agent"))}
            for s, d in per.items()}


def findings(text: str | None) -> dict | None:
    """Count `RVW-NNN [SEVERITY]` entries of one review file (the format block of the template is skipped)."""
    if text is None:
        return None
    hits = re.findall(r"^\s*(?:#{1,6}\s*)?RVW-\d+\s*\[([A-Z]+)\]", text, re.M)
    return {"total": len(hits), "by_severity": count_by(hits, SEVERITIES)}


def measure(git: Path, ns: str) -> dict | None:
    rc, out = advisor.run(["git", "for-each-ref", "--sort=-committerdate", "--count=30", "--format=%(refname)", ns], git)
    refs = [r for r in out.split() if not r.endswith("/HEAD")] if rc == 0 else []
    ref = next((r for r in refs if advisor.show(git, r, ".gse/config.yaml") is not None), None)
    if ref is None:
        return None
    raw = {n: advisor.show(git, ref, f".gse/{n}") for n in
           ("config.yaml", "plan.yaml", "status.yaml", "backlog.yaml", "backlog-archive.yaml", "profile.yaml", "decisions.md")}
    archive = advisor.load(raw["backlog-archive.yaml"])
    rc, out = advisor.run(["git", "ls-tree", "-r", "--name-only", ref, "docs/"], git)
    docs: dict = {}  # sprint number -> {standard document name: folder}; sprint folders move to docs/archive/ over time
    for line in (out.splitlines() if rc == 0 else []):
        m = re.fullmatch(r"docs/(sprints|archive)/sprint-(\d+)/([a-z-]+)\.md", line)
        if m and m.group(3) in SPRINT_DOCS:
            docs.setdefault(int(m.group(2)), {})[m.group(3)] = m.group(1)
    cfg, plan, status, backlog, profile = (advisor.load(raw[n]) for n in
                                           ("config.yaml", "plan.yaml", "status.yaml", "backlog.yaml", "profile.yaml"))
    ok = lambda o: isinstance(o, dict)
    dims = (profile.get("dimensions") or {}) if ok(profile) else {}
    mode = ((cfg.get("lifecycle") or {}).get("mode") if ok(cfg) else None) or (plan.get("mode") if ok(plan) else None)
    version = str((status.get("gse_version") if ok(status) else "") or "")
    d: dict = {
        "gse_version": version if re.fullmatch(r"v?\d+\.\d+\.\d+", version) else "unknown",
        "mode": closed(mode, MODES),
        "profile": {"it_expertise": closed(dims.get("it_expertise"), EXPERTISE),
                    "project_domain": closed(dims.get("project_domain"), DOMAINS),
                    "team_context": closed(dims.get("team_context"), TEAMS)},
        "unreadable_files": sorted(n for n, o in (("config.yaml", cfg), ("plan.yaml", plan), ("status.yaml", status),
                                                  ("backlog.yaml", backlog), ("profile.yaml", profile)) if o == "BROKEN"),
    }
    timeline = sprint_timeline((status.get("activity_history") or []) if ok(status) else [])
    decs = decisions(raw["decisions.md"])
    listed = lambda o: ((o.get("items") or o.get("tasks") or []) if ok(o) else [])  # both key names exist in the field
    items = [i for i in listed(backlog) + listed(archive) if isinstance(i, dict)]  # delivered items move to the archive
    numbers = set(timeline) | set(decs) | set(docs) | {int(i["sprint"]) for i in items if number(i.get("sprint")) is not None}
    current = int(plan["sprint"]) if ok(plan) and number(plan.get("sprint")) is not None else None
    if current is not None:
        numbers.add(current)
    sprints = []
    for n in sorted(numbers):
        mine = [i for i in items if i.get("sprint") == n]
        s: dict = {"sprint": n, **timeline.get(n, {"activities": [], "span_minutes": None}),
                   "tasks": {"total": len(mine),
                             "by_status": _tally(i.get("status") for i in mine),
                             "by_type": _tally(i.get("artefact_type") for i in mine),
                             "complexity_points": sum(number(i.get("complexity")) or 0 for i in mine),
                             "with_test_evidence": sum(1 for i in mine if i.get("test_evidence"))},
                   "decisions": decs.get(n, {"total": 0})}
        if n == current:  # plan.yaml describes the current sprint only
            wf, b = plan.get("workflow") or {}, plan.get("budget") or {}
            s["plan"] = {"status": closed(plan.get("status"), {"active", "completed", "abandoned"}),
                         "budget_total": number(b.get("total")), "budget_consumed": number(b.get("consumed")),
                         "pending": [activity_name(x) for x in (wf.get("pending") or [])],
                         "skipped": [activity_name((x or {}).get("activity") if isinstance(x, dict) else x)
                                     for x in (wf.get("skipped") or [])]}
        if n > 0:
            found = docs.get(n, {})
            s["documents"] = sorted(found)  # which standard sprint documents exist: the trace of past activities
            s["review"] = (findings(advisor.show(git, ref, f"docs/{found['review']}/sprint-{n:02d}/review.md"))
                           if "review" in found else None)
        sprints.append(s)
    d["sprints"] = sprints
    d["pool_items"] = sum(1 for i in items if number(i.get("sprint")) is None)
    if ok(status):
        d["counters"] = {k: number(status.get(k)) for k in
                         ("review_findings_open", "consecutive_acceptances", "pushback_dismissed",
                          "sessions_without_progress")}
        d["health_score"] = number((status.get("health") or {}).get("score"))
    return d


def _tally(values) -> dict:
    """Counts of short machine values (status, artefact type); anything that is not one becomes « other »."""
    out: dict = {}
    for v in values:
        k = str(v or "unknown").strip().lower()
        k = k if re.fullmatch(r"[a-z][a-z-]{1,20}", k) else "other"
        out[k] = out.get(k, 0) + 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Process counters of every roster project, without identity or free text.")
    ap.add_argument("--roster", required=True, type=Path, help="private CSV: id,name,repo[,project][,url] (the advisor's)")
    ap.add_argument("--out", type=Path, help="JSON to write (default: metrics.json next to the roster)")
    ap.add_argument("--ids", type=Path, help="private table random id <-> learner/repo (default: metrics-ids.json next to the roster)")
    ap.add_argument("--cache", type=Path, help="folder of the read-only clones (default: .advisor-cache next to the roster)")
    ap.add_argument("--no-fetch", action="store_true", help="do not contact GitHub: reuse the cache")
    a = ap.parse_args()
    if advisor.yaml is None:
        print("metrics_export: PyYAML is needed (pip install pyyaml)", file=sys.stderr)
        return 1
    if not a.roster.is_file():
        print(f"metrics_export: roster not found: {a.roster}", file=sys.stderr)
        return 1
    base = a.roster.resolve().parent
    out = a.out or base / "metrics.json"
    ids_file = a.ids or base / "metrics-ids.json"
    cache = a.cache or base / ".advisor-cache"
    ids = json.loads(ids_file.read_text(encoding="utf-8")) if ids_file.is_file() else {}
    projects, skipped = [], 0
    for entry in advisor.read_roster(a.roster):
        git, ns, _problem = advisor.sync(entry, cache, not a.no_fetch)
        m = measure(git, ns) if git is not None else None
        if m is None:
            skipped += 1
            continue
        key = f"{entry['id']}|{entry['repo']}"
        if key not in ids:
            ids[key] = secrets.token_hex(8)
        projects.append({"project_id": ids[key], **m})
    projects.sort(key=lambda p: p["project_id"])  # roster order would hint at who is who
    ids_file.write_text(json.dumps(ids, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ids_file.chmod(0o600)
    out.write_text(json.dumps({"format": FORMAT, "projects": projects}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(projects)} project(s) measured, {skipped} without GSE-One state or unreadable.")
    print(f"Metrics (no identity, no free text): {out}")
    print(f"Private table random id <-> learner:  {ids_file}   (keep it with the roster, never with the metrics)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
