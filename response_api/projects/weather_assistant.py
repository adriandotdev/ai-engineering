import os
from openai import OpenAI
from dotenv import load_dotenv
import requests 
from datetime import datetime
import json

load_dotenv()

api_key = os.getenv("API_KEY")
model = os.getenv("AI_MODEL")

client = OpenAI(api_key=api_key)

def get_current_weather(location):
    
    try:
        response = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": location, "count": 1}
        )
    
        response.raise_for_status()
        
        data = response.json()
        
        if "results" not in data:
            return f"Weather data could not retrieve for this location: {location}."
        
        location_data = data["results"][0]
        
        weather_response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": location_data["latitude"],
                "longitude": location_data["longitude"],
                "current": ",".join(["temperature_2m", "precipitation", "wind_speed_10m"]),
                "timezone": "auto",
            },
        )
        weather_response.raise_for_status()
       
        current = weather_response.json()["current"]
        
        return current
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather: {str(e)}"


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
    
# Function tool definition
tools = [
    {
        "type": "function",
        "name": "get_current_weather",
        "description": "Get the current weather based on the provided location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "Location name, e.g. Manila"}
            },
            "required": ["location"],
            "additionalProperties": False
        }
    },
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

INSTRUCTIONS = """You are a helpful assistant with weather and currency tools.
If a required tool parameter is missing or ambiguous (e.g. the target currency,
or which "peso" – PHP, MXN, ARS), do NOT guess and do NOT call the tool.
Ask the user one short clarifying question instead."""

query = ""

messages = []

while True:
     
    query = input("\n\nType your message here: ")
    
    if (query == "exit"):
        break
    
    messages.append({
        "role": "user",
        "content": query
    })
    
    response = client.responses.create(
        model=model,
        input=messages,
        instructions=INSTRUCTIONS,
        tools=tools
    )

    messages += response.output

    called_tool = False
    
    for item in response.output:
        if item.type == "function_call":
            called_tool = True
            if item.name == "get_current_weather":
                response = get_current_weather(**json.loads(item.arguments))
                
                messages.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": json.dumps({"current_weather": response})
                })
            if item.name == "convert_currency":
                response = convert_currency(**json.loads(item.arguments))
                
                messages.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": json.dumps({"convert_currency": response})
                })
       
    if called_tool:         
        response = client.responses.create(
            model=model,
            instructions="Respond to the given request of the user.",
            input=messages,
            tools=tools
        )

    print("\n\nAssistant Response")
    print(f"\nTotal tokens: {response.usage.total_tokens}")

    print(f"\nResponse: {response.output_text}")