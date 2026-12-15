# Example of classifier for the dispatcher example
# https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=responses

import os
from typing import Literal
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


client = OpenAI(api_key=api_key)


class EmailClassification(BaseModel):
    decision: Literal["Spam", "Phishing", "Legit"]
    confidence: float = Field(ge=0, le=1)


response = client.responses.parse(
    model="gpt-6-luna",
    input=[
        {
            "role": "system",
            "content": "Classify this coming email, should I ignore it, report it as phishing or consider it legit?",
        },
        {
            "role": "user",
            "content": "WIN 100% FREE BTC IF YOU CLICK HERE",
        },
    ],
    text_format=EmailClassification,
)

classification = response.output_parsed

print(classification)
