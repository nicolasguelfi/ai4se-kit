#!/usr/bin/env python3
"""tutor sessions — hand your trainer the opencode sessions of your mini-project.

Run it in your mini-project folder:

    ~/ai4se/ai4se-kit/tutor sessions            build the password-protected zip, then send it
    ~/ai4se/ai4se-kit/tutor sessions --send     send again the newest zip (if the sending failed)

Step 1 lists the opencode sessions whose folder is this project (or a folder inside it,
such as GSE-One's .worktrees/), asks a typed « yes », exports each session raw through
opencode's own command (never its database, which also holds the model key), and zips them
with the password your trainer gives in the room (zip asks for it twice; it never appears on
the command line). The zip is written to ~/ai4se/sessions-export/, outside every repository.
Nothing is committed or pushed.

Sending uses the course key of the project's .env (COOLIFY_API_TOKEN, the one used to deploy;
if the .env has none, it asks for it without echo and does not save it), passed to curl on its standard input, never as an argument, never printed or saved elsewhere;
it says « received » only when the server reports the same SHA-256 and size.
"""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from getpass import getpass
from pathlib import Path

HOME = Path.home()
MAX_BYTES = 200 * 1024 * 1024
UPLOAD_URL = "https://upload.streamtex.org/ai4se-sessions"
USAGE = "usage: tutor sessions   or   tutor sessions --send   (in your mini-project folder)"


def die(msg: str) -> int:
    print(f"tutor sessions: {msg}", file=sys.stderr)
    return 1


def run(args, cwd=None, timeout=120, env=None):
    try:
        p = subprocess.run(args, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return p.returncode, p.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""


def course_home() -> Path:
    if os.environ.get("AI4SE_HOME"):
        return Path(os.environ["AI4SE_HOME"])
    kit = Path(os.environ.get("AI4SE_KIT") or Path(__file__).resolve().parent.parent)
    return kit.parent if kit.parent not in (HOME, Path("/")) else HOME / "ai4se"


def export_dir() -> Path:
    return course_home() / "sessions-export"


def opencode_env() -> dict:
    env = dict(os.environ)
    env.pop("OPENCODE_CONFIG", None)  # the tutor window's config must not apply here
    return env


def env_value(root: Path, key: str) -> str:
    f = root / ".env"
    if not f.is_file():
        return ""
    for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if line.startswith(key + "="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def all_sessions():
    """Every session of the machine, through opencode's paged api (newest first, page by page,
    until a page comes back empty; cursor.next is never empty, even on the last page)."""
    seen, out, cursor = set(), [], ""
    for _ in range(200):
        args = ["opencode", "api", "--standalone", "session.list", "--param", "limit=1000"]
        if cursor:
            args += ["--param", f"cursor={cursor}"]
        code, raw = run(args, timeout=180, env=opencode_env())
        if code != 0:
            return None
        data = json.loads(raw)  # ValueError handled by the caller
        page = data.get("data") if isinstance(data, dict) else data
        page = [s for s in (page or []) if isinstance(s, dict) and s.get("id") not in seen]
        if not page:
            break
        for s in page:
            seen.add(s.get("id"))
        out += page
        nxt = data.get("cursor", {}).get("next") if isinstance(data, dict) else ""
        if not nxt or nxt == cursor:
            break
        cursor = nxt
    return out


def directory_of(s: dict) -> str:
    loc = s.get("location")
    if isinstance(loc, dict) and loc.get("directory"):
        return str(loc["directory"])
    for k in ("directory", "cwd", "path"):
        if s.get(k):
            return str(s[k])
    return ""


def stamp(s: dict, which: str) -> str:
    t = s.get("time")
    v = t.get(which) if isinstance(t, dict) else s.get(which)
    if isinstance(v, (int, float)):
        v = v / 1000 if v > 1e11 else v
        return datetime.datetime.fromtimestamp(v).strftime("%Y-%m-%d %H:%M")
    return str(v or "")


def inside(d: str, root: Path) -> bool:
    if not d:
        return False
    try:
        p = Path(d).expanduser().resolve()
    except OSError:
        return False
    return p == root or root in p.parents


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def project_root():
    code, top = run(["git", "rev-parse", "--show-toplevel"], cwd=Path.cwd())
    if code != 0 or not top.strip():
        return None
    root = Path(top.strip()).resolve()
    # inside a GSE-One worktree: the project is the main working tree
    code, common = run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root)
    if code == 0 and common.strip():
        c = Path(common.strip()).resolve()
        if c.name == ".git":
            root = c.parent
    return root


def label_for(root: Path) -> str:
    v = env_value(root, "DEPLOY_USER")
    if len(v) == 3 and v[0] == "v" and v[1:].isdigit():
        return v
    while True:
        v = input("Your course identifier, with the v (such as: v01; it is DEPLOY_USER in your .env; ask the trainer if you have none): ").strip()
        if len(v) == 3 and v[0] == "v" and v[1:].isdigit():
            return v
        print("  expected the letter v followed by two digits, such as: v01")


def build() -> int:
    if not shutil.which("opencode"):
        return die("opencode not found")
    if not shutil.which("zip"):
        return die("zip not found — Ubuntu/WSL: sudo apt-get install -y zip   macOS: it is built in, raise your hand")
    root = project_root()
    if root is None:
        return die("run it in your mini-project folder (a git repository)")
    if root in (HOME, Path("/")):
        return die(f"refused: {root} is not a project folder")

    print("Reading the list of your opencode sessions…")
    try:
        everything = all_sessions()
    except ValueError:
        return die("could not read opencode's session list (not JSON) — raise your hand")
    if everything is None:
        return die("opencode could not list the sessions — run « tutor history » to see why")
    # rule: a session whose folder is the project (or inside it), plus every sub-agent session
    # (parentID) descending from a selected one, wherever its own folder is
    chosen = {s.get("id") for s in everything if inside(directory_of(s), root)}
    grew = True
    while grew:
        grew = False
        for s in everything:
            if s.get("id") not in chosen and s.get("parentID") in chosen:
                chosen.add(s.get("id"))
                grew = True
    sessions = [s for s in everything if s.get("id") in chosen]
    if not sessions:
        return die(f"no opencode session found for {root}")
    sessions.sort(key=lambda s: stamp(s, "created"))

    label = label_for(root)
    print(f"\nThis will copy the {len(sessions)} opencode session(s) of {root}")
    print("into ONE zip protected by the password your trainer gives in the room.")
    print("Each session is your full exchange with the agent (your messages, its answers, the files it read).")
    print("Nothing is committed or pushed; « tutor sessions --send » sends the zip later.\n")
    for s in sessions:
        print(f"  {stamp(s, 'created'):16}  {str(s.get('id', ''))[:30]:30}  {str(s.get('title', ''))[:50]}")
        print(f"  {'':16}  {directory_of(s)}")
    if input('\nType « yes » to continue: ').strip().lower() != "yes":
        print("Nothing done.")
        return 1

    out_dir = export_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    when = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    name = f"sessions-{label}-{when}"
    out = out_dir / f"{name}.zip"
    token = env_value(root, "COOLIFY_API_TOKEN")
    with tempfile.TemporaryDirectory(prefix="ai4se-sessions-") as tmp:
        folder = Path(tmp) / name
        (folder / "sessions").mkdir(parents=True)
        index, failed, token_hits = [], [], 0
        for i, s in enumerate(sessions, 1):
            sid = str(s.get("id", ""))
            if not sid.startswith("ses_") or not sid[4:].isalnum():
                failed.append(sid)
                continue
            print(f"  exporting {i}/{len(sessions)} {sid}…", flush=True)
            code, text = run(["opencode", "session", "export", "--standalone", sid], timeout=300, env=opencode_env())
            if code != 0 or not text.strip():
                failed.append(sid)
                continue
            (folder / "sessions" / f"{sid}.json").write_text(text, encoding="utf-8")
            if token:
                token_hits += text.count(token)
            index.append({**{k: s.get(k) for k in ("id", "parentID", "title", "time", "model", "tokens", "cost")},
                          "directory": directory_of(s)})
        kit = Path(os.environ.get("AI4SE_KIT") or Path(__file__).resolve().parent.parent)
        _, ocv = run(["opencode", "--version"], env=opencode_env())
        meta = {
            "label": label,
            "created": datetime.datetime.now().isoformat(timespec="seconds"),
            "project": root.name,
            "kit": (kit / "VERSION").read_text().strip() if (kit / "VERSION").is_file() else "unknown",
            "gse_one": ((root / ".opencode" / "VERSION").read_text().strip()
                        if (root / ".opencode" / "VERSION").is_file() else "not installed"),
            "opencode": ocv.strip().splitlines()[0] if ocv.strip() else "unknown",
            "sessions": index,
            "failed": failed,
            "rule": "sessions whose location.directory is the project root or inside it, plus all their sub-agent descendants (parentID)",
            "course_key_occurrences": token_hits,
        }
        (folder / "index.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        if not index:
            return die("no session could be exported — raise your hand")
        print("\nzip now asks for the password given in the room (twice; nothing shows while you type).")
        if out.exists():
            out.unlink()
        p = subprocess.run(["zip", "-q", "-r", "-e", str(out), name], cwd=tmp)
        if p.returncode != 0 or not out.is_file():
            if out.exists():
                out.unlink()
            return die("zip failed (passwords different?) — run « tutor sessions » again")
    size = out.stat().st_size
    print(f"\nDone: {len(index)} session(s) exported" + (f", {len(failed)} failed: {' '.join(failed)}" if failed else "") + ".")
    if token:
        print(f"The course key (COOLIFY_API_TOKEN of your .env) appears {token_hits} time(s) in these sessions."
              + (" Tell your trainer." if token_hits else ""))
    print(f"File:    {out}")
    print(f"Size:    {size / 1024 / 1024:.1f} MB")
    print(f"SHA-256: {sha256(out)}")
    if size > MAX_BYTES:
        print("Warning: above 200 MB — tell your trainer before sending.")
    print("\nSending it to your trainer…")
    return send(root)


def send(root=None) -> int:
    if not shutil.which("curl"):
        return die("curl not found")
    zips = sorted(export_dir().glob("sessions-v*.zip"), key=lambda p: p.stat().st_mtime)
    if not zips:
        return die("no zip yet — run « tutor sessions » first")
    out = zips[-1]
    label = out.name.split("-")[1]
    size, digest = out.stat().st_size, sha256(out)
    print(f"Sending {out} ({size / 1024 / 1024:.1f} MB, SHA-256 {digest[:16]}…)")
    url = os.environ.get("AI4SE_UPLOAD_URL") or UPLOAD_URL
    if not (url.startswith(UPLOAD_URL.rsplit("/", 1)[0] + "/") or url.startswith("http://127.0.0.1:")):
        return die("AI4SE_UPLOAD_URL may only point to the course upload service")  # the course key goes nowhere else
    root = root or project_root()
    tok = env_value(root, "COOLIFY_API_TOKEN") if root else ""
    if not tok:
        print("Your project's .env has no course key (COOLIFY_API_TOKEN).")
        print("Paste the COOLIFY_API_TOKEN line of the course file your trainer sent you (nothing shows; it is not saved).")
        tok = getpass("Course key: ").strip()
        if tok.startswith("COOLIFY_API_TOKEN="):
            tok = tok.split("=", 1)[1].strip().strip('"').strip("'")
    if not tok or any(c in tok for c in '"\\\n\r '):
        return die(f"no valid course key — ask your trainer for the course file; the zip stays in {out.parent}, "
                   "then « tutor sessions --send »")
    config = (f'header = "Authorization: Bearer {tok}"\n'
              f'header = "X-Label: {label}"\n'
              'header = "Content-Type: application/zip"\n')
    args = ["curl", "--silent", "--show-error", "--fail", "--retry", "3", "--retry-delay", "5",
            "--max-time", "900", "--config", "-", "--data-binary", f"@{out}", "-X", "POST", url]
    try:
        p = subprocess.run(args, input=config, capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError as e:
        return die(f"curl could not start: {e}")
    if p.returncode != 0 and "401" in p.stderr:
        return die("the server refused the course key (check COOLIFY_API_TOKEN in this project's .env, or the line "
                   "you pasted), then « tutor sessions --send »")
    if p.returncode != 0:
        return die(f"sending failed: {p.stderr.strip() or 'curl exit ' + str(p.returncode)} — the zip stays in {out.parent}; "
                   "try again later with « tutor sessions --send »")
    try:
        answer = json.loads(p.stdout)
    except ValueError:
        return die("the server's answer is not the expected one — tell your trainer; the zip stays where it is")
    if answer.get("sha256") == digest and int(answer.get("size", -1)) == size:
        print("Received: the server stored exactly your file. Thank you.")
        return 0
    return die("the server stored something different from your file — send it again")


def main() -> int:
    a = sys.argv[1:]
    if a in ([], ["--build"]):
        return build()
    if a == ["--send"]:
        return send()
    print(USAGE)
    return 0 if a and a[0] in ("-h", "--help") else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nStopped; nothing sent.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:  # never a bare traceback in front of a learner
        print(f"tutor sessions: unexpected error ({e.__class__.__name__}: {e}) — raise your hand; nothing was sent.", file=sys.stderr)
        sys.exit(1)
