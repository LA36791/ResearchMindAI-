# 🧠 ResearchMindAI v5.0

## Autonomous AI Research Agent using RAG + Evidence Verification + Citations

ResearchMindAI is an AI-powered research assistant that answers research questions from academic documents using Retrieval-Augmented Generation (RAG).

The system retrieves relevant evidence from research papers, generates answers using an LLM, verifies supporting evidence, provides citations, and calculates reliability scores.

Built for the **Rooman AI Challenge – 24 Hour AI Agent Challenge**.

---

# 🚀 Features

✅ Retrieval-Augmented Generation (RAG)

✅ PDF Research Paper Understanding

✅ Semantic Search using ChromaDB

✅ Groq Llama 3.3 70B Integration

✅ Query Optimization Agent

✅ Evidence Retrieval

✅ Evidence Verification

✅ Automatic Citations

✅ Confidence Scoring

✅ Evidence Strength Analysis

✅ Multi-Agent Research Workflow

✅ FastAPI Backend

✅ Streamlit Frontend

✅ Swagger API Documentation

✅ Automated Pytest Testing

✅ PDF Research Report Export

---

# 🏗 System Architecture

```
                    User Question

                          ↓

              Query Intelligence Agent

                          ↓

                  PDF Document Parser

                          ↓

                  Text Chunking

                          ↓

              Sentence Transformer Embeddings

                          ↓

                ChromaDB Vector Search

                          ↓

             Relevant Evidence Retrieval

                          ↓

                 Groq Llama 3.3 70B

                          ↓

              Evidence Verification Agent

                          ↓

              Confidence Score Engine

                          ↓

        Final Research Report + Citations

```

---

# 🛠 Technology Stack

## Backend

- Python
- FastAPI
- Pydantic

## AI / NLP

- Retrieval-Augmented Generation (RAG)
- Sentence Transformers
- Groq Llama 3.3 70B
- Semantic Search

## Database

- ChromaDB Vector Database

## Document Processing

- PyMuPDF

## Frontend

- Streamlit

## Testing

- Pytest

## Report Generation

- ReportLab

---

# 📂 Project Structure

```
ResearchMindAI/

│
├── backend/
│   ├── main.py
│   ├── llm.py
│   ├── parser.py
│   ├── vector_store.py
│   ├── models.py
│   └── embeddings.py
│
├── frontend/
│   ├── app.py
│   └── pdf_report.py
│
├── data/
│
├── tests/
│
├── vectorstore/
│
├── outputs/
│
├── requirements.txt
│
├── README.md
│
└── .env

```

---

# ⚙ Installation

Clone repository:

```bash
git clone https://github.com/LA36791/ResearchMindAI-.git
```

Move into project:

```bash
cd ResearchMindAI-
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

# ▶ Running Application

## Start Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Start Frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

---

# 📌 API Usage

## Endpoint

```
POST /research
```

Example Request:

```json
{
  "question": "Explain Transformer Architecture"
}
```

Response contains:

- AI Generated Research Answer
- Optimized Query
- Supporting Evidence
- Citations
- Confidence Score
- Verification Score
- Evidence Strength
- Response Time
- Agent Workflow Status

---

# 🤖 Autonomous Agent Workflow

## 1. Query Intelligence Agent

Improves the user research question for better retrieval.

## 2. Retrieval Agent

Searches the vector database for relevant document sections.

## 3. Evidence Extraction Agent

Extracts supporting passages from research documents.

## 4. Reasoning Agent

Generates a detailed research explanation using retrieved evidence.

## 5. Citation Agent

Creates source references for generated information.

## 6. Verification Agent

Checks whether generated claims are supported by retrieved evidence.

## 7. Confidence Engine

Calculates reliability based on evidence quality and verification.

---

# 🔬 Research Output

Each research response provides:

### Answer

AI-generated explanation based on retrieved research evidence.

### Citations

Source document references with page information.

### Confidence Score

Estimated reliability of the generated answer.

### Evidence Strength

Measures quality of retrieved supporting information.

### Verification Score

Indicates how strongly claims are supported.

---

# 🧪 Testing

Run tests:

```bash
pytest
```

---

# 📊 Current Capabilities

✔ Research paper analysis

✔ Semantic document retrieval

✔ Evidence-grounded generation

✔ Citation-based answers

✔ Confidence evaluation

✔ Automated research reports

✔ REST API integration

✔ Interactive Streamlit dashboard

✔ PDF export functionality

---

# 🔮 Future Improvements

- Web research integration
- Advanced reranking models
- Sentence-level citations
- Multi-document comparison
- Research memory
- Knowledge graphs
- Cloud deployment
- Docker support

---

# 👩‍💻 Author

**Lavanya D**

B.Tech Computer Science Engineering  
Artificial Intelligence & Machine Learning

Built for:

**Rooman AI Challenge – Junior AI Research Associate Selection Round**

---

# ⭐ Project Highlights

- Autonomous AI Research Agent
- Retrieval-Augmented Generation Pipeline
- Evidence Verification System
- Citation-Based AI Answers
- Multi-Agent Workflow
- Production-style AI Architecture

---

# 📄 License

Educational and research project developed for AI innovation purposes.