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
    reasoning={"effort": "low", "summary": "concise"},
    input="What is Halo-halo?",
    max_output_tokens=500,
)
# # Conversation ID
# print(f"\n\n{response.id}")

# # Output tokens used
# print(f"\n\n{response.usage.output_tokens}")

# # Assistant response
# print(f"\n\nResponse 1: {response.output_text}")

# print("\n\n")

# for item in response.output:
#     if item.type == "reasoning":
#         if item.summary:
#             print(f"Reasoning Summary: {item.summary[0]}")
#         else:
#             print("No reasoning summary available")
#     if item.type == "message":
#         print(f"Assistant: {item.content[0].text}")

# response2 = client.responses.create(
#     model=model,
#     reasoning={"effort": "low", "summary": "concise"},
#     tools=[{"type": "web_search"}],
#     input="What is the weather in Tokyo?",
#     # max_output_tokens=500,
#     include=["web_search_call.action.sources"]
# )

# print(f"Input Tokens: {response2.usage.input_tokens}")
# print(f"Output Tokens: {response2.usage.output_tokens}")

# print(response2.output_text)

response = client.responses.create(
    model=model,
    reasoning={"effort": "low", "summary": "concise"},
    tools=[{"type": "web_search"}],
    input="What is the current stock price of Netflix?",
    # max_output_tokens=500,
    include=["web_search_call.action.sources"]
)

print(f"Input Tokens: {response.usage.input_tokens}")
print(f"Output Tokens: {response.usage.output_tokens}")

# Extract and print sources from web search calls
for item in response.output:
    if item.type == "web_search_call":
        print(item.action.sources)
        
print(response.output_text)
# for item in response2.output:
#     print(f"\n{item}")
    
# print(f"\n\n\nResponse 2 Weather: {response2.output_text}")
# response2 = client.responses.create(
#     model=model,
#     reasoning={"effort": "low", "summary": "concise"},
#     input="What is the ingredients?",
#     max_output_tokens=500,
#     previous_response_id=response_id
# )

# print(f"\n\nResponse 2: {response2.output_text}")