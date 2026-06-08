from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

query = input("Research Topic: ")

results = client.search(
    query=query,
    max_results=5
)

for item in results["results"]:
    print("\n")
    print("TITLE:", item["title"])
    print("CONTENT:", item["content"])