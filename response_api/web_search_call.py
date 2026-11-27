import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")
model = os.getenv("AI_MODEL")

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=api_key
)

response = client.responses.create(
    model=model,
    input="What is the weather in the Philippines today?",
    reasoning={"effort": "low", "summary": "concise"},
    tools=[{
        "type": "web_search",
    }],
    include=["web_search_call.action.sources"]
)

# usage for input tokens and output tokens
print(f"Input Token: {response.usage.input_tokens} - Output Token: {response.usage.output_tokens}")

# Response
print(f"Response: \n{response.output_text}")