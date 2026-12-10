#!/usr/bin/env python3
"""tutor invite — let your trainer advise you on GitHub (once per project).

Run it in your project folder:

    ~/ai4se/ai4se-kit/tutor invite

It does exactly what the slide « Check Your Project » shows, and can be run again safely:
creates the label gse-advisor (gh label create --force), then invites the trainer as a
collaborator (gh api -X PUT …/collaborators/<trainer>). /gse-plan shows only the issues labelled
gse-advisor, and only a collaborator can label an issue. Changes nothing else; never prints a token.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_check import GH_MIN, GH_OLD_FIX_LINUX, GH_OLD_FIX_MAC, GITHUB_URL, LABEL, LABEL_COLOR, TRAINER, gh_version, run  # noqa: E402

NO_REPO = 'No GitHub repository yet: run "tutor check" and its fixes first.'


def die(msg: str) -> int:
    print(msg, file=sys.stderr)
    return 1


def main() -> int:
    if len(sys.argv) > 1:
        print("usage: tutor invite   (in your project folder, no argument)")
        return 0 if sys.argv[1] in ("-h", "--help") else 1
    here = Path.cwd()
    code, top = run(["git", "rev-parse", "--show-toplevel"], here)
    if code != 0 or not top:
        return die(NO_REPO)
    root = Path(top)
    code, url = run(["git", "remote", "get-url", "origin"], root)
    m = GITHUB_URL.search(url) if code == 0 else None
    if not m:
        return die(NO_REPO)
    owner, name = m.group(1), m.group(2)
    repo = f"{owner}/{name}"
    if owner.lower() == TRAINER.lower():
        print("You own it: nothing to do.")
        return 0
    v = gh_version(root)
    if v is None or v < GH_MIN:
        fix = GH_OLD_FIX_MAC if sys.platform == "darwin" else GH_OLD_FIX_LINUX
        return die(f"gh {GH_MIN[0]}.{GH_MIN[1]} or more is needed ({'not found' if v is None else f'this one is {v[0]}.{v[1]}'}): {fix}.")
    if run(["gh", "auth", "status"], root)[0] != 0:
        return die('gh is not signed in, or there is no network: run "gh auth status".')
    if run(["gh", "repo", "view", repo, "--json", "name"], root)[0] != 0:
        return die(NO_REPO)
    if run(["gh", "label", "create", LABEL, "--color", LABEL_COLOR, "--force", "-R", repo], root)[0] != 0:
        return die(f"Could not create the label {LABEL} on {repo}: raise your hand.")
    print(f"OK label {LABEL} on {repo}.")
    if run(["gh", "api", f"repos/{repo}/collaborators/{TRAINER}"], root)[0] == 0:
        print(f"OK trainer {TRAINER} is a collaborator.")
        return 0
    code, out = run(["gh", "api", f"repos/{repo}/invitations", "-q", ".[].invitee.login"], root)
    if code == 0 and TRAINER.lower() in (l.strip().lower() for l in out.splitlines()):
        print("Invitation already sent; your trainer accepts it.")
        return 0
    if run(["gh", "api", "-X", "PUT", f"repos/{repo}/collaborators/{TRAINER}"], root)[0] != 0:
        return die(f"Could not invite {TRAINER} on {repo}: raise your hand.")
    print(f"Invitation sent to {TRAINER} — your trainer receives an e-mail.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
