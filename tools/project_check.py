#!/usr/bin/env python3
"""tutor check — check that your project is ready: git, tutor window, GitHub, .env, card, GSE-One, trainer.

Run it in your project folder (or give the folder):

    ~/ai4se/ai4se-kit/tutor check
    ~/ai4se/ai4se-kit/tutor check ~/ai4se/miniproject

Read-only: it changes nothing, neither in your folder nor on GitHub. One line per check:

    OK     <what>
    TO DO  <what> — fix: <the command to run in your project folder>
    LATER  <what> (checked once the lines above are OK)
    INFO   <what>

Last line: "All OK." (exit 0), or "<n> to do: ..." (exit 1). Run each fix, then "tutor check" again.
Uses git and gh only; never prints a token. Standard library only.
"""
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

TRAINER = "nicolasguelfi"
LABEL = "gse-advisor"
LABEL_COLOR = "5319E7"
CARD = "docs/project.md"
GSE_CONFIG = ".gse/config.yaml"
TIMEOUT = 30
HOME = Path.home()
GH_AUTH_FIX = "gh auth status"
GH_MIN = (2, 21)          # gh label create and gh repo set-default
GH_OLD_FIX_LINUX = "the block of ~/ai4se/ai4se-kit/syllabus/recovery.md, section « gh is too old »"
GH_OLD_FIX_MAC = "brew upgrade gh"
GITHUB_URL = re.compile(r"github\.com[:/]+([^/\s]+)/([^/\s]+?)(?:\.git)?/?$")

todo = 0


def say(tag: str, what: str, fix: str = "") -> None:
    global todo
    if tag == "TO DO":
        todo += 1
    line = f"{tag:<7}{what}"
    if fix:
        line += f" — fix: {fix}"
    print(line)


