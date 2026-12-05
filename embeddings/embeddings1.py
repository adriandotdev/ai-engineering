import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("API_KEY")

client = OpenAI(api_key=api_key)

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Sample embeddings"
)

response_dict = response.model_dump()

# print(response_dict)
print(response_dict['data'][0]['embedding'])