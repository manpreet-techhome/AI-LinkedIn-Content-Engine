import pandas as pd
import chromadb

client = chromadb.PersistentClient(path="db")

collection = client.get_or_create_collection(
    name="nikit_posts"
)

df = pd.read_csv("data/posts.csv")

for idx, row in df.iterrows():

    collection.add(
        ids=[str(idx)],
        documents=[str(row["post"])]
    )

print("Database Created Successfully")
print("Total Posts:", len(df))