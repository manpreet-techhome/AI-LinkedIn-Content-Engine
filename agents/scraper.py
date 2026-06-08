from apify_client import ApifyClient
from dotenv import load_dotenv
import pandas as pd
import os

load_dotenv()

client = ApifyClient(os.getenv("APIFY_TOKEN"))

run_input = {
    "targetUrls": [
        "https://www.linkedin.com/in/nikitbassi/"
    ],
    "maxPosts": 20
}

run = client.actor(
    "harvestapi/linkedin-profile-posts"
).call(run_input=run_input)

dataset_id = run.default_dataset_id

print("Dataset:", dataset_id)

items = list(
    client.dataset(dataset_id).iterate_items()
)

print("Items:", len(items))

posts = []

for item in items:

    text = (
        item.get("text")
        or item.get("content")
        or item.get("postText")
        or ""
    )

    if text:
        posts.append({
            "post": text
        })

df = pd.DataFrame(posts)

df.to_csv(
    "data/posts.csv",
    index=False
)

print("Saved posts.csv")