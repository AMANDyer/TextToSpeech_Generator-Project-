# Text-to-Speech Generator (English + Hindi)

A simple web application that converts text to speech using **gTTS** and **Microsoft Edge TTS** (with natural Indian Hindi voices).  
It includes:

- FastAPI backend (API + file saving + Redis caching)
- Streamlit frontend (nice user interface)
- Support for English (`en`) and Hindi (`hi`)
- UUID-named MP3 files saved in `./output/`
- Redis caching to avoid regenerating the same audio

## Features

- Two TTS engines: `gtts` (fast & reliable) and `edge_tts` (more natural voices)
- Language selection: English or Hindi (MadhurNeural voice for Hindi)
- Redis-based deduplication
- Swagger UI for API testing (`/docs`)
- Streamlit UI for easy text input and playback

## Requirements

- Python 3.10+
- Redis (via WSL2 on Windows)
- FFmpeg (required for edge-tts MP3 output)
- Windows 10/11 (tested in Jaipur setup 😄)

## Installation

1. Clone / extract the project

2. Create & activate virtual environment (recommended):

powershell
python -m venv env
.\env\Scripts\Activate.ps1

3.Install dependencies:
pip install -r requirements.txt

4. Install FFmpeg (one-time, required for edge-tts)   
5. Running Redis (via WSL2):
    One-time setup (do once)
   # In PowerShell (as Administrator)
    wsl --install
    Inside Ubuntu terminal:
        sudo apt update
        sudo apt install redis-server -y

6. Every time you want to start Redis (from PowerShell)
   wsl -d Ubuntu sudo service redis-server start
   wsl -d Ubuntu redis-cli ping
   # Should return: PONG


setup:
    Summary – Quick Start Sequence

1. Start Redis:PowerShell wsl -d Ubuntu sudo service redis-server start
                            wsl -d Ubuntu redis-cli ping   # → PONG

2. Start FastAPI backend:PowerShell uvicorn app.main:app --reload
3. Start Streamlit frontend (in another terminal):PowerShell streamlit run streamlit_app.py

4. Open http://localhost:8000 → enjoy!