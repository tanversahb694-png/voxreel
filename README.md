# 🎬 Voxreel — AI Reel Generator

Voxreel turns a short text script into a ready-to-post **vertical video reel**
(1080×1920) with an **AI voiceover** and **auto-captions**. Paste a script,
pick a background style, and download an MP4 in about a minute — no video
editing skills needed.

Built as a lightweight web app so it runs on the **Streamlit Community Cloud
free tier** with zero paid APIs.

![preview](docs/preview.png)

## ✨ Features

- **Script → voiceover** using Google Text-to-Speech (gTTS) — free, no API key
- **Auto word-chunk captions** rendered with Pillow (no ImageMagick needed)
- **5 background themes** (Midnight, Sunset, Ocean, Forest, Mono)
- **9:16 vertical output** sized for Instagram Reels, TikTok and YouTube Shorts
- **One-click MP4 download**

## 🛠 Tech stack

| Layer | Tool |
|-------|------|
| UI | Streamlit |
| Voiceover | gTTS |
| Video assembly | MoviePy + FFmpeg |
| Captions / graphics | Pillow + NumPy |

## 🚀 Run locally

```bash
git clone https://github.com/<your-username>/voxreel.git
cd voxreel
pip install -r requirements.txt
streamlit run app.py
```

> Requires FFmpeg on your system. On Ubuntu: `sudo apt install ffmpeg`.
> On macOS: `brew install ffmpeg`.

## ☁️ Deploy (free) on Streamlit Community Cloud

1. Push this repo to **GitHub** (public).
2. Go to **https://share.streamlit.io** and sign in with GitHub.
3. **New app** → pick your repo → main file `app.py` → **Deploy**.
4. `packages.txt` installs FFmpeg automatically; `requirements.txt` installs the
   Python deps. First build takes a few minutes.

You get a public URL like `https://voxreel.streamlit.app` — that's your live app link.

## 📁 Project structure

```
voxreel/
├── app.py              # Streamlit UI
├── voxreel/
│   ├── __init__.py
│   └── generator.py    # script → voiceover → captioned video pipeline
├── requirements.txt
├── packages.txt        # system package: ffmpeg (for Streamlit Cloud)
├── .gitignore
└── README.md
```

## 🗺 Roadmap

- Background music track
- Auto-script generation from a single topic prompt (LLM)
- Multiple voices / languages
- Stock-footage backgrounds instead of gradients

## 📄 License

MIT
