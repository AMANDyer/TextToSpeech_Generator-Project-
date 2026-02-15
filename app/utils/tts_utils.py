from gtts import gTTS
import edge_tts
import asyncio

async def generate_gtts(text: str, filename: str, language: str):
    tts = gTTS(text, lang=language)
    tts.save(filename)

async def generate_edge_tts(text: str, filename: str, language: str):
    # Map language to appropriate voice
    voice = "en-US-GuyNeural" if language == "en" else "hi-IN-MadhurNeural"  # Indian Hindi voice
    communicate = edge_tts.Communicate(text, voice=voice)
    await communicate.save(filename)