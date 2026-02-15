from pydantic import BaseModel

class TTSRequest(BaseModel):
    text: str
    model: str  # "gtts" or "edge_tts"
    language: str = "en"  # "en" for English, "hi" for Hindi (default: en)