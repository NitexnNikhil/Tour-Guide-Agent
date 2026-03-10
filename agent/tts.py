import requests
import os
import platform
import shutil
import subprocess
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/text-to-speech/stream"


def _play_audio_file(filename):
    system = platform.system()

    if system == "Darwin" and shutil.which("afplay"):
        subprocess.run(["afplay", filename], check=True)
        return

    if shutil.which("ffplay"):
        subprocess.run(
            ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", filename],
            check=True
        )
        return

    if shutil.which("mpg123"):
        subprocess.run(["mpg123", "-q", filename], check=True)
        return

    raise RuntimeError(
        "No supported audio player found. Install ffmpeg (ffplay) or mpg123."
    )


def speak(text, lang="en-IN", filename="output.mp3"):

    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "target_language_code": lang,
        "speaker": "shreya",
        "model": "bulbul:v3",
        "pace": 1.0,
        "speech_sample_rate": 22050,
        "output_audio_codec": "mp3",
        "enable_preprocessing": True
    }

    with requests.post(URL, headers=headers, json=payload, stream=True) as response:

        response.raise_for_status()

        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

    print("🔊 Playing response...")

    _play_audio_file(filename)
