"""
Voxreel — AI Reel Generator
Streamlit front-end. Type a script, pick a style, get a vertical reel
with AI voiceover and captions you can download.

Run locally:   streamlit run app.py
"""

import streamlit as st

from voxreel import ReelConfig, build_reel, THEMES

st.set_page_config(page_title="Voxreel — AI Reel Generator", page_icon="🎬", layout="centered")

# ---- Header ---------------------------------------------------------------
st.title("🎬 Voxreel")
st.caption("Turn a short script into a vertical video reel with an AI voiceover and captions.")

SAMPLE = (
    "Did you know honey never spoils? Archaeologists found pots of honey in "
    "ancient Egyptian tombs that are over three thousand years old and still edible. "
    "Honey's low moisture and high acidity stop bacteria from growing. Nature's "
    "forever food. Follow for more one minute facts."
)

# ---- Inputs ---------------------------------------------------------------
script = st.text_area(
    "Your script",
    value=SAMPLE,
    height=200,
    help="Write what the voiceover should say. 2–5 short sentences works best for a reel.",
)

col1, col2 = st.columns(2)
with col1:
    theme = st.selectbox("Background style", list(THEMES.keys()), index=0)
with col2:
    words_per_caption = st.slider("Words per caption", 2, 7, 4)

word_count = len(script.split())
st.write(f"**{word_count} words** · roughly **{word_count / 2.5:.0f}s** of voiceover")

# ---- Generate -------------------------------------------------------------
if st.button("✨ Generate reel", type="primary", use_container_width=True):
    if word_count < 5:
        st.error("Please write a longer script (at least a sentence or two).")
    else:
        config = ReelConfig(theme=theme, words_per_caption=words_per_caption)
        with st.spinner("Generating voiceover and building your reel… (this can take a minute)"):
            try:
                path = build_reel(script, config)
                st.success("Done! Preview below 👇")
                st.video(path)
                with open(path, "rb") as f:
                    st.download_button(
                        "⬇️ Download reel (MP4)",
                        data=f,
                        file_name="voxreel.mp4",
                        mime="video/mp4",
                        use_container_width=True,
                    )
            except Exception as e:  # pragma: no cover
                st.error(f"Something went wrong: {e}")

st.divider()
st.caption("Built with Streamlit · gTTS · MoviePy · Pillow")
