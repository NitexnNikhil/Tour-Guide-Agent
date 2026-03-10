import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/v1/chat/completions"


def ask_sarvam(messages):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "sarvam-m",
        "messages": messages,
        "temperature": 0.7
    }

    response = requests.post(URL, headers=headers, json=payload)

    return response.json()["choices"][0]["message"]["content"]