#  NB Media AI LinkedIn Agent

## Overview

NB Media AI LinkedIn Agent is a multi-agent AI system that generates LinkedIn posts in Nikit Bassi's writing style using Retrieval-Augmented Generation (RAG), Style Analysis, and Live Research.

The system retrieves similar posts from a vector database, analyzes writing patterns, gathers real-time information, and generates new LinkedIn content with image and carousel suggestions.

---

## Features

* Automatic LinkedIn Post Scraping
* ChromaDB Vector Database
* Retrieval-Augmented Generation (RAG)
* Style Analysis Agent
* Live Research Agent (Tavily)
* LinkedIn Post Generation
* Image Idea Generation
* Carousel Idea Generation
* Streamlit User Interface

---

## Multi-Agent Architecture

User Topic

↓

Research Agent (Tavily)

↓

Retriever Agent (ChromaDB)

↓

Style Analyzer Agent

↓

Writer Agent (OpenRouter)

↓

Generated LinkedIn Post

↓

Image Idea + Carousel Idea

---

## Tech Stack

* Python
* Streamlit
* ChromaDB
* OpenRouter
* Tavily
* Apify
* OpenAI SDK

---

## Project Structure

NB_Media_Agent/

├── app.py

├── requirements.txt

├── README.md

├── .env.example

│

├── data/

│ ├── posts.csv

│ └── style_report.txt

│

├── db/

│

└── agents/

├── scraper.py

├── create_db.py

├── retrieve.py

├── researcher.py

├── style_analyzer.py

└── writer.py

---

## Setup

### Clone Repository

```bash
git clone <repository_url>
cd NB_Media_Agent
```

### Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_key
TAVILY_API_KEY=your_key
APIFY_TOKEN=your_key
```

### Run Application

```bash
streamlit run app.py
```

---
### SCreenshots
i already push screenshot in my repo


## Future Improvements

* LinkedIn Auto Publishing
* Content Scheduling
* Multi-Creator Style Training
* Analytics Dashboard
* Performance Tracking

---

## Author

Manpreet Singh
