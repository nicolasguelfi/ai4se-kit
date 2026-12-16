#!/usr/bin/env python3
"""AI4SE session metrics — counters about the opencode sessions the learners handed in (`tutor sessions`).

Trainer side, read-only. Give it the collected archives (or folders where you unzipped them):

  python3 sessions_metrics.py /private/place/upload-collected/ai4se-sessions/*.zip
  python3 sessions_metrics.py --out /private/place/sessions-metrics.json /private/place/unzipped/sessions-v07-…

For zip archives it asks once for the room password (nothing shows while you type; it is never on the
command line and never saved) and reads them in memory: nothing decrypted is written to disk. Run it in a
plain terminal, not inside an agent session.

What the output holds, per learner: versions (kit, GSE-One, opencode), and per session: agent, model,
tokens, cost, duration, outcome, numbers of user and assistant messages, tool calls by tool, shell
commands, and how many times each `/gse-…` command was typed.
What it never holds: a name, a course identifier (vNN), a folder, a session title or id, a date, or any
text of the exchanges. The sessions are read in full to count; only the counts leave.

Each learner gets a random identifier. The table « random identifier <-> course identifier » goes to a
SEPARATE private file (sessions-metrics-ids.json, next to the output): keep it private, never with the
metrics. When a learner sent several archives, only the newest is counted.
With few learners, share aggregated results, not the per-learner file. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
import zipfile
from getpass import getpass
from pathlib import Path

FORMAT = 1
NAME = re.compile(r"[A-Za-z][A-Za-z0-9_.:/-]{0,60}")       # agent, tool and model names: short machine words
GSE = re.compile(r"(?:^|\s)/gse[:-]([a-z]{2,12})\b")
LABEL = re.compile(r"v\d{2}")
VERSION = re.compile(r"v?\d[\w.-]{0,30}")


def word(x, default="unknown") -> str:
    s = str(x or "").strip()
    return s if NAME.fullmatch(s) else ("other" if s else default)


def num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def bump(d: dict, k: str, n: int = 1) -> None:
    d[k] = d.get(k, 0) + n


class Archive:
    """One handed-in archive: a zip (read in memory) or a folder where it was unzipped."""

    def __init__(self, path: Path, password: bytes | None):
        self.path, self.zip = path, None
        if path.is_file():
            self.zip = zipfile.ZipFile(path)
            if password:
                self.zip.setpassword(password)
            self.names = [n for n in self.zip.namelist() if not n.endswith("/")]
        else:
            self.names = [str(p.relative_to(path)) for p in path.rglob("*.json")]

    def read(self, name: str):
        raw = self.zip.read(name) if self.zip else (self.path / name).read_bytes()
        return json.loads(raw.decode("utf-8", errors="replace"))

    def index(self) -> str | None:
        return next((n for n in self.names if Path(n).name == "index.json"), None)

    def sessions(self) -> list[str]:
        return sorted(n for n in self.names if Path(n).parent.name == "sessions" and Path(n).name.startswith("ses_"))


def measure_session(data: dict) -> dict:
    info = data.get("info") if isinstance(data.get("info"), dict) else {}
    msgs = [m for m in (data.get("messages") or []) if isinstance(m, dict)]
    t = info.get("time") or {}
    model = info.get("model") or {}
    tok = info.get("tokens") or {}
    cache = tok.get("cache") or {}
    out: dict = {
        "sub_agent": bool(info.get("parentID")),
        "agent": word(info.get("agent")),
        "model": word(model.get("id")),
        "outcome": word(info.get("outcome")),
        "cost": num(info.get("cost")),
        "tokens": {"input": num(tok.get("input")), "output": num(tok.get("output")), "reasoning": num(tok.get("reasoning")),
                   "cache_read": num(cache.get("read")), "cache_write": num(cache.get("write"))},
        "span_minutes": (int((t["updated"] - t["created"]) // 60000)
                         if num(t.get("updated")) is not None and num(t.get("created")) is not None else None),
        "user_messages": 0, "assistant_messages": 0, "shell_commands": 0, "tool_calls": {}, "gse_commands": {},
    }
    for m in msgs:
        kind = m.get("type")
        if kind == "user":
            out["user_messages"] += 1
            for a in GSE.findall(str(m.get("text") or "")):
                bump(out["gse_commands"], a)
        elif kind == "assistant":
            out["assistant_messages"] += 1
            for part in (m.get("content") or []):
                if isinstance(part, dict) and part.get("type") == "tool":
                    bump(out["tool_calls"], word(part.get("tool") or part.get("name")))
        elif kind == "shell":
            out["shell_commands"] += 1
    out["_created"] = num(t.get("created"))
    return out


def measure_archive(a: Archive) -> tuple[str, str, dict]:
    """Return (course label, creation stamp of the archive, metrics)."""
    idx = a.index()
    meta = a.read(idx) if idx else {}
    label = str(meta.get("label") or "")
    if not LABEL.fullmatch(label):
        m = LABEL.search(a.path.name)
        label = m.group(0) if m else "v??"
    sessions, unreadable = [], 0
    parents = {str(x.get("id")): x.get("parentID") for x in (meta.get("sessions") or []) if isinstance(x, dict)}
    for n in a.sessions():
        try:
            s = measure_session(a.read(n))
            s["sub_agent"] = s["sub_agent"] or bool(parents.get(Path(n).stem))  # the index also records the parent
            sessions.append(s)
        except (ValueError, KeyError, TypeError):
            unreadable += 1
    sessions.sort(key=lambda s: (s["_created"] is None, s["_created"] or 0))
    start = next((s["_created"] for s in sessions if s["_created"] is not None), None)
    for i, s in enumerate(sessions, 1):
        c = s.pop("_created")
        s["order"] = i
        s["minutes_since_first_session"] = int((c - start) // 60000) if (c is not None and start is not None) else None
    totals: dict = {"sessions": len(sessions), "sub_agent_sessions": sum(1 for s in sessions if s["sub_agent"]),
                    "cost": round(sum(s["cost"] or 0 for s in sessions), 4),
                    "tokens_input": sum(s["tokens"]["input"] or 0 for s in sessions),
                    "tokens_output": sum(s["tokens"]["output"] or 0 for s in sessions),
                    "user_messages": sum(s["user_messages"] for s in sessions),
                    "shell_commands": sum(s["shell_commands"] for s in sessions),
                    "tool_calls": {}, "gse_commands": {}, "models": {}, "agents": {}}
    for s in sessions:
        for k, v in s["tool_calls"].items():
            bump(totals["tool_calls"], k, v)
        for k, v in s["gse_commands"].items():
            bump(totals["gse_commands"], k, v)
        bump(totals["models"], s["model"])
        bump(totals["agents"], s["agent"])
    ver = lambda x: str(x) if VERSION.fullmatch(str(x or "")) else "unknown"
    oc = str(meta.get("opencode") or "").split()
    d = {"kit": ver(meta.get("kit")), "gse_one": ver(meta.get("gse_one")), "opencode": ver(oc[-1] if oc else ""),
         "sessions_failed_at_export": len(meta.get("failed") or []), "sessions_unreadable": unreadable,
         "course_key_occurrences": num(meta.get("course_key_occurrences")),
         "totals": totals, "sessions": sessions}
    return label, str(meta.get("created") or a.path.name), d


def main() -> int:
    ap = argparse.ArgumentParser(description="Counters of the handed-in opencode sessions, without identity or text.")
    ap.add_argument("archives", nargs="+", type=Path, help="sessions-vNN-….zip files, or folders where they were unzipped")
    ap.add_argument("--out", type=Path, help="JSON to write (default: sessions-metrics.json next to the first archive)")
    ap.add_argument("--ids", type=Path, help="private table random id <-> course identifier (default: sessions-metrics-ids.json next to the output)")
    ap.add_argument("--password-file", type=Path, help="private file holding the room password on its first line (instead of the prompt)")
    a = ap.parse_args()
    missing = [str(p) for p in a.archives if not p.exists()]
    if missing:
        print(f"sessions_metrics: not found: {', '.join(missing)}", file=sys.stderr)
        return 1
    out = a.out or a.archives[0].resolve().parent / "sessions-metrics.json"
    ids_file = a.ids or out.parent / "sessions-metrics-ids.json"
    password = None
    if a.password_file:
        if not a.password_file.is_file():
            print(f"sessions_metrics: password file not found: {a.password_file}", file=sys.stderr)
            return 1
        password = a.password_file.read_text(encoding="utf-8").splitlines()[0].strip().encode("utf-8") or None
    elif any(p.is_file() for p in a.archives):
        password = getpass("Room password of the archives (nothing shows; empty if none): ").encode("utf-8") or None
    newest: dict = {}
    problems = 0
    for p in a.archives:
        try:
            label, stamp, d = measure_archive(Archive(p, password))
        except RuntimeError:  # zipfile: bad password
            print(f"  wrong password, skipped: {p.name}", file=sys.stderr)
            problems += 1
            continue
        except (zipfile.BadZipFile, OSError, ValueError) as e:
            print(f"  unreadable, skipped: {p.name} ({e.__class__.__name__})", file=sys.stderr)
            problems += 1
            continue
        if label not in newest or stamp > newest[label][0]:
            newest[label] = (stamp, d)
    ids = json.loads(ids_file.read_text(encoding="utf-8")) if ids_file.is_file() else {}
    learners = []
    for label, (_stamp, d) in newest.items():
        if label not in ids:
            ids[label] = secrets.token_hex(8)
        learners.append({"learner_id": ids[label], **d})
    learners.sort(key=lambda x: x["learner_id"])  # the input order would hint at who is who
    out.parent.mkdir(parents=True, exist_ok=True)
    ids_file.write_text(json.dumps(ids, indent=2) + "\n", encoding="utf-8")
    ids_file.chmod(0o600)
    out.write_text(json.dumps({"format": FORMAT, "learners": learners}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(learners)} learner(s) measured from {len(a.archives)} archive(s); {problems} archive(s) skipped; "
          f"{len(a.archives) - problems - len(learners)} older duplicate(s) ignored.")
    print(f"Metrics (no identity, no text):                 {out}")
    print(f"Private table random id <-> course identifier:  {ids_file}   (never with the metrics)")
    return 0 if learners else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nStopped; nothing written.", file=sys.stderr)
        sys.exit(1)