def run(args, cwd: Path, timeout: int = TIMEOUT):
    env = dict(os.environ, GH_PROMPT_DISABLED="1", NO_COLOR="1", GIT_TERMINAL_PROMPT="0")
    try:
        p = subprocess.run(args, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""


def git(root: Path, *args):
    return run(["git", *args], root)


def gh_version(cwd: Path):
    """(major, minor) of the installed gh, or None when gh is missing."""
    code, out = run(["gh", "--version"], cwd)
    m = re.search(r"gh version (\d+)\.(\d+)", out) if code == 0 else None
    return (int(m.group(1)), int(m.group(2))) if m else None


def gh_check(cwd: Path) -> bool:
    """Prints the gh line; True when gh is recent enough."""
    v = gh_version(cwd)
    fix = GH_OLD_FIX_MAC if sys.platform == "darwin" else GH_OLD_FIX_LINUX
    what = f"gh at {GH_MIN[0]}.{GH_MIN[1]} or more"
    if v is None:
        say("TO DO", f"{what} (gh not found)", fix)
        return False
    if v < GH_MIN:
        say("TO DO", f"{what} (this one is {v[0]}.{v[1]})", fix)
        return False
    say("OK", f"{what} ({v[0]}.{v[1]})")
    return True


def tracked(root: Path, path: str) -> bool:
    return git(root, "ls-files", "--error-unmatch", "--", path)[0] == 0


def home_form(p: Path) -> str:
    """A path as the learner types it: ~/… under the home folder."""
    try:
        return "~/" + str(p.relative_to(HOME))
    except ValueError:
        return str(p)


def tutor_paths(course: Path) -> list:
    """The folders the tutor window may read (same file and rules as « tutor paths »)."""
    conf = Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config") / "ai4se" / "tutor-paths"
    paths = [course]
    if conf.is_file():
        for line in conf.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                paths.append(Path(os.path.expanduser(line)).resolve())
    return paths


def main() -> int:
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help")):
        print("usage: tutor check [your-project-folder]   (default: the current folder)")
        return 0 if len(sys.argv) == 2 else 1
    folder = Path(sys.argv[1] if len(sys.argv) == 2 else os.getcwd()).expanduser().resolve()
    if not folder.is_dir():
        print(f"tutor check: not a folder: {folder}", file=sys.stderr)
        return 1
    kit = Path(os.environ.get("AI4SE_KIT") or Path(__file__).resolve().parent.parent).resolve()
    tutor = f"{home_form(kit)}/tutor"
    if not re.fullmatch(r"[~\w./+-]+", tutor):
        tutor = shlex.quote(str(kit / "tutor"))
    course = Path(os.environ.get("AI4SE_HOME") or (kit.parent if kit.parent not in (HOME, Path("/")) else HOME / "ai4se")).resolve()
    gse_tag = os.environ.get("AI4SE_GSE_TAG", "")
    if not gse_tag:
        m = re.search(r'^GSE_TAG="(.*)"$', (kit / "setup-learner.sh").read_text(encoding="utf-8", errors="ignore"), re.M)
        gse_tag = m.group(1) if m else ""
    refused = [kit] + ([Path(os.environ["AI4SE_GSE_DIR"]).resolve()] if os.environ.get("AI4SE_GSE_DIR") else [])
    for r in refused:
        if folder == r or r in folder.parents:
            print("tutor check: run it in your project folder, not in the kit or the GSE-One clone", file=sys.stderr)
            return 1

    # 1. git repository
    code, top = run(["git", "rev-parse", "--show-toplevel"], folder)
    is_repo = code == 0 and top != ""
    root = Path(top).resolve() if is_repo else folder
    print(f"Project: {root}")
    gh_new = gh_check(root)
    if is_repo:
        say("OK", "git repository")
    else:
        say("TO DO", "git repository", "git init")

    later = lambda what: say("LATER", f"{what} (checked once the lines above are OK)")

    # 2. at least one commit
    has_commit = is_repo and git(root, "rev-parse", "--verify", "-q", "HEAD")[0] == 0
    if not is_repo:
        later("at least one commit")
    elif has_commit:
        say("OK", "at least one commit")
    elif any(p.name != ".git" for p in root.iterdir()):
        say("TO DO", "at least one commit", "git add -A -- . ':!.env' && git commit -m \"chore: start my project\"")
    else:
        say("TO DO", "at least one commit (the folder is empty: create your project files first)")

    # 2b. the tutor window can read this folder (the course folder always can)
    what = "tutor window can read this folder"
    if not is_repo:
        later(what)
    elif any(root == p or p in root.parents for p in tutor_paths(course)):
        say("OK", what)
    else:
        r = home_form(root)
        say("TO DO", what, f"{tutor} add " + (f'"{r}"' if not re.search(r'["$`\\]', r) else shlex.quote(str(root))))

    # 3. remote origin on GitHub
    owner = name = ""
    if not is_repo:
        later("remote origin on GitHub")
    else:
        code, url = git(root, "remote", "get-url", "origin")
        m = GITHUB_URL.search(url) if code == 0 else None
        create = f"gh repo create {shlex.quote(root.name)} --public --source=. --remote=origin"
        if m:
            owner, name = m.group(1), m.group(2)
            say("OK", f"remote origin on GitHub ({owner}/{name})")
        elif code == 0:
            say("TO DO", "remote origin on GitHub (origin is not on GitHub)",
                f"git remote rename origin old-origin && {create}")
        else:
            say("TO DO", "remote origin on GitHub", create)
    repo = f"{owner}/{name}" if owner else ""

    # 4. GitHub repository public (needs gh and the network)
    gh_ok = bool(repo) and gh_new and run(["gh", "auth", "status"], root)[0] == 0
    repo_exists = False
    if not repo or not gh_new:
        later("GitHub repository public")
    elif not gh_ok:
        say("TO DO", "GitHub repository public (gh not signed in, or no network)", GH_AUTH_FIX)
    else:
        code, vis = run(["gh", "repo", "view", repo, "--json", "visibility", "-q", ".visibility"], root)
        if code != 0:
            say("TO DO", f"GitHub repository public ({repo} not found on GitHub)", f"gh repo create {repo} --public")
        else:
            repo_exists = True
            if vis.upper() == "PUBLIC":
                say("OK", "GitHub repository public")
            else:
                say("TO DO", f"GitHub repository public (it is {vis.lower() or 'not public'})",
                    f"gh repo edit {repo} --visibility public --accept-visibility-change-consequences")

    # 5. .gitignore lists .env
    gi = root / ".gitignore"
    lines = gi.read_text(encoding="utf-8", errors="ignore").splitlines() if gi.is_file() else []
    if not is_repo:
        later(".gitignore lists .env")
    elif any(l.strip() in (".env", "/.env") for l in lines):
        say("OK", ".gitignore lists .env")
    else:
        ends_nl = (not gi.is_file()) or gi.stat().st_size == 0 or gi.read_bytes().endswith(b"\n")
        add = "echo .env >> .gitignore" if ends_nl else "printf '\\n.env\\n' >> .gitignore"
        say("TO DO", ".gitignore lists .env", f'{add} && git add .gitignore && git commit -m "chore: ignore .env"')

    # 6. .env not tracked
    if not is_repo:
        later(".env not in git")
    elif tracked(root, ".env"):
        say("TO DO", ".env not in git (it is tracked: tell your trainer, the key may need a new one)",
            'git rm --cached .env && git commit -m "chore: untrack .env"')
    else:
        say("OK", ".env not in git")

    # 7. project card committed
    if not is_repo:
        later(f"project card {CARD} committed")
    elif not (root / CARD).is_file():
        say("TO DO", f"project card {CARD} committed (missing)", "the slide « Your Card in Your Project »")
    elif tracked(root, CARD):
        say("OK", f"project card {CARD} committed")
    else:
        say("TO DO", f"project card {CARD} committed",
            f'git add {CARD} && git commit -m "docs: add my project card"')

    # 8. GSE-One started
    gse_started = (root / GSE_CONFIG).is_file()
    if gse_started:
        say("OK", f"GSE-One started ({GSE_CONFIG})")
    else:
        say("TO DO", f"GSE-One started ({GSE_CONFIG} missing)", "day 4, Practice 22, steps 2-3: in opencode, /gse-go (or /gse-go --adopt for a project you already had)")

    # 8b. GSE-One at the course version (as « tutor gse »); its fix commits, so it comes before « pushed »
    want = gse_tag.lstrip("v")
    what = f"GSE-One at {gse_tag}"
    if not is_repo or not has_commit:
        later(what)
    else:
        vf = root / ".opencode" / "VERSION"
        have = vf.read_text(encoding="utf-8", errors="ignore").splitlines()[0].strip().lstrip("v") if vf.is_file() and vf.stat().st_size else ""
        if want and have == want:
            say("OK", what)
        else:
            say("TO DO", f"{what} (this project has {have or 'none'})", f"{tutor} gse")

    # 9. .gse/ committed
    if not is_repo or not gse_started:
        later(".gse/ committed")
    elif git(root, "ls-files", "--", ".gse")[1]:
        say("OK", ".gse/ committed")
    else:
        say("TO DO", ".gse/ committed", 'git add .gse && git commit -m "chore: GSE-One state"')

    # 10. label gse-advisor
    if not repo or not gh_new or (gh_ok and not repo_exists):
        later(f"label {LABEL} on GitHub")
    elif not gh_ok:
        say("TO DO", f"label {LABEL} on GitHub (gh not signed in, or no network)", GH_AUTH_FIX)
    else:
        code, out = run(["gh", "label", "list", "-R", repo, "--search", LABEL, "--limit", "100"], root)
        names = [l.split("\t")[0].strip() for l in out.splitlines()]
        if code != 0:
            say("TO DO", f"label {LABEL} on GitHub (could not read the labels)", GH_AUTH_FIX)
        elif LABEL in names:
            say("OK", f"label {LABEL} on GitHub")
        else:
            say("TO DO", f"label {LABEL} on GitHub", f"gh label create {LABEL} --color {LABEL_COLOR} --force -R {repo} (or: {tutor} invite)")

    # 11. trainer is a collaborator (or invited)
    what = f"trainer {TRAINER} on the repository"
    if not repo or not gh_new or (gh_ok and not repo_exists):
        later(what)
    elif owner.lower() == TRAINER.lower():
        say("OK", f"{what} (the trainer owns it)")
    elif not gh_ok:
        say("TO DO", f"{what} (gh not signed in, or no network)", GH_AUTH_FIX)
    elif run(["gh", "api", f"repos/{repo}/collaborators/{TRAINER}"], root)[0] == 0:
        say("OK", "trainer is a collaborator")
    else:
        code, out = run(["gh", "api", f"repos/{repo}/invitations", "-q", ".[].invitee.login"], root)
        if code == 0 and TRAINER.lower() in (l.strip().lower() for l in out.splitlines()):
            say("OK", "trainer invited (the trainer accepts it)")
        else:
            say("TO DO", what, f'gh api -X PUT "repos/{repo}/collaborators/{TRAINER}" (or: {tutor} invite)')

    # 12. everything pushed (local view of origin: no network)
    what = "every branch pushed to origin"
    if not repo or not has_commit:
        later(what)
    else:
        code, out = git(root, "for-each-ref", "--format=%(refname:short)", "refs/heads")
        missing = []
        for b in out.splitlines():
            rc, ahead = git(root, "rev-list", "--count", f"refs/remotes/origin/{b}..refs/heads/{b}")
            if rc != 0 or ahead not in ("", "0"):
                missing.append(b)
        if missing:
            shown = ", ".join(missing[:5]) + (" …" if len(missing) > 5 else "")
            say("TO DO", f"{what} (not pushed: {shown})", "git push --all origin && git push --tags origin")
        else:
            say("OK", what)

    # 13. information only
    if is_repo:
        changed = [l for l in git(root, "status", "--porcelain")[1].splitlines() if l.strip()]
        if changed:
            say("INFO", f"{len(changed)} file(s) changed, not committed")

    if todo == 0:
        print("All OK.")
        return 0
    print(f'{todo} to do: run each fix, then "tutor check" again.')
    return 1


if __name__ == "__main__":
    sys.exit(main())
