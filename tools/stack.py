#!/usr/bin/env python3
"""Course stacks: start a project from a starter, or adapt an existing project to a stack's deployment contract.

Usage (through the tutor, in your project folder):
    tutor stack                      list the stacks
    tutor stack <name>               NEW project: copy the starter (app + deployment) into this folder
    tutor stack <name> --adapt       EXISTING project: copy only the deployment layer (Dockerfile, .dockerignore,
                                     STACK.md, .gitignore lines), never app code; then list what is missing
    tutor stack <name> --check       list the items of the deployment contract this folder does not meet yet
Options: --set KEY=VALUE (a contract value, e.g. BUILD_OUT=build or APP_MODULE=myapp; repeatable),
         --name APP_NAME, --into DIR, --force. Maintainer: python3 stack.py --selftest

The stacks are the folders of <kit>/starters/ holding a stack.json manifest; adding a stack is adding a folder.
The kit folder comes from this script's location. Nothing is ever overwritten (line lists in "merged", e.g.
.gitignore, only get their missing lines); the protected paths below are never written.
Templated files get __APP_NAME__ (or the manifest "placeholder") replaced by the app name (default: the folder's
name made safe), and each contract value __KEY__ replaced by its value (manifest "contract", or --set).
The contract of a project is read back from the ARG lines of its own Dockerfile: that file is its single source.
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
APP_TOKEN = "__APP_NAME__"
PROTECTED = {"docs", ".gse", ".opencode", ".git", "AGENTS.md", ".env"}  # never written, even if missing
NEVER_COPIED = {"node_modules", ".venv", "dist", "data", "__pycache__", ".pytest_cache", "coverage"}
CODE_SUFFIXES = {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".java", ".kt",
                 ".go", ".rs", ".rb", ".php", ".cs", ".swift", ".dart", ".c", ".cpp", ".html"}
PROJECT_FILES = {"package.json", "pyproject.toml", "requirements.txt", "setup.py", "Pipfile", "pom.xml",
                 "build.gradle", "go.mod", "Cargo.toml", "Gemfile", "composer.json", "Dockerfile"}


# ---------- stacks and their values ----------

def stacks() -> dict[str, tuple[Path, dict]]:
    found = {}
    for manifest in sorted(STARTERS.glob(f"*/{MANIFEST}")):
        data = json.loads(manifest.read_text())
        found[data.get("name", manifest.parent.name)] = (manifest.parent, data)
    return found


def app_name(folder: Path) -> str:
    name = re.sub(r"[^a-z0-9-]+", "-", folder.resolve().name.lower()).strip("-")
    return name or "app"


def dockerfile_args(path: Path) -> dict[str, str]:
    """ARG NAME=value lines of a Dockerfile (quotes removed)."""
    if not path.is_file():
        return {}
    out = {}
    for m in re.finditer(r'^ARG\s+(\w+)=(.*)$', path.read_text(), re.M):
        out.setdefault(m.group(1), m.group(2).strip().strip('"'))
    return out


def contract_of(manifest: dict, target: Path | None = None, overrides: dict | None = None) -> dict[str, str]:
    """Manifest defaults, then the project's own Dockerfile ARGs, then --set values."""
    values = {k: str(v) for k, v in manifest.get("contract", {}).items()}
    if target is not None:
        values.update({k: v for k, v in dockerfile_args(target / "Dockerfile").items()
                       if k in values and not v.startswith("__")})
    values.update(overrides or {})
    return values


def render(text: str, manifest: dict, name: str, values: dict) -> str:
    text = text.replace(manifest.get("placeholder", APP_TOKEN), name).replace(APP_TOKEN, name)
    for key, val in values.items():
        text = text.replace(f"__{key}__", val)
    return text


# ---------- what is already in the folder ----------

def is_stack(target: Path, manifest: dict) -> bool:
    """The folder already holds this stack: its detection files exist and contain its markers."""
    det = manifest.get("detect", {})
    files = det.get("files", [])
    if not files or not all((target / f).is_file() for f in files):
        return False
    return all(m in (target / f).read_text(errors="ignore")
               for f, marks in det.get("contains", {}).items() for m in marks)


def project_files(target: Path):
    """Files of the project, outside its state, tool and dependency folders."""
    for path in target.rglob("*"):
        rel = path.relative_to(target)
        if any(p in PROTECTED or p in NEVER_COPIED or p.startswith(".") for p in rel.parts[:-1]):
            continue
        if path.is_file():
            yield rel, path


def existing_code(target: Path) -> list[str]:
    return sorted(rel.as_posix() for rel, p in project_files(target)
                  if p.suffix in CODE_SUFFIXES or p.name in PROJECT_FILES)


# ---------- tools ----------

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


# ---------- copy ----------

def copy(src: Path, manifest: dict, target: Path, name: str, values: dict, only: list[str] | None) -> tuple[list, list]:
    skip = set(manifest.get("skip", [])) | {MANIFEST}
    templated = set(manifest.get("templated", []))
    merged = set(manifest.get("merged", []))
    copied, kept = [], []
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        r = rel.as_posix()
        if rel.parts[0] in skip or any(p in NEVER_COPIED for p in rel.parts) or path.is_dir():
            continue
        if only is not None and r not in only:
            continue
        dest = target / rel
        if rel.parts[0] in PROTECTED:
            kept.append(r)
            continue
        text = render(path.read_text(), manifest, name, values) if r in templated else None
        if dest.exists():
            if r in merged:  # line lists (.gitignore): add the missing lines at the end
                have = set(dest.read_text().splitlines())
                new = (text if text is not None else path.read_text()).splitlines()
                extra = [ln for ln in new if ln and ln not in have]
                if extra:
                    old = dest.read_text()
                    sep = "" if old.endswith("\n") or not old else "\n"
                    dest.write_text(old + sep + f"# added by the {manifest.get('name')} stack\n" + "\n".join(extra) + "\n")
                    copied.append(f"{r} (+{len(extra)} lines)")
                    continue
            kept.append(r)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if text is not None:
            dest.write_text(text)
        else:
            shutil.copy2(path, dest)
        copied.append(r)
    return copied, kept


def report(manifest: dict, target: Path, name: str, copied: list, kept: list) -> None:
    print(f"Stack « {manifest.get('name')} » — {manifest.get('label', '')}")
    print(f"App name: {name}   Folder: {target}")
    print(f"Copied ({len(copied)}): " + (", ".join(copied) or "nothing"))
    if kept:
        print(f"Kept as they were ({len(kept)}, not overwritten): " + ", ".join(kept))


# ---------- the contract check ----------

def unmet(manifest: dict, target: Path, values: dict) -> list[str]:
    """The contract items this folder does not meet (manifest "checks")."""
    missing = []
    code = "\n".join(p.read_text(errors="ignore") for rel, p in project_files(target)
                     if p.suffix in CODE_SUFFIXES and not rel.parts[0] in ("tests", "test"))
    pkg = {}
    if (target / "package.json").is_file():
        try:
            pkg = json.loads((target / "package.json").read_text()).get("scripts", {})
        except json.JSONDecodeError:
            missing.append("package.json is not valid JSON")
    for chk in manifest.get("checks", []):
        bad = []
        for f in chk.get("files", []):
            f = f.format(**values)
            if not (target / f).is_file():
                bad.append(f"missing {f}")
        for f, marks in chk.get("contains", {}).items():
            text = (target / f).read_text(errors="ignore") if (target / f).is_file() else ""
            bad += [f"{f} does not mention {m}" for m in marks if m not in text]
        for key in chk.get("npm_scripts_of", []):
            m = re.match(r"npm (?:run\s+)?([\w:.-]+)", values.get(key, ""))
            script = m.group(1) if m else None
            if script and script not in pkg:
                bad.append(f"no « {script} » script in package.json ({key}={values.get(key)})")
        for word in chk.get("code_mentions", []):
            if not re.search(rf"\b{word}\b", code):
                bad.append(f"no code reads {word}")
        if bad:
            missing.append(f"{chk['what']}: " + "; ".join(bad))
    return missing


