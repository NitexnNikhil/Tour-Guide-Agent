import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/v1/chat/completions"


def _extract_text(data):
    choices = data.get("choices")
    if isinstance(choices, list) and choices:
        message = choices[0].get("message", {})
        content = message.get("content")
        if content:
            return content

    text = data.get("output_text") or data.get("text") or data.get("response")
    if isinstance(text, str) and text.strip():
        return text

    return None


def ask_llm(messages, response_language="English"):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    request_messages = [dict(m) for m in messages]
    lang_instruction = (
        f"\n\nResponse language rule: Respond in {response_language}. "
        "If the user asks for a specific language, follow that."
    )

    if request_messages and request_messages[0].get("role") == "system":
        base_content = request_messages[0].get("content", "")
        request_messages[0]["content"] = base_content + lang_instruction
    else:
        request_messages.insert(0, {
            "role": "system",
            "content": (
                "You are a helpful travel guide."
                + lang_instruction
            )
        })

    payload = {
        "model": "sarvam-m",
        "messages": request_messages
    }

    r = requests.post(URL, headers=headers, json=payload, timeout=45)
    try:
        data = r.json()
    except ValueError:
        raise Exception(f"LLM Non-JSON Response (HTTP {r.status_code}): {r.text}")

    if r.status_code >= 400:
        raise Exception(f"LLM HTTP {r.status_code}: {data}")

    content = _extract_text(data)
    if not content:
        raise Exception(f"LLM Unexpected Response: {data}")

    return content
