# streamlit_app.py
import streamlit as st
import requests

# ────────────────────────────────────────────────
# Config – change port if you use something else
# ────────────────────────────────────────────────
API_URL = "http://localhost:8000/tts/"   # ← match your FastAPI port

st.title("Text to Speech – Hindi & English")
st.write("Using your FastAPI backend")

text = st.text_area("Enter text to speak", height=120,
                    value="नमस्ते! Hello from Jaipur.")

col1, col2 = st.columns(2)
model = col1.radio("Engine", ["gtts", "edge_tts"], index=0)
lang_display = col2.radio("Language", ["English (en)", "Hindi (hi)"], index=1)
language = "en" if "English" in lang_display else "hi"

if st.button("Generate & Play", type="primary"):
    if not text.strip():
        st.error("Please write something first!")
        st.stop()

    with st.spinner("Talking to backend..."):
        try:
            response = requests.post(API_URL, json={
                "text": text,
                "model": model,
                "language": language
            }, timeout=30)  # 30s timeout to avoid hanging forever

            if response.status_code == 200:
                data = response.json()
                audio_url = data.get("audio_url")

                if audio_url:
                    full_url = f"http://localhost:8000{audio_url}"  # adjust port if needed
                    st.success("Audio ready!")
                    st.audio(full_url, format="audio/mp3")
                    
                    # Optional download link
                    st.markdown(f"[Download MP3]({full_url})")
                else:
                    st.warning("No audio URL returned from backend")
            else:
                st.error(f"Backend error ({response.status_code}): {response.text}")
        except requests.exceptions.RequestException as e:
            st.error(f"Cannot reach backend: {str(e)}\nIs FastAPI running on port 8001?")