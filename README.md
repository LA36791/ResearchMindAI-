# ResearchMindAI v5.0

ResearchMindAI is an AI-powered research assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from academic research documents.

The system retrieves relevant information from research papers, uses an LLM to generate an answer, checks the generated response against the retrieved evidence, and provides citations along with confidence and evidence scores.

This project was developed for the Rooman Technologies 24-Hour AI Agent Challenge.

## What it does

A user enters a research question through the Streamlit interface.

The system then:

1. Optimizes the question for better retrieval.
2. Searches the indexed research documents using semantic similarity.
3. Retrieves relevant sections from the documents.
4. Uses the retrieved evidence to generate an answer with Groq Llama 3.3 70B.
5. Verifies the generated response against the retrieved evidence.
6. Provides citations for the supporting sources.
7. Calculates confidence, verification, and evidence-strength scores.
8. Displays the final research result and can generate a PDF report.

The main workflow is:

```text
User Question
      ↓
Query Optimization
      ↓
Document Retrieval
      ↓
Evidence Extraction
      ↓
LLM Answer Generation
      ↓
Evidence Verification
      ↓
Citations and Confidence
      ↓
Final Research Result
```

## Features

* Retrieval-Augmented Generation
* Academic PDF document processing
* Semantic search using Sentence Transformers
* ChromaDB vector database
* Groq Llama 3.3 70B
* Query optimization
* Evidence retrieval and verification
* Automatic citations
* Confidence and evidence-strength scoring
* FastAPI backend
* Streamlit frontend
* Swagger API documentation
* Pytest tests
* PDF research report generation

## Technology used

**Backend:** Python, FastAPI, Pydantic

**AI/NLP:** Sentence Transformers, Groq Llama 3.3 70B, RAG

**Database:** ChromaDB

**Document processing:** PyMuPDF

**Frontend:** Streamlit

**Testing:** Pytest

**Reports:** ReportLab

## Project structure

```text
ResearchMindAI-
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
├── database/
├── vectorstore/
├── outputs/
├── screenshots/
├── tests/
│
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/LA36791/ResearchMindAI-.git
cd ResearchMindAI-
```

Create a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_api_key_here
```

The API key should not be committed to the repository.

## Running the project

Start the FastAPI backend:

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

In another terminal, start the frontend:

```bash
streamlit run frontend/app.py
```

The Streamlit application can then be opened in the browser.

## API

The main research endpoint is:

```text
POST /research
```

Example request:

```json
{
  "question": "Explain Transformer Architecture"
}
```

The response includes the generated answer, optimized query, retrieved evidence, citations, confidence score, verification score, evidence strength, response time, and workflow information.

## Testing

The project includes automated tests using Pytest.

Run:

```bash
pytest
```

The tests cover important parts of the application including the retrieval and research workflow.

## Evaluation

I tested the system with different research questions to check retrieval quality, answer coverage, evidence strength, verification, citations, confidence scoring, and response time.

One example test for the question:

```text
Explain working of BERT and Transformer?
```

produced:

```text
Confidence: 78
Evidence Strength: Good
Verification: 80
Answer Coverage: 90
Retrieved Sources: 5
Response Time: 4.341 seconds
```

These scores are application-level evaluation indicators and should not be treated as guarantees that an answer is completely correct.

Testing also helped identify areas that still need improvement, especially retrieval breadth, source diversity, and making sure every part of a generated answer has sufficiently strong supporting evidence.

## Rooman AI Challenge

ResearchMindAI was developed for the Research Agent with Citations category.

The project supports the main requirements of that category:

* Accepts research questions from the user
* Uses academic source documents
* Retrieves relevant passages using semantic search
* Generates an answer using an LLM
* Provides citations
* Verifies the generated answer against retrieved evidence
* Indicates when evidence is weak through its verification and confidence signals
* Provides a runnable FastAPI backend and Streamlit interface
* Includes tests, screenshots, sample results, and setup instructions

## Design choices

I chose RAG because the purpose of the project is to answer questions using research documents rather than relying only on the language model's existing knowledge.

ChromaDB was used for storing and retrieving document embeddings. Sentence Transformers provide the semantic representations used for retrieval.

Groq Llama 3.3 70B was selected for answer generation because it provides strong language generation with fast inference.

An evidence verification stage was added because a good-looking LLM response is not necessarily supported by the retrieved documents.

## Limitations

The current version works mainly with the research documents available in the local document collection.

Retrieval quality can vary depending on the question and the available documents. Questions covering multiple topics may require better query decomposition and reranking.

The confidence and verification scores are useful indicators, but they are not mathematical guarantees of correctness.

The current system can also be improved with more precise sentence-level citations and claim-to-source verification.

## Future improvements

Possible improvements include better reranking, sentence-level citations, stronger claim verification, multi-document comparison, web research, research memory, knowledge graphs, and cloud deployment.

## Project screenshots and demo

Screenshots of the application and research results are included in the `screenshots` folder.

A short frontend demonstration is also included with the project submission materials.

## Author

**Lavanya D**

B.Tech Computer Science Engineering
Artificial Intelligence & Machine Learning

Built for the Rooman Technologies Junior AI Research Associate Selection Round.

## License

Educational and research project developed for AI innovation and demonstration purposes.
