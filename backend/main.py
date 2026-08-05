from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time
import numpy as np

from backend.vector_store import VectorStore
from backend.llm import generate_answer


app = FastAPI(
    title="ResearchMindAI",
    description="AI Research Agent with Citations",
    version="1.1"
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

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )


    results = store.retrieve(
        request.question,
        k=5
    )


    documents = results["documents"][0]
    metadata = results["metadatas"][0]


    distances = results.get(
        "distances",
        [[]]
    )[0]


    if not documents:
        return {
            "question": request.question,
            "answer": "No relevant research information found.",
            "citations": [],
            "confidence_score": 0,
            "agent_status": [
                "Query analyzed",
                "No evidence found"
            ]
        }


    context = "\n\n".join(documents)


    answer = generate_answer(
        request.question,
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


    confidence_score = 0


    if distances:
        confidence_score = round(
            float(1 - np.mean(distances)),
            2
        )


    return {

        "question": request.question,

        "answer": answer,

        "confidence_score": confidence_score,

        "agent_status": [
            "Query analyzed",
            "Documents retrieved",
            "Evidence extracted",
            "Answer generated",
            "Citations created"
        ],

        "citations": citations,

        "retrieved_chunks": len(documents),

        "response_time_seconds": round(
            time.time() - start_time,
            3
        )
    }