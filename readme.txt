# ⚖️ NyayaRAG: Forensic Legal Assistant
An end-to-end RAG pipeline built with **Django** and **Groq** to analyze Indian Supreme Court judgments using the NyayaRAG dataset.

## 🚀 Features
- **Semantic Search:** Uses `all-MiniLM-L6-v2` local embeddings to find relevant precedents.
- **Lightning Fast Inference:** Powered by **Groq (Llama 3.3-70B)** for near-instant legal analysis.
- **Forensic Focus:** Specifically designed to identify case facts, statutes, and predicted verdicts.

## 🛠️ Tech Stack
- **Framework:** Django 5.x
- **AI Orchestration:** LangChain
- **LLM:** Groq (Llama 3.3)
- **Embeddings:** HuggingFace (Local)
- **Database:** SQLite (Dev) / PostgreSQL (Prod-ready)

## 📦 Installation
1. Clone the repo: `git clone <your-repo-link>`
2. Install dependencies: `pip install -r requirements.txt`
3. Set your Groq API Key: `export GROQ_API_KEY='your_key_here'`
4. Run migrations: `python manage.py migrate`
5. Ingest data: `python manage.py ingest_nyaya`
6. Start: `python manage.py runserver`