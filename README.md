# ResearchMindAI-
An AI-powered Research Assistant using RAG, FastAPI, ChromaDB and Groq LLM with citation-based answers.
# 🧠 ResearchMindAI

An AI-powered Research Assistant that uses Retrieval-Augmented Generation (RAG) to answer research questions from academic papers with accurate citations, confidence scoring, and evidence analysis.

---

## 🚀 Features

- 📄 PDF Research Paper Processing
- 🔍 Semantic Search using ChromaDB
- 🤖 Groq Llama 3.3 70B Integration
- 📚 Citation-Based Answers
- 📈 Confidence Score
- 📊 Evidence Strength Analysis
- ⚡ FastAPI Backend
- 🎨 Streamlit Frontend
- ⏱ Response Time Monitoring
- ✅ Automated Tests using Pytest

---

## 🏗️ System Architecture

```
User
   │
   ▼
Streamlit Frontend
   │
   ▼
FastAPI Backend
   │
   ▼
Vector Search (ChromaDB)
   │
   ▼
Relevant Research Chunks
   │
   ▼
Groq Llama 3.3 70B
   │
   ▼
Research Answer
   │
   ├── Confidence Score
   ├── Evidence Strength
   ├── Citations
   └── Response Time
```

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers |
| LLM | Groq Llama 3.3 70B |
| Language | Python |
| Testing | Pytest |

---

## 📂 Project Structure

```text
ResearchMindAI/
│
├── backend/
├── frontend/
├── data/
├── chroma_db/
├── tests/
├── requirements.txt
├── README.md
└── .env
```

---

## ⚙ Installation

```bash
git clone <YOUR_GITHUB_REPO_URL>
cd ResearchMindAI
```

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create `.env`

```env
GROQ_API_KEY=YOUR_API_KEY
```

---

## ▶ Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger API:

```
http://127.0.0.1:8000/docs
```

---

## ▶ Run Frontend

```bash
streamlit run frontend/app.py
```

---

## 📌 API Endpoint

### POST /research

Example

```json
{
  "question": "What is Transformer Architecture?"
}
```

Returns

- AI Generated Answer
- Citations
- Confidence Score
- Evidence Strength
- Response Time
- Supporting Sources

---

## 🧪 Testing

```bash
pytest
```

---

## 🔮 Future Improvements

- Multi-document comparison
- Research paper summarization
- PDF upload from UI
- Research graph visualization
- Conversation memory
- Multi-agent workflow

---

## 👩‍💻 Author

Lavanya D

B.Tech CSE (AI & ML)

AI Research Agent Project

---

## ⭐ Project Highlights

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Citation-Based Responses
- FastAPI REST API
- Streamlit Interface
- Production-Ready Architecture
