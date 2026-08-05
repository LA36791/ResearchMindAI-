from pydantic import BaseModel
from typing import List, Optional


class QuestionRequest(BaseModel):
    question: str


class SourceDocument(BaseModel):
    source: str
    page: int
    content: str


class AnswerResponse(BaseModel):
    answer: str
    sources: List[SourceDocument]


class UploadResponse(BaseModel):
    message: str
    filename: str
    pages_processed: int
    chunks_created: int


class SummaryResponse(BaseModel):
    summary: str


class ErrorResponse(BaseModel):
    error: str