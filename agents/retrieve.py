import chromadb

client = chromadb.PersistentClient(path="db")

collection = client.get_collection("nikit_posts")

query = input("Enter Topic: ")

results = collection.query(
    query_texts=[query],
    n_results=5
)

print("\nRetrieved Examples:\n")

for doc in results["documents"][0]:
    print("-" * 50)
    print(doc)