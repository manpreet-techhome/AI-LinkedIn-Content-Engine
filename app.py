import streamlit as st
import chromadb
from openai import OpenAI
from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

client_llm = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

client_db = chromadb.PersistentClient(path="db")

collection = client_db.get_collection(
    "nikit_posts"
)

st.set_page_config(
    page_title="NB Media AI LinkedIn Agent",
    page_icon="",
    layout="wide"
)

st.title(" NB Media AI LinkedIn Agent")

st.write(
    "Generate LinkedIn posts in Nikit Bassi's writing style using RAG + OpenRouter + Tavily"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Posts Trained",
        collection.count()
    )

with col2:
    st.metric(
        "Vector DB",
        "ChromaDB"
    )

with col3:
    st.metric(
        "Agents",
        "4"
    )

topic = st.text_input(
    "Enter Topic",
    placeholder="Example: AI replacing customer support"
)

use_research = st.checkbox(
    "Use Live Research",
    value=True
)

if st.button("Generate Post"):

    if not topic:
        st.warning("Please enter a topic.")
        st.stop()

    try:

        with st.spinner("Retrieving examples..."):

            results = collection.query(
                query_texts=[topic],
                n_results=5
            )

            examples = "\n\n".join(
                results["documents"][0]
            )

        with open(
            "data/style_report.txt",
            "r",
            encoding="utf-8"
        ) as f:
            style_report = f.read()

        research_text = ""

        if use_research:

            with st.spinner("Running live research..."):

                research = tavily.search(
                    query=topic,
                    max_results=3
                )

                st.subheader("Live Research")

                for item in research["results"]:

                    st.markdown(
                        f"### {item['title']}"
                    )

                    st.write(
                        item["content"]
                    )

                    research_text += (
                        item["title"]
                        + "\n"
                        + item["content"]
                        + "\n\n"
                    )

        prompt = f"""
You are Nikit Bassi.

Study the style analysis and examples internally.

STYLE ANALYSIS:

{style_report}

WRITING EXAMPLES:

{examples}

LATEST RESEARCH:

{research_text}

Write a completely original LinkedIn post about:

TOPIC: {topic}

Requirements:

- Strong hook
- Nikit Bassi style
- Short paragraphs
- Actionable insights
- Storytelling style
- End with an engaging question
- Include hashtags

Output exactly in this format:

LINKEDIN_POST:

IMAGE_IDEA:

CAROUSEL_IDEA:
"""

        with st.spinner("Generating LinkedIn Post..."):

            response = client_llm.chat.completions.create(
                model="deepseek/deepseek-chat-v3-0324",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            generated_post = response.choices[0].message.content

        with st.expander(" Style Analysis"):
            st.write(style_report)

        st.success("Post Generated Successfully!")

        st.subheader("Generated LinkedIn Content")

        st.text_area(
            "",
            generated_post,
            height=700
        )

        with st.expander(" Retrieved Nikit Examples"):

            for i, doc in enumerate(
                results["documents"][0],
                start=1
            ):

                st.markdown(
                    f"### Example {i}"
                )

                st.write(doc)

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )