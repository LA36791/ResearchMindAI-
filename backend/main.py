from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

from backend.vector_store import VectorStore
from backend.llm import (
    generate_answer,
    enhance_query
)


app = FastAPI(
    title="ResearchMindAI",
    description="Autonomous AI Research Agent with RAG, Evidence Verification, Citations and Confidence Scoring",
    version="5.0"
)


# ==============================
# Vector Database
# ==============================

store = VectorStore()


# ==============================
# Request Model
# ==============================

class QueryRequest(BaseModel):
    question: str



# ==============================
# Confidence Engine
# ==============================

def calculate_confidence(
    documents,
    citations,
    distances,
    verification_score,
    answer_coverage=50
):

    retrieval = 50

    if distances:
        avg_distance = sum(distances) / len(distances)

        retrieval = (
            1 / (1 + avg_distance)
        ) * 100


    evidence_quality = min(
        len(documents) * 20,
        100
    )


    citation_quality = min(
        len(citations) * 15,
        100
    )


    final_score = (

        retrieval * 0.30
        +
        evidence_quality * 0.20
        +
        citation_quality * 0.15
        +
        verification_score * 0.20
        +
        answer_coverage * 0.15

    )


    return int(
        min(final_score, 100)
    )



# ==============================
# Evidence Level
# ==============================

def evidence_level(score):

    if score >= 80:
        return (
            "Excellent",
            "Strong multi-source evidence with verified claims."
        )

    elif score >= 60:
        return (
            "Good",
            "Evidence supports the answer with moderate verification."
        )

    elif score >= 40:
        return (
            "Medium",
            "Some evidence found but additional research is recommended."
        )

    else:
        return (
            "Weak",
            "Insufficient supporting evidence."
        )



# ==============================
# Home
# ==============================

@app.get("/")
def home():

    return {
        "status": "running",
        "message": "ResearchMindAI v5.0 Autonomous Research Agent"
    }



# ==============================
# Research Endpoint
# ==============================

@app.post("/research")
def research(request: QueryRequest):

    start = time.time()

    question = request.question.strip()


    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )


    # Agent 1 - Query Intelligence

    optimized_query = enhance_query(question)

    if not optimized_query:
        optimized_query = question



    # Agent 2 - Retrieval

    results = store.retrieve(
        optimized_query,
        k=5
    )


    documents = results.get(
        "documents",
        [[]]
    )[0]


    metadata = results.get(
        "metadatas",
        [[]]
    )[0]


    distances = results.get(
        "distances",
        [[]]
    )


    if distances:
        distances = distances[0]
    else:
        distances = []



    if not documents:

        return {

            "question": question,

            "answer":
            "The available research evidence is insufficient.",

            "confidence_score": 0,

            "evidence_strength": "None",

            "citations": []

        }



    # Agent 3 - Citation Builder

    citations = []


    for i, (doc, meta) in enumerate(
        zip(documents, metadata)
    ):

        citations.append({

            "citation_id": i + 1,

            "source":
            meta.get(
                "source",
                "unknown"
            ),

            "page":
            meta.get(
                "page",
                "unknown"
            ),

            "excerpt":
            doc[:500]

        })



    # Agent 4 - Reasoning

    context = "\n\n".join(documents)


    result = generate_answer(
        question,
        context
    )


    answer = result.get(
        "answer",
        ""
    )


    # Answer Coverage

    if len(answer) > 500:
        answer_coverage = 90

    elif len(answer) > 250:
        answer_coverage = 70

    else:
        answer_coverage = 40


    if "insufficient evidence" in answer.lower():
        answer_coverage = 20



    verification = result.get(
        "verification",
        {}
    )


    verification_score = verification.get(
        "verification_score",
        50
    )



    # Agent 5 - Confidence

    confidence = calculate_confidence(

        documents,

        citations,

        distances,

        verification_score,

        answer_coverage

    )


    level, reason = evidence_level(
        confidence
    )



    workflow = [

        "Query intelligence agent optimized research question",

        "Retrieval agent searched vector database",

        "Evidence extraction agent collected documents",

        "Reasoning agent generated research report",

        "Citation agent created references",

        "Verification agent checked factual support",

        "Confidence engine evaluated reliability"

    ]



    return {

        "question": question,

        "optimized_query": optimized_query,

        "answer": answer,

        "confidence_score": confidence,

        "evidence_strength": level,

        "evidence_reason": reason,

        "verification_score": verification_score,

        "answer_coverage": answer_coverage,


        "supported_claims":
        verification.get(
            "supported_claims",
            []
        ),


        "unsupported_claims":
        verification.get(
            "unsupported_claims",
            []
        ),


        "supporting_sources":
        len(citations),


        "agent_status": workflow,


        "citations": citations,


        "retrieved_chunks":
        len(documents),


        "response_time_seconds":
        round(
            time.time() - start,
            3
        )

    }