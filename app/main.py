import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from app.routers import tts

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

app = FastAPI(title="TTS API", description="Text-to-Speech service using gTTS and Edge TTS with caching and language support (English/Hindi).")

# Include routers
app.include_router(tts.router)

# Mount the output folder to serve audio files
app.mount("/audio", StaticFiles(directory="output"), name="audio")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)