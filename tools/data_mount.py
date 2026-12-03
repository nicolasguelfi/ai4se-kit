#!/usr/bin/env python3
"""tutor data — give your deployed app a durable /data folder on the course server.

Run it in your project folder, after a first successful /gse-deploy:

    ~/ai4se/ai4se-kit/tutor data            your only deployed app
    ~/ai4se/ai4se-kit/tutor data <name>     one app by name, when the project deployed several

It mounts the course server folder /srv/ai4se-data/<DEPLOY_USER> as /data in your app's
container, then redeploys the app (1-3 min). Files your app writes under /data survive every
redeploy; everything else in the container is reset at each deployment.

Reads .env (COOLIFY_URL, COOLIFY_API_TOKEN, DEPLOY_USER) and .gse/deploy.json from the current
folder. The token is never printed. Standard library only.
"""
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MOUNT = "/data"
HOST_ROOT = "/srv/ai4se-data"


def die(msg: str) -> None:
    print(f"tutor data: {msg}", file=sys.stderr)
    sys.exit(1)


def read_env(path: Path) -> dict:
    if not path.is_file():
        die("no .env here. Run this in your project folder, where /gse-deploy worked "
            "(copy the course file first: cp .env.training .env).")
    env = {}
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


class Api:
    def __init__(self, url: str, token: str):
        self.base = url.rstrip("/") + "/api/v1"
        self.token = token

    def call(self, method: str, path: str, body=None, query=None):
        url = self.base + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", f"Bearer {self.token}")
        req.add_header("Accept", "application/json")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            die(f"the course server refused {method} {path} ({e.code}): {detail}")
        except urllib.error.URLError as e:
            die(f"cannot reach the course server ({e.reason}). Check your network, then retry.")
        return json.loads(raw) if raw else {}


def pick_app(state: dict, user: str, name):
    apps = [a for a in state.get("applications", [])
            if (a.get("coolify") or {}).get("app_uuid")
            and a.get("deploy_user", user) == user]
    if name:
        apps = [a for a in apps if a.get("name") == name]
        if not apps:
            die(f"no deployed app named {name} in .gse/deploy.json.")
    if not apps:
        die("no deployed app in this project yet. Run /gse-deploy first (role Learner), then retry.")
    if len(apps) > 1:
        names = ", ".join(a.get("name", "?") for a in apps)
        die(f"this project deployed several apps ({names}): run  tutor data <name>")
    return apps[0]


def main(argv: list) -> None:
    if argv and argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return
    if len(argv) > 1:
        die("usage: tutor data  or  tutor data <app name>")
    name = argv[0] if argv else None

    env = read_env(Path(".env"))
    url, token, user = env.get("COOLIFY_URL"), env.get("COOLIFY_API_TOKEN"), env.get("DEPLOY_USER", "")
    if not url or not token:
        die(".env has no COOLIFY_URL or COOLIFY_API_TOKEN: copy the course file again (cp .env.training .env).")
    if not re.fullmatch(r"v\d{2}", user):
        die(f"DEPLOY_USER must be v + your two-digit number from the tracking sheet (e.g. v07), not '{user}'.")

    state_file = Path(".gse/deploy.json")
    if not state_file.is_file():
        die("no .gse/deploy.json here. Run /gse-deploy first (role Learner), then retry.")
    app = pick_app(json.loads(state_file.read_text(encoding="utf-8")), user, name)
    uuid = app["coolify"]["app_uuid"]
    host_dir = f"{HOST_ROOT}/{user}"

    api = Api(url, token)
    info = api.call("GET", f"/applications/{uuid}")
    fqdn = info.get("fqdn") or ""
    if f"-{user}." not in fqdn:
        die(f"app {app.get('name')} ({fqdn or 'no address'}) is not yours ({user}). Nothing changed.")

    storages = api.call("GET", f"/applications/{uuid}/storages")
    for s in (storages.get("file_storages") or []) + (storages.get("persistent_storages") or []):
        if s.get("mount_path") == MOUNT:
            if s.get("fs_path") == host_dir:
                print(f"Already done: {MOUNT} in {app.get('name')} is your folder {host_dir}. Nothing changed.")
                return
            die(f"{MOUNT} is already mounted from {s.get('fs_path') or s.get('name')}. "
                "Nothing changed: raise your hand.")

    api.call("POST", f"/applications/{uuid}/storages",
             {"type": "file", "is_directory": True, "fs_path": host_dir, "mount_path": MOUNT})
    api.call("POST", "/deploy", query={"uuid": uuid, "force": "true"})
    print(f"Done: {app.get('name')} now has {MOUNT} (on the server: {host_dir}).")
    print("It redeploys now (1-3 min); then open its address again.")
    print(f"Your app keeps only what it writes under {MOUNT}; everything else is reset at each deployment.")


if __name__ == "__main__":
    main(sys.argv[1:])
