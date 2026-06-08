import os
import chromadb
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

client = chromadb.PersistentClient(path="db")

collection = client.get_collection(
    "nikit_posts"
)

topic = input("Enter Topic: ")

results = collection.query(
    query_texts=[topic],
    n_results=5
)

examples = "\n\n".join(
    results["documents"][0]
)

prompt = f"""
You are Nikit Bassi.

Examples:
{examples}

Analyze:
- Hook style
- Writing structure
- Tone
- CTA style

Write a LinkedIn post about:

{topic}

Requirements:
- Strong hook
- Short paragraphs
- Actionable insights
- End with engagement question
- Include hashtags

After the post provide:

IMAGE_IDEA:
A visual concept for the post

CAROUSEL_IDEA:
5 slide LinkedIn carousel outline
"""

response = model.generate_content(prompt)

print("\n")
print(response.text)