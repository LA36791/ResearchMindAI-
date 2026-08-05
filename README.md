<<<<<<< HEAD
\# ResearchMindAI 🚀

\## Citation-Grounded AI Research Agent



ResearchMindAI is an AI-powered research assistant that answers questions from provided research papers and documents using Retrieval-Augmented Generation (RAG).



The agent retrieves relevant passages from source documents, generates an answer using an LLM, and provides citations pointing back to the original documents.



\---



\# Problem Statement



Researchers spend significant time reading multiple papers to extract information.



This project automates research assistance by allowing users to ask questions and receive evidence-backed answers.



\---



\# Agent Objective



My agent takes:



\- A research question

\- A collection of PDF documents



and produces:



\- AI-generated explanation

\- Important points

\- Source citations

\- Evidence passages



\---



\# Architecture
Research PDFs

|

↓

PDF Parser

|

↓

Text Chunking

|

↓

Embedding Model

|

↓

Vector Database

|

↓

Similarity Search

|

↓

Relevant Context

|

↓

LLM Generation

|

↓

Answer + Citations





\---



\# Features



✅ PDF document understanding  

✅ Retrieval-Augmented Generation (RAG)  

✅ Semantic similarity search  

✅ Citation-based answers  

✅ FastAPI backend  

✅ Streamlit interface  

✅ Source-grounded responses  



\---



\# Technology Stack



\## Backend

\- Python

\- FastAPI

\- Pydantic



\## AI / NLP

\- Sentence Transformers

\- Embeddings

\- Vector Search

\- LLM Generation



\## Frontend

\- Streamlit



\## Storage

\- Vector Database



\---



\# Project Structure





ResearchMindAI



├── backend

│ ├── parser.py

│ ├── embeddings.py

│ ├── rag.py

│ ├── llm.py

│ └── main.py



├── frontend

│ └── streamlit\_app.py



├── data

│ └── sources



├── vectorstore



├── requirements.txt



└── main.py





\---



\# Installation



Clone repository:





git clone <repository-url>





Create environment:





python -m venv .venv





Activate:



Windows:





.venv\\Scripts\\activate





Install dependencies:





pip install -r requirements.txt





\---



\# Running the Application



\## Start Backend





uvicorn backend.main:app --reload





Backend:





http://127.0.0.1:8000





\---



\## Start Frontend





streamlit run frontend/streamlit\_app.py





\---



\# Example Question





What is Transformer architecture?





\---



\# Example Output



The system provides:



1\. Explanation of Transformer architecture



2\. Important concepts:

\- Self attention

\- Encoder decoder architecture

\- Multi-head attention



3\. Citations:





Source: llms.pdf

Page: 3





\---



\# Citation Approach



The system follows a grounded generation approach:



1\. Retrieve relevant document chunks

2\. Provide only retrieved context to the LLM

3\. Generate answers based on available evidence

4\. Attach source references



This reduces hallucination risk.



\---



\# Design Decisions



\## Why embeddings?



Keyword search cannot understand semantic meaning.



Embeddings allow finding conceptually similar passages.



\## Why vector search?



Research papers contain large amounts of text.

Vector search enables efficient retrieval.



\## Why RAG?



RAG combines:

\- Document retrieval

\- Language generation



to provide accurate domain-specific answers.



\---



\# Limitations



\- Citation is currently chunk-level

\- Performance depends on document quality

\- Large document collections require optimization



\---



\# Future Improvements



\- Web research capability

\- Better reranking models

\- Multi-agent research workflow

\- Automated evaluation metrics

\- Sentence-level citation highlighting



\---



\# Author



LA36791



Built for Rooman AI Challenge







=======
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
>>>>>>> fc8257723a8264e5f23de6d5985c4ad484a797a0
