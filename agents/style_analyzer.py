import chromadb

db = chromadb.PersistentClient(path="db")

collection = db.get_collection("nikit_posts")

results = collection.get()

posts = results["documents"]

analysis = """
STYLE ANALYSIS

1. Hooks:
- Strong controversial statements
- Surprising business insights
- Founder stories

2. Tone:
- Conversational
- Educational
- Direct

3. Structure:
- Hook
- Story
- Breakdown
- Takeaway
- CTA

4. CTA:
- Ends with a question

5. Formatting:
- Short paragraphs
- Bullet points
- Arrows (→, ▶️)

6. Topics:
- AI
- Automation
- Startups
- Business Systems
"""

with open(
    "data/style_report.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(analysis)

print("Style report generated successfully")