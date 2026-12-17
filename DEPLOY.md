# Deployment guide — getting links 1 and 3

This gets you the two links that need *your* account: the **GitHub code link**
and the **live app link**. Follow in order.

## Part A — Put the code on GitHub (link 1)

1. Make a free account at https://github.com if you don't have one.
2. Click **New** → repository name `voxreel` → **Public** → **Create repository**.
3. Easiest upload (no commands): on the empty repo page click
   **uploading an existing file**, then drag in everything from this project
   folder (`app.py`, the `voxreel/` folder, `requirements.txt`, `packages.txt`,
   `README.md`, `.gitignore`, `docs/`) and click **Commit changes**.

   *Or* with Git installed:
   ```bash
   cd voxreel
   git init
   git add .
   git commit -m "Voxreel: AI reel generator"
   git branch -M main
   git remote add origin https://github.com/<your-username>/voxreel.git
   git push -u origin main
   ```
4. **Your link 1** is the repo URL: `https://github.com/<your-username>/voxreel`

## Part B — Deploy the live app (link 3)

1. Go to https://share.streamlit.io and **Sign in with GitHub**.
2. Click **Create app** → **Deploy a public app from GitHub**.
3. Fill in:
   - Repository: `<your-username>/voxreel`
   - Branch: `main`
   - Main file path: `app.py`
4. Click **Deploy**. First build takes a few minutes (it installs FFmpeg from
   `packages.txt` and the Python packages from `requirements.txt`).
5. When it's live you get a URL like `https://voxreel.streamlit.app`.
6. **Your link 3** is that URL. Open it, generate one reel to confirm it works,
   then submit the link.

## The other two links

- **Link 2 (PRD):** the Claude doc already created — open it, then **Share** to
  get a link, or export to PDF/Word and upload that.
- **Link 4 (Slides):** the pitch deck already created — open it, then **Share**
  for a link, or **Export** to PDF/PowerPoint.

## If deploy fails

- **Build error about moviepy/ffmpeg:** make sure `packages.txt` (containing
  `ffmpeg`) is in the repo root.
- **App loads but voiceover fails:** gTTS needs internet; Streamlit Cloud has
  it, so just retry. Keep scripts short on the free tier.
