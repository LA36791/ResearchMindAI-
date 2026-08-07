from pydantic import BaseModel
from typing import List


class QuestionRequest(BaseModel):
    question: str


class SourceDocument(BaseModel):
    source: str
    page: int
    content: str


class ReliabilityScore(BaseModel):
    confidence: float
    evidence_quality: float
    source_quality: float
    answer_coverage: float
    verification_score: float


class EvidenceStatus(BaseModel):
    verified_claims: List[str]
    partially_verified_claims: List[str]
    unsupported_claims: List[str]


class AnswerResponse(BaseModel):
    answer: str
    sources: List[SourceDocument]
    reliability: ReliabilityScore
    evidence_status: EvidenceStatus


class UploadResponse(BaseModel):
    message: str
    filename: str
    pages_processed: int
    chunks_created: int


class SummaryResponse(BaseModel):
    summary: str


class ErrorResponse(BaseModel):
    error: str