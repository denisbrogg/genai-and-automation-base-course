from openai import OpenAI
import json
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

tools = [
    {
        "type": "function",
        "name": "get_weather",
        "strict": True,
        "description": "Get today's weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city to get the weather for.",
                },
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    },
]


def get_weather(city):
    return f"6.9 degrees in {city} today."


input_list = []
instructions = "Use get_weather only when the user asks about the weather."

print("Chat started. Ask about weather or anything else. Type 'exit' to quit.")

while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() in {"exit", "quit"}:
        break

    input_list.append({"role": "user", "content": user_input})
    response = client.responses.create(
        model="gpt-6-luna",
        instructions=instructions,
        tools=tools,
        input=input_list,
    )
    input_list += response.output

    function_calls = [
        item for item in response.output if item.type == "function_call"
    ]

    if function_calls:
        for item in function_calls:
            if item.name != "get_weather":
                raise RuntimeError(f"Unexpected function call: {item.name}")

            print(f"[Tool called: {item.name}]")
            city = json.loads(item.arguments)["city"]
            weather = get_weather(city)
            input_list.append(
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": weather,
                }
            )

        response = client.responses.create(
            model="gpt-6-luna",
            instructions="Answer using the weather information returned by the tool. Do not call tools again.",
            tools=tools,
            input=input_list,
        )
        input_list += response.output
        print(f"Assistant: {response.output_text}")
    else:
        print("[No tool call]")
        print(f"Assistant: {response.output_text}")
