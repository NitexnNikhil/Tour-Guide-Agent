from agent.prompts import TOURIST_GUIDE_PROMPT
from agent.sarvam_client import ask_sarvam


class TouristGuideAgent:

    def __init__(self):
        self.history = [
            {"role": "system", "content": TOURIST_GUIDE_PROMPT}
        ]

    def chat(self, user_input):

        self.history.append(
            {"role": "user", "content": user_input}
        )

        response = ask_sarvam(self.history)

        self.history.append(
            {"role": "assistant", "content": response}
        )

        return response