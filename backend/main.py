from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

from backend.vector_store import VectorStore
from backend.llm import generate_answer


app = FastAPI(
    title="ResearchMindAI",
    description="AI Research Agent with Citations",
    version="1.2"
)

store = VectorStore()


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "status": "running",
        "message": "ResearchMindAI Backend is live"
    }


@app.post("/research")
def research(request: QueryRequest):

    start_time = time.time()

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    results = store.retrieve(
        question,
        k=5
    )

    documents = results["documents"][0]
    metadata = results["metadatas"][0]

    if not documents:
        return {
            "question": question,
            "answer": "No relevant research information found.",
            "confidence_score": 0,
            "evidence_strength": "None",
            "supporting_sources": 0,
            "agent_status": [
                "Query analyzed",
                "No relevant evidence found"
            ],
            "citations": [],
            "retrieved_chunks": 0,
            "response_time_seconds": round(
                time.time() - start_time,
                3
            )
        }

    context = "\n\n".join(documents)

    answer = generate_answer(
        question,
        context
    )

    citations = []

    for index, (doc, meta) in enumerate(
        zip(documents, metadata)
    ):
        citations.append(
            {
                "citation_id": index + 1,
                "source": meta.get(
                    "source",
                    "Unknown"
                ),
                "page": meta.get(
                    "page",
                    "Unknown"
                ),
                "excerpt": doc[:300]
            }
        )

    supporting_sources = len(citations)

    confidence_score = 50

    if supporting_sources >= 5:
        confidence_score += 25
    elif supporting_sources >= 3:
        confidence_score += 15

    if len(answer) > 500:
        confidence_score += 10

    if retrieved_chunks := len(documents):
        confidence_score += min(retrieved_chunks, 5)

    confidence_score = min(confidence_score, 98)

    if confidence_score >= 80:
        evidence_strength = "High"
    elif confidence_score >= 60:
        evidence_strength = "Medium"
    else:
        evidence_strength = "Low"

    return {
        "question": question,
        "answer": answer,
        "confidence_score": confidence_score,
        "evidence_strength": evidence_strength,
        "supporting_sources": supporting_sources,
        "agent_status": [
            "Query analyzed",
            "Relevant documents retrieved",
            "Evidence extracted",
            "Answer generated",
            "Citations created"
        ],
        "citations": citations,
        "retrieved_chunks": retrieved_chunks,
        "response_time_seconds": round(
            time.time() - start_time,
            3
        )
    }