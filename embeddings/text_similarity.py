import os
from openai import OpenAI
from dotenv import load_dotenv
from sklearn.manifold import TSNE
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import distance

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

def create_embeddings(texts):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    response_dict = response.model_dump()
    return [data['embedding'] for data in response_dict['data']]

headline_text = [article['headline'] for article in articles]

articles_response = client.embeddings.create(
    model="text-embedding-3-small",
    input=headline_text
)
response_dict = articles_response.model_dump()

for i, article in enumerate(articles):
    article['embedding'] = response_dict['data'][i]['embedding']
    

search_text = "technology"
search_embedding = create_embeddings(search_text)[0]

distances = []
for article in articles:
    dist = distance.cosine(search_embedding, article['embedding'])
    distances.append(dist)
    
min_dist_ind = np.argmin(distances)

print(articles[min_dist_ind]['headline'])