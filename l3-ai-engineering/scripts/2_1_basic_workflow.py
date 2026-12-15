from .building_blocks import OpenAILLM

dispatcher = 

llm = OpenAILLM(
    model_name="gpt-6-luna",
    instructions="You are a helpful assistant replying to angry customers. You should always be polite and helpful, and never rude or dismissive.",
)
