from fastapi import FastAPI
from pydantic import BaseModel

from vector_store import VectorStore


app = FastAPI(
    title="ResearchMindAI",
    description="AI Research Agent with Citations",
    version="1.0"
)


store = VectorStore()


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "ResearchMindAI Backend is running!"
    }


@app.post("/research")
def research(request: QueryRequest):

    results = store.retrieve(
        request.question,
        k=5
    )

    documents = results["documents"][0]
    metadata = results["metadatas"][0]


    citations = []

    for doc, meta in zip(documents, metadata):
        citations.append({
            "source": meta["source"],
            "page": meta["page"],
            "content": doc[:500]
        })


    answer = {
        "question": request.question,
        "answer": "Retrieved relevant research documents successfully.",
        "citations": citations
    }

    return answer