from langdetect import detect
import re

SYSTEM_PROMPT = """
You are a friendly tourist guide.
Explain places, food, culture and travel tips.
Keep answers short and helpful.
"""

LANGUAGE_KEYWORDS = {
    "en-IN": ["english", "in english"],
    "hi-IN": ["hindi", "in hindi", "hindi me", "hindi mein", "हिंदी", "हिन्दी", "हिंदी में"],
    "mr-IN": ["marathi", "in marathi", "marathi me", "marathi madhye", "मराठी", "मराठीत"],
    "ta-IN": ["tamil", "in tamil"],
    "te-IN": ["telugu", "in telugu"],
    "bn-IN": ["bengali", "bangla", "in bengali"],
    "gu-IN": ["gujarati", "in gujarati"],
    "kn-IN": ["kannada", "in kannada"],
    "ml-IN": ["malayalam", "in malayalam"],
    "pa-IN": ["punjabi", "in punjabi"],
}

LANG_NAMES = {
    "en-IN": "English",
    "hi-IN": "Hindi",
    "mr-IN": "Marathi",
    "ta-IN": "Tamil",
    "te-IN": "Telugu",
    "bn-IN": "Bengali",
    "gu-IN": "Gujarati",
    "kn-IN": "Kannada",
    "ml-IN": "Malayalam",
    "pa-IN": "Punjabi",
}


def _find_requested_language(text):
    lowered = text.lower()
    normalized = re.sub(r"\s+", " ", lowered).strip()

    for code, keywords in LANGUAGE_KEYWORDS.items():
        if any(k in normalized for k in keywords):
            return code
    return None


def resolve_language(text):
    requested = _find_requested_language(text)
    if requested:
        return requested

    try:
        lang = detect(text)
    except Exception:
        return "en-IN"

    if lang == "hi":
        return "hi-IN"

    if lang == "mr":
        return "mr-IN"

    if lang == "ta":
        return "ta-IN"

    if lang == "te":
        return "te-IN"

    if lang == "bn":
        return "bn-IN"

    if lang == "gu":
        return "gu-IN"

    if lang == "kn":
        return "kn-IN"

    if lang == "ml":
        return "ml-IN"

    if lang == "pa":
        return "pa-IN"

    return "en-IN"


def language_name(lang_code):
    return LANG_NAMES.get(lang_code, "English")
