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







