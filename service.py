# app/voice/service.py
from elevenlabs import ElevenLabs
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize ElevenLabs for Text-to-Speech
eleven_client = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY", "your-key-here")
)

def text_to_speech(text: str, language: str = "en") -> bytes:
    """
    Convert text to audio.
    Uses different voices for different languages.
    """
    # Map language to voice ID
    voice_map = {
        "en": "Rachel",  # English
        "hi": "Preethi", # Hindi
        "ta": "Arvind"   # Tamil
    }
    
    voice_id = voice_map.get(language, "Rachel")
    
    try:
        # Generate audio
        audio = eleven_client.text_to_speech(
            text=text,
            voice=voice_id,
            model="eleven_multilingual_v2"
        )
        return audio
    except Exception as e:
        print(f"TTS Error: {e}")
        return b""  # Return empty bytes on failure

def save_audio_to_file(audio_bytes: bytes, filename: str):
    """Save audio bytes to file for streaming."""
    with open(filename, "wb") as f:
        f.write(audio_bytes)