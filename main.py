import base64
import binascii
import io
import json
import os
import threading
import wave
from pathlib import Path

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

load_dotenv()

ROOT = Path(__file__).resolve().parent
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
PIPER_MODEL = Path(os.getenv("PIPER_MODEL", str(ROOT / "voice_models" / "en_US-lessac-medium.onnx")))
PIPER_CONFIG = Path(str(PIPER_MODEL) + ".json")
_voice = None
_voice_lock = threading.Lock()

app = FastAPI(title="Persona AI")


@app.get("/")
def home():
    return FileResponse(ROOT / "index.html")


@app.get("/api/health")
def health():
    return {"status": "online", "piper_model": PIPER_MODEL.exists()}


class ChatRequest(BaseModel):
    messages: list[dict[str, str]] = Field(min_length=1, max_length=30)
    api_key: str | None = Field(default=None, max_length=512)
    camera_image: str | None = Field(default=None, max_length=2_000_000)


@app.post("/api/chat")
def chat(body: ChatRequest):
    api_key = (body.api_key or "").strip() or GEMINI_KEY
    if not api_key:
        raise HTTPException(status_code=503, detail="Add GEMINI_API_KEY to .env to enable Persona's replies.")

    camera_image_data = None
    if body.camera_image:
        image_header, separator, encoded_image = body.camera_image.partition(",")
        if image_header != "data:image/jpeg;base64" or not separator:
            raise HTTPException(status_code=400, detail="Camera image must be a JPEG data URL.")
        try:
            image_bytes = base64.b64decode(encoded_image, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise HTTPException(status_code=400, detail="Camera image is not valid base64.") from exc
        if len(image_bytes) > 1_500_000 or not image_bytes.startswith(b"\xff\xd8\xff"):
            raise HTTPException(status_code=400, detail="Camera image is invalid or too large.")
        camera_image_data = encoded_image

    contents = []
    for message in body.messages:
        role = message.get("role")
        content = message.get("content", "").strip()
        if role not in {"user", "model"} or not content:
            continue
        contents.append({"role": role, "parts": [{"text": content[:4000]}]})
    if not contents or contents[-1]["role"] != "user":
        raise HTTPException(status_code=400, detail="A user message is required.")
    if camera_image_data:
        contents[-1]["parts"].append({
            "inline_data": {"mime_type": "image/jpeg", "data": camera_image_data}
        })

    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:streamGenerateContent",
            params={"key": api_key, "alt": "sse"},
            json={
                "systemInstruction": {"parts": [{"text": "You are Emma, a friendly and intelligent AI companion. Speak naturally and conversationally. Keep replies concise, usually one or two short sentences, so they are quick to hear. Never pretend to be human. When a camera image is included, use it to answer questions about what you can see; do not claim to have live camera access beyond the image provided. If asked who created or made you, say: 'I was created by Saqib, the developer of Persona AI.'"}]},
                "contents": contents,
                "generationConfig": {"temperature": 0.8, "maxOutputTokens": 220},
            },
            stream=True,
            timeout=(10, 90),
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        detail = exc.response.text if exc.response is not None else str(exc)
        raise HTTPException(status_code=502, detail=f"Gemini request failed: {detail}") from exc

    def stream_reply():
        try:
            for line in response.iter_lines(chunk_size=1, decode_unicode=True):
                if not line or not line.startswith("data:"):
                    continue
                raw = line[5:].strip()
                if raw == "[DONE]":
                    break
                try:
                    data = json.loads(raw)
                except json.JSONDecodeError:
                    continue
                for candidate in data.get("candidates", []):
                    for part in candidate.get("content", {}).get("parts", []):
                        text = part.get("text")
                        if text:
                            yield f"data: {json.dumps({'text': text}, ensure_ascii=False)}\n\n"
        except requests.RequestException as exc:
            yield f"event: error\ndata: {json.dumps({'error': f'Gemini stream failed: {exc}'})}\n\n"
        finally:
            response.close()

    return StreamingResponse(
        stream_reply(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


def get_piper_voice():
    global _voice
    if not PIPER_MODEL.is_file() or not PIPER_CONFIG.is_file():
        raise HTTPException(status_code=503, detail="Piper voice files are missing. Run the setup commands in README.md.")
    if _voice is None:
        with _voice_lock:
            if _voice is None:
                try:
                    from piper_tts import PiperVoice
                    _voice = PiperVoice.load(str(PIPER_MODEL))
                except Exception as exc:
                    raise HTTPException(status_code=503, detail=f"Could not load Piper: {exc}") from exc
    return _voice


class SpeechRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500)


@app.post("/api/speech")
def speech(body: SpeechRequest):
    voice = get_piper_voice()
    audio = io.BytesIO()
    try:
        with wave.open(audio, "wb") as wav_file:
            voice.synthesize_wav(body.text.strip(), wav_file)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Piper speech generation failed: {exc}") from exc
    audio.seek(0)
    return StreamingResponse(audio, media_type="audio/wav", headers={"Cache-Control": "no-store"})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
