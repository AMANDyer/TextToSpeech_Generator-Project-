import os
import uuid
import hashlib
from fastapi import APIRouter, HTTPException, Body, Depends
from fastapi.responses import FileResponse
import redis
from app.models import TTSRequest
from app.utils.tts_utils import generate_gtts, generate_edge_tts

router = APIRouter(prefix="/tts", tags=["TTS"])

# Redis connection (using Depends for dependency injection)
def get_redis():
    return redis.StrictRedis(host="localhost", port=6379, db=0, decode_responses=True)

@router.post("/")
async def text_to_speech(request: TTSRequest = Body(...), redis_client: redis.StrictRedis = Depends(get_redis)):
    text = request.text
    model = request.model.lower()
    language = request.language.lower()
    
    if model not in ["gtts", "edge_tts"]:
        raise HTTPException(status_code=400, detail="Invalid model. Choose 'gtts' or 'edge_tts'.")
    
    if language not in ["en", "hi"]:
        raise HTTPException(status_code=400, detail="Invalid language. Choose 'en' (English) or 'hi' (Hindi).")
    
    if not text:
        raise HTTPException(status_code=400, detail="Text is required.")
    
    # Generate cache key (include language)
    hash_object = hashlib.md5((text + model + language).encode())
    cache_key = hash_object.hexdigest()
    
    # Check cache
    cached_filename = redis_client.get(cache_key)
    if cached_filename:
        file_path = f"output/{cached_filename}"
        if os.path.exists(file_path):
            return {"message": "Audio served from cache", "audio_url": f"/audio/{cached_filename}"}
    
    # Generate unique filename
    unique_id = uuid.uuid4()
    filename = f"{unique_id}.mp3"
    file_path = f"output/{filename}"
    
    try:
        if model == "gtts":
            await generate_gtts(text, file_path, language)
        elif model == "edge_tts":
            await generate_edge_tts(text, file_path, language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating audio: {str(e)}")
    
    # Cache the filename
    redis_client.set(cache_key, filename)
    
    return {"message": "Audio generated", "audio_url": f"/audio/{filename}"}

@router.get("/{filename}")
async def serve_audio(filename: str):
    file_path = f"output/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, media_type="audio/mpeg", filename=filename)