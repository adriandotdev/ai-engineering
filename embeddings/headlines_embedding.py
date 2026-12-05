import os
from openai import OpenAI
from dotenv import load_dotenv
from sklearn.manifold import TSNE
import numpy as np
import matplotlib.pyplot as plt

load_dotenv()

api_key = os.getenv("API_KEY")

client = OpenAI(api_key=api_key)


articles = [
    {"headline": "Central Bank Holds Interest Rates Steady Amid Inflation Concerns", "category": "Business"},
    {"headline": "Tech Giant Unveils New AI-Powered Search Assistant", "category": "Technology"},
    {"headline": "Local Team Clinches Championship With Last-Minute Goal", "category": "Sports"},
    {"headline": "Scientists Discover New Species of Deep-Sea Fish", "category": "Science"},
    {"headline": "City Council Approves Plan for Downtown Transit Expansion", "category": "Politics"},
    {"headline": "Electric Vehicle Sales Surge to Record High This Quarter", "category": "Business"},
    {"headline": "Health Officials Urge Residents to Get Seasonal Flu Shots", "category": "Health"},
    {"headline": "Film Festival Opens With Premiere of Acclaimed Documentary", "category": "Entertainment"},
    {"headline": "Startup Raises $50 Million to Expand Renewable Energy Storage", "category": "Technology"},
    {"headline": "Heavy Rains Cause Flooding Across Coastal Towns", "category": "World"},
]

headline_text = [article['headline'] for article in articles]

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=headline_text
)

response_dict = response.model_dump()

for i, article in enumerate(articles):
    article['embedding'] = response_dict['data'][i]['embedding']
    
embeddings = [article['embedding'] for article in articles]

tsne = TSNE(n_components=2, perplexity=5, random_state=42)
embeddings_2d = tsne.fit_transform(np.array(embeddings))

plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1])

categories = [article['category'] for article in articles]
for i, category in enumerate(categories):
    plt.annotate(category, (embeddings_2d[i, 0], embeddings_2d[i, 1]))

print(response.usage.total_tokens)
plt.show()