from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


client = OpenAI(api_key=api_key)

stream = client.responses.create(
    model="gpt-6-luna",
    service_tier="default",
    input=[
        {
            "role": "developer",
            "content": [{"type": "input_text", "text": "You are a helpful assistant"}],
        },
        {
            "role": "user",
            "content": [{"type": "input_text", "text": "Hello how are you"}],
        },
    ],
    text={"format": {"type": "text"}, "verbosity": "medium"},
    reasoning={"effort": "medium", "mode": "standard", "summary": "auto"},
    tools=[],
    stream=True,
    store=True,
    include=["reasoning.encrypted_content", "web_search_call.action.sources"],
)

for event in stream:
    if event.type in ("response.output_text.delta", "response.refusal.delta"):
        print(event.delta, end="", flush=True)
    elif event.type == "error":
        raise RuntimeError(event.message)
    elif event.type == "response.failed":
        raise RuntimeError(event.response.error)
