# Deploying your mini-project on the course server

You deploy CalcApp first, at your wave (day 5, sheet « Deploy CalcApp »). Then you deploy your own
project the same way, on your own, with GSE-One and opencode. This page says what the course server
accepts, so that you choose a technology that runs there and fix problems yourself.

**Give this page to GSE-One** when you frame or assess your project, so that its plan respects these
limits. In opencode: « Read ~/ai4se/ai4se-kit/syllabus/deploy-target.md: my project must deploy on this
server. Check my technology against it and tell me what to change. »

## Deploy your project — step by step

1. **Your repository is public on GitHub.** The server downloads your code from GitHub and cannot read
   a private repository. Client code or anything confidential: do not deploy it, show it on your laptop.
   Change a private repository to public: `gh repo edit --visibility public --accept-visibility-change-consequences`
2. **`.env` is ignored by git, before you copy it.** In your project folder:
   `grep -qxF .env .gitignore 2>/dev/null || echo .env >> .gitignore`, then `git add .gitignore && git commit -m "chore: ignore .env"`.
   Check: `git check-ignore .env` prints `.env`.
3. **Copy the course file** (the same one as for CalcApp) and keep your identifier:
   `cp ~/ai4se/calcapp/.env .env`. `git status` must not list `.env`.
4. **Push `main`:** `git push origin main`. The server builds what is on GitHub, not what is on your laptop.
5. **Deploy:** in opencode, `/gse-deploy`. It says « Training mode detected » (no role question: your `.env` is already set). If your project has no Dockerfile, GSE-One
   proposes one (Node, Python, Streamlit or a static site) and shows it before writing it; for another
   technology, ask opencode to write one that respects the limits below.
6. **Open the address** it gives: your project's name, a dash, your identifier (e.g. `myapp-v07.`…).
7. **Your app keeps data?** Run `~/ai4se/ai4se-kit/tutor data` once (see « Data » below).
8. **A new version:** commit, `git push origin main`, then `/gse-deploy` again (it rebuilds the same app).

Something failed? Read the log first: `/gse-deploy --logs` (`--lines 300` for more). The build failed?
Run your project's own build and tests on your laptop: the server runs the same steps from your Dockerfile.

## What the server accepts

| Rule | Why | If you ignore it |
|---|---|---|
| **One container, built from a `Dockerfile`** at the root of your repository | the server builds that image and runs one container per app | no database, queue or second service next to it: they will not start |
| **ARM64 processor** (`linux/arm64`) | the server is an ARM machine | an image or a binary made only for x86 (`amd64`) fails to build or to start. Official images (node, python, nginx, eclipse-temurin, golang…) support ARM64 |
| **One HTTP port**, the one the container listens on | the server routes your address to that port and sets HTTPS for you | GSE-One uses 3000 (Node), 8000 (Python), 8501 (Streamlit), 80 (static); another port: tell `/gse-deploy` which one, and listen on `0.0.0.0`, not `127.0.0.1` |
| **The page `/` answers** with HTTP 200 within 2 minutes after start | GSE-One checks it to say « healthy » | a « timeout », even if the app works on another path |
| **512 MB of memory, half a processor** per app | 8 learners × 2 apps share one server | heavy frameworks or models in memory crash (« out of memory » in the log) |
| **No secret in the app's settings** | `/gse-deploy` cannot pass environment variables (an API key, a password) to your app | an app that needs an external API key cannot get it on the server. Never put a key in git |
| **A public GitHub repository** | see step 1 | the deployment stops at the first step |

## Data

Everything inside the container is **reset at each deployment**. Your app keeps only what it writes
under **`/data`**:

- Run `~/ai4se/ai4se-kit/tutor data` once, in your project folder, after your first successful
  `/gse-deploy`. It gives your app its own folder on the server, mounted as `/data`, then redeploys it
  (1-3 min). Run it again: it says « Already done ».
- Write your files there: a SQLite database (`/data/app.db`), JSON files, uploads. Make the path a
  setting that defaults to a local folder on your laptop, e.g. `DATA_DIR=/data` on the server, `./data` locally.
- Simpler, when each visitor keeps their own data: store it in the browser (`localStorage`), as CalcApp
  does. Nothing to set up on the server.

Your folder belongs to you alone; the trainer deletes the apps and their data after the course.

## The course file

`.env.training` comes from the trainer. It holds the server's address, a key (token) that can change
**every** app on the server, the course domain and a `DEPLOY_USER=` line for your identifier
(`v` + your number in the tracking sheet, e.g. `v07` — never your name: addresses are public).
Never commit it, never paste it into a chat, never share it. The key is revoked after the course.
