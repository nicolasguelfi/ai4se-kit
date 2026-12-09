#!/usr/bin/env python3
"""Copy a course stack (a starter app) into a project folder, without overwriting anything.

Usage (through the tutor):  tutor stack            -> list the stacks
                            tutor stack <name>     -> install that stack into the current folder
Direct:                     python3 stack.py [<name>] [--into DIR] [--name APP_NAME] [--check]

The stacks are the folders of <kit>/starters/ that hold a stack.json manifest; adding a stack is adding
a folder, no change here. The kit folder is found from this script's own location.
Never overwritten: files that already exist (line lists in "merged", e.g. .gitignore, only get their
missing lines appended), and never written: the protected paths below (the project's own state).
Files listed in the manifest's "templated" get its "placeholder" (default __APP_NAME__) replaced by the app name (default: the
target folder's name, made safe for package names and web addresses).
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
STARTERS = KIT / "starters"
MANIFEST = "stack.json"
PLACEHOLDER = "__APP_NAME__"
PROTECTED = {"docs", ".gse", ".opencode", ".git", "AGENTS.md", ".env"}  # never written, even if missing
NEVER_COPIED = {"node_modules", ".venv", "dist", "data", "__pycache__", ".pytest_cache", "coverage"}


def stacks() -> dict[str, tuple[Path, dict]]:
    found = {}
    for manifest in sorted(STARTERS.glob(f"*/{MANIFEST}")):
        data = json.loads(manifest.read_text())
        found[data.get("name", manifest.parent.name)] = (manifest.parent, data)
    return found


CODE_SUFFIXES = {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".java", ".kt",
                 ".go", ".rs", ".rb", ".php", ".cs", ".swift", ".dart", ".c", ".cpp", ".html"}
PROJECT_FILES = {"package.json", "pyproject.toml", "requirements.txt", "setup.py", "Pipfile", "pom.xml",
                 "build.gradle", "go.mod", "Cargo.toml", "Gemfile", "composer.json", "Dockerfile"}


def is_stack(target: Path, manifest: dict) -> bool:
    """The folder already holds this stack: its detection files exist and contain its markers."""
    det = manifest.get("detect", {})
    files = det.get("files", [])
    if not files or not all((target / f).is_file() for f in files):
        return False
    return all(m in (target / f).read_text(errors="ignore")
               for f, marks in det.get("contains", {}).items() for m in marks)


def existing_code(target: Path) -> list[str]:
    """Application code already in the folder (outside the project's state and tool folders)."""
    found = []
    for path in target.rglob("*"):
        rel = path.relative_to(target)
        if any(p in PROTECTED or p in NEVER_COPIED or p.startswith(".") for p in rel.parts[:-1]):
            continue
        if path.is_file() and (path.suffix in CODE_SUFFIXES or path.name in PROJECT_FILES):
            found.append(rel.as_posix())
    return sorted(found)


def app_name(folder: Path) -> str:
    name = re.sub(r"[^a-z0-9-]+", "-", folder.resolve().name.lower()).strip("-")
    return name or "app"


def version_of(tool: str) -> tuple[int, ...] | None:
    try:
        out = subprocess.run([tool, "--version"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
    return tuple(int(x) for x in m.groups()) if m else None


def check_requirements(manifest: dict) -> bool:
    """Each "requires" entry is a tool and a minimum version (">=X.Y.Z"); "upgrade" says how to get it."""
    ok = True
    for tool, spec in manifest.get("requires", {}).items():
        want = tuple(int(x) for x in re.findall(r"\d+", spec)[:3])
        have = version_of(tool)
        if have is None or have < want:
            ok = False
            found = ".".join(map(str, have)) if have else "not found"
            print(f"WARNING: {tool} {spec} is needed, found: {found}.")
            for line in manifest.get("upgrade", {}).get(tool, []):
                print(f"  {line}")
    return ok


def install(src: Path, manifest: dict, target: Path, name: str) -> int:
    check_requirements(manifest)
    placeholder = manifest.get("placeholder", PLACEHOLDER)
    skip = set(manifest.get("skip", [])) | {MANIFEST}
    templated = set(manifest.get("templated", []))
    merged = set(manifest.get("merged", []))
    copied, kept = [], []
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if rel.parts[0] in skip or any(p in NEVER_COPIED for p in rel.parts) or path.is_dir():
            continue
        dest = target / rel
        if rel.parts[0] in PROTECTED:
            kept.append(rel.as_posix())
            continue
        if dest.exists():
            if rel.as_posix() in merged:  # line lists (.gitignore): add the missing lines at the end
                have = set(dest.read_text().splitlines())
                extra = [ln for ln in path.read_text().splitlines() if ln and ln not in have]
                if extra:
                    text = dest.read_text()
                    sep = "" if text.endswith("\n") or not text else "\n"
                    dest.write_text(text + sep + f"# added by the {manifest.get('name')} stack\n" + "\n".join(extra) + "\n")
                    copied.append(f"{rel.as_posix()} (+{len(extra)} lines)")
                    continue
            kept.append(rel.as_posix())
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if rel.as_posix() in templated:
            dest.write_text(path.read_text().replace(placeholder, name))
        else:
            shutil.copy2(path, dest)
        copied.append(rel.as_posix())
    print(f"Stack « {manifest.get('name')} » — {manifest.get('label', '')}")
    print(f"App name: {name}   Folder: {target}")
    print(f"Copied ({len(copied)}): " + (", ".join(copied) or "nothing"))
    if kept:
        print(f"Kept as they were ({len(kept)}, not overwritten): " + ", ".join(kept))
    cmds = manifest.get("commands", {})
    print("Next, in this folder: " + " && ".join(cmds[k] for k in ("install", "test") if k in cmds)
          + (f" — then {cmds['dev']} to try it" if "dev" in cmds else ""))
    print("Then ask your agent to read STACK.md, check git status, and commit the new files.")
    return 0


def check() -> int:
    """Each manifest's default port must be the default of the Dockerfile and of the code."""
    bad = 0
    for name, (folder, m) in stacks().items():
        port = str(m.get("port_default", ""))
        docker = (folder / "Dockerfile").read_text()
        ok = f"ARG PORT={port}" in docker
        print(f"{'OK  ' if ok else 'FAIL'} {name}: Dockerfile ARG PORT={port}")
        bad += not ok
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("stack", nargs="?")
    ap.add_argument("--into", default=".", help="target folder (default: the current folder)")
    ap.add_argument("--name", help="app name (default: the target folder's name)")
    ap.add_argument("--check", action="store_true", help="check the manifests (maintainer)")
    ap.add_argument("--force", action="store_true", help="install even if another stack is already there")
    a = ap.parse_args()
    if a.check:
        return check()
    found = stacks()
    if not a.stack:
        print("Course stacks — install one in your project folder with: tutor stack <name>")
        for name, (_, m) in found.items():
            print(f"  {name:<6} {m.get('label', '')}")
        return 0
    if a.stack not in found:
        print(f"Unknown stack « {a.stack} ». Known: {', '.join(found)}", file=sys.stderr)
        return 2
    target = Path(a.into).resolve()
    if not target.is_dir():
        print(f"Not a folder: {target}", file=sys.stderr)
        return 2
    if target == KIT or KIT in target.parents:
        print("Run it in your project folder, not in the kit.", file=sys.stderr)
        return 2
    src, manifest = found[a.stack]
    if not is_stack(target, manifest) and not a.force:  # re-running the same stack is fine
        code = existing_code(target)
        if code:
            shown = ", ".join(code[:6]) + (f" … (+{len(code) - 6})" if len(code) > 6 else "")
            print(f"Nothing copied: this folder already holds application code ({shown}).\n"
                  f"« tutor stack » starts a NEW project from a course stack; on existing code it would mix two apps.\n"
                  f"Existing project: ask your trainer how to deploy it, or show it on your laptop.",
                  file=sys.stderr)
            return 2
    return install(src, manifest, target, a.name or app_name(target))


if __name__ == "__main__":
    sys.exit(main())