def print_unmet(manifest: dict, target: Path, values: dict) -> int:
    items = unmet(manifest, target, values)
    shown = ", ".join(f"{k}={v}" for k, v in values.items())
    if not items:
        print(f"Deployment contract of « {manifest.get('name')} » met ({shown}).")
        return 0
    print(f"Deployment contract of « {manifest.get('name')} » ({shown}) — not met yet:")
    for it in items:
        print(f"  - {it}")
    print(f"Ask your agent: « Read \"STACK.md\" and the \"Dockerfile\". Adapt my project so that this "
          f"\"Dockerfile\" builds and runs it; change a contract value only in the \"ARG\" lines of the "
          f"\"Dockerfile\". Explain each change. » "
          f"Then run « tutor stack {manifest.get('name')} --check » again.")
    return 1


# ---------- maintainer self-test ----------

def selftest() -> int:
    bad = 0
    for name, (folder, m) in stacks().items():
        values = contract_of(m)
        for f in m.get("templated", []):
            out = render((folder / f).read_text(), m, "probe", values)
            left = sorted(set(re.findall(r"__[A-Z_]+__", out)))
            ok = not left
            print(f"{'OK  ' if ok else 'FAIL'} {name}: {f} fully rendered" + ("" if ok else f" — left: {left}"))
            bad += not ok
        args = dockerfile_args(folder / "Dockerfile")
        for key in m.get("contract", {}):
            ok = args.get(key) == f"__{key}__"
            print(f"{'OK  ' if ok else 'FAIL'} {name}: Dockerfile ARG {key} comes from the contract")
            bad += not ok
    return 1 if bad else 0


# ---------- main ----------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("stack", nargs="?")
    ap.add_argument("--into", default=".", help="target folder (default: the current folder)")
    ap.add_argument("--name", help="app name (default: the target folder's name)")
    ap.add_argument("--adapt", action="store_true", help="existing project: copy only the deployment layer")
    ap.add_argument("--check", action="store_true", help="list the contract items not met yet")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="a contract value")
    ap.add_argument("--force", action="store_true", help="install even over existing application code")
    ap.add_argument("--selftest", action="store_true", help="check the starters (maintainer)")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    found = stacks()
    if not a.stack:
        print("Course stacks — in your project folder: tutor stack <name> (new project), "
              "tutor stack <name> --adapt (existing project)")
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
    overrides = {}
    for kv in a.set:
        key, sep, val = kv.partition("=")
        if not sep or key not in manifest.get("contract", {}):
            print(f"--set {kv}: expected KEY=VALUE with KEY in {', '.join(manifest.get('contract', {}))}",
                  file=sys.stderr)
            return 2
        overrides[key] = val
    values = contract_of(manifest, target, overrides)
    name = a.name or app_name(target)

    if a.check:
        return print_unmet(manifest, target, values)

    if a.adapt:
        if not existing_code(target):
            print(f"No application code here: start a new project with « tutor stack {a.stack} » instead.",
                  file=sys.stderr)
            return 2
        check_requirements(manifest)
        copied, kept = copy(src, manifest, target, name, values, manifest.get("deploy_layer", []))
        report(manifest, target, name, copied, kept)
        if "Dockerfile" in kept:
            print("Your Dockerfile was kept: compare it with the stack's (" + str(src / "Dockerfile") + "), or rename "
                  "yours and run this again.")
        print_unmet(manifest, target, values)
        print("Commit the new files once git status shows no secret (.env stays ignored).")
        return 0

    if not is_stack(target, manifest) and not a.force:  # re-running the same stack is fine
        code = existing_code(target)
        if code:
            shown = ", ".join(code[:6]) + (f" … (+{len(code) - 6})" if len(code) > 6 else "")
            print(f"Nothing copied: this folder already holds application code ({shown}).\n"
                  f"« tutor stack {a.stack} » starts a NEW project; on existing code it would mix two apps.\n"
                  f"Existing project: « tutor stack {a.stack} --adapt » copies only the deployment layer and lists "
                  f"what your code must change.", file=sys.stderr)
            return 2
    check_requirements(manifest)
    copied, kept = copy(src, manifest, target, name, values, None)
    report(manifest, target, name, copied, kept)
    cmds = manifest.get("commands", {})
    print("Next, in this folder: " + " && ".join(cmds[k] for k in ("install", "test") if k in cmds)
          + (f" — then {cmds['dev']} to try it" if "dev" in cmds else ""))
    print("Then ask your agent to read STACK.md, check git status, and commit the new files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
