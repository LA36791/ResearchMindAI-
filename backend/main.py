from fastapi import FastAPI
from pydantic import BaseModel

from backend.vector_store import VectorStore
from backend.llm import generate_answer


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


    context = "\n\n".join(documents)


    answer = generate_answer(
        request.question,
        context
    )


    citations = []

    for doc, meta in zip(documents, metadata):
        citations.append({
            "source": meta["source"],
            "page": meta["page"],
            "content": doc[:300]
        })


    return {
        "question": request.question,
        "answer": answer,
        "citations": citations
    }