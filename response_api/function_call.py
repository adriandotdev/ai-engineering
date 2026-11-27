import json
import os
from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()

api_key = os.getenv("API_KEY")
model = os.getenv("AI_MODEL")

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=api_key
)

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.frankfurter.dev/v1/latest?base={from_currency}&symbols={to_currency}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        rate = data['rates'].get(to_currency)

        if rate is None:
            return f"Could not find exchange rate for {from_currency} to {to_currency}"

        converted_amount = amount * rate
        return f"{amount} {from_currency} = {converted_amount:.2f} {to_currency} (Rate: {rate})"

    except requests.exceptions.RequestException as e:
        return f"Error converting currency: {str(e)}"
    
tools = [
    {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount from one currency to another using real-time exchange rates.",
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number", "description": "The amount of money to convert"},
                "from_currency": {"type": "string", "description": "The source currency code (e.g., 'USD', 'EUR')"},
                "to_currency": {"type": "string", "description": "The target currency code (e.g., 'USD', 'EUR')"}
            },
            "required": ["amount", "from_currency", "to_currency"],
            "additionalProperties": False
        }
    }
]

messages = [
    {
        "role": "user",
        "content": "How much is $100 in Philippine peso?"
    }
]

response = client.responses.create(
    model=model,
    input=messages,
    reasoning={"effort": "low", "summary": "concise"},
    tools=tools,
)

for item in response.output:
    if item.type == "function_call":
        if item.name == "convert_currency":
            currency_result = convert_currency(**json.loads(item.arguments))

            messages.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps({"convert_currency": currency_result})
            })

response = client.responses.create(
    model=model,
    instructions="Respond to the user input using the tool output.",
    tools=tools,
    input=messages,
    reasoning={"effort": "low", "summary": "concise"}
)

print(response.output_text)