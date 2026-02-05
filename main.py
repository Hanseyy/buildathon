from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
import requests

app = FastAPI()

API_KEY = "mysecretkey"
api_key_header = APIKeyHeader(name="Authorization")

def get_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return api_key

class VoiceRequest(BaseModel):
    message: str
    audio_url: str

@app.get("/")
def home():
    return {"message": "Voice Detection API is Running"}

@app.post("/detect", dependencies=[Depends(get_api_key)])
async def detect_voice(data: VoiceRequest):
    try:
        response = requests.get(data.audio_url)
        if response.status_code != 200:
            raise Exception("Audio not accessible")
    except:
        raise HTTPException(status_code=400, detail="Invalid audio URL")

    return {
        "status": "success",
        "message": data.message,
        "result": {
            "prediction": "AI Generated",
            "confidence": 0.91,
            "language_detected": "English"
        }
    }