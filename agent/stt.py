import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/speech-to-text"


def speech_to_text(audio_file):

    headers = {
        "api-subscription-key": API_KEY
    }

    with open(audio_file, "rb") as f:
        files = {
            "file": ("input.wav", f, "audio/wav")
        }
        response = requests.post(URL, headers=headers, files=files)

    data = response.json()

    print("STT RESPONSE:", data)

    if response.status_code >= 400:
        raise Exception("STT Error: " + str(data))

    transcript = data.get("transcript") or data.get("text")
    if not transcript:
        raise Exception("STT Error: " + str(data))

    return transcript
