from agent.recorder import record_audio
from agent.stt import speech_to_text
from agent.llm import ask_llm
from agent.tts import speak
from agent.prompts import SYSTEM_PROMPT, resolve_language, language_name

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

def main():

    while True:

        audio_file = record_audio()

        user_text = speech_to_text(audio_file)

        print("You:", user_text)

        lang = resolve_language(user_text)
        response_lang_name = language_name(lang)

        messages.append({
            "role": "user",
            "content": user_text
        })

        response = ask_llm(messages, response_language=response_lang_name)

        print("Guide:", response)

        speak(response, lang)

        messages.append({
            "role": "assistant",
            "content": response
        })


if __name__ == "__main__":
    main()
