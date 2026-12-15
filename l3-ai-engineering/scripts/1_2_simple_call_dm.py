from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI()
decision = client.decisions.create(
    model="gpt-6-luna",
    input="WIN 100% FREE BTC IF YOU CLICK HERE",
    questions=[
        {
            "type": "choice",
            "instructions": "Classify this coming email, should I ignore it, report it as phishing or consider it legit?",
            "choices": [{"value": "Spam"}, {"value": "Phishing"}, {"value": "Legit"}],
        }
    ],
)
print(decision.answers)
