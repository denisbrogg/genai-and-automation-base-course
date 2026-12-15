from openai import OpenAI
from openai.types import Decision
from openai.types.decision_create_params import Question
import os
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


class OpenAILLM:
    def __init__(self, model_name: str, instructions: str, tools: list[callable] = []):
        self.model_name = model_name
        self.instructions = instructions
        self.client = OpenAI(api_key=api_key)
        self.tools = tools

    def response(self, prompt: str) -> str:
        return self.client.responses.create(
            model=self.model_name,
            service_tier="default",
            input=[
                {
                    "role": "developer",
                    "content": [{"type": "input_text", "text": self.instructions}],
                },
                {
                    "role": "user",
                    "content": [{"type": "input_text", "text": prompt}],
                },
            ],
            text={"format": {"type": "text"}, "verbosity": "medium"},
            reasoning={"effort": "medium", "mode": "standard", "summary": "auto"},
            tools=self.tools,
            stream=False,
            store=True,
        )

    def structured_response(self, prompt: str, output_format: type) -> BaseModel:

        if not isinstance(output_format, type) or not issubclass(
            output_format, BaseModel
        ):
            raise ValueError("output_format must be a subclass of pydantic.BaseModel")

        response = self.client.responses.parse(
            model=self.model_name,
            input=[
                {
                    "role": "system",
                    "content": self.instructions,
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            text_format=output_format,
        )

        classification = response.output_parsed

        return classification


class OpenAIDM:
    def __init__(self, model_name: str, questions: list[Question]):
        self.model_name = model_name
        self.questions = questions
        self.client = OpenAI(api_key=api_key)

    def response(self, prompt: str) -> Decision:
        return self.client.decisions.create(
            model=self.model_name,
            input=prompt,
            questions=self.questions,
        )
