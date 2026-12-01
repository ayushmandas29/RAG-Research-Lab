from pydantic import BaseModel, Field, field_validator
from typing import List, Dict, Any, Optional
from datetime import datetime


class QueryRequest(BaseModel):
    query: str = Field(
        ...,
        min_length=1,
        max_length=4000,
        json_schema_extra={"example": "What are the enterprise data security compliance requirements?"},
    )
    tenant_id: str = Field(
        default="tenant-default",
        min_length=1,
        max_length=128,
        json_schema_extra={"example": "tenant-acme-corp"},
    )
    user_id: str = Field(default="user-123", min_length=1, max_length=128)
    top_k: Optional[int] = Field(default=5, ge=1, le=50)
    enable_reranking: Optional[bool] = Field(default=True)
    model_preference: Optional[str] = Field(default="gpt-4o")

    @field_validator("query", "tenant_id", "user_id")
    @classmethod
    def strip_and_reject_blank_values(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("must not be empty or whitespace")
        return value


class Citation(BaseModel):
    document_id: str
    chunk_id: str
    text_snippet: str
    similarity_score: float
    metadata: Dict[str, Any] = {}


class QueryResponse(BaseModel):
    request_id: str
    query: str
    answer: str
    tenant_id: str
    citations: List[Citation]
    latency_ms: float
    model_used: str
    tokens_used: Dict[str, int]
    grounding_score: float
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())


class DocumentIngestRequest(BaseModel):
    title: str
    content: str
    tenant_id: str = Field(default="tenant-default")
    author: Optional[str] = Field(default="system")
    doc_type: str = Field(default="pdf", json_schema_extra={"example": "pdf"})
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)


class DocumentResponse(BaseModel):
    document_id: str
    tenant_id: str
    title: str
    checksum: str
    chunks_created: int
    version: int
    status: str
    timestamp: str


class FeedbackRequest(BaseModel):
    request_id: str
    rating: int = Field(..., ge=1, le=5)
    feedback_type: str = Field(..., json_schema_extra={"example": "citation_accuracy"})
    comments: Optional[str] = None
    user_id: str = Field(default="user-123")


class HealthCheckResponse(BaseModel):
    status: str
    version: str
    components: Dict[str, str]
    timestamp: str


class EvaluationRunResponse(BaseModel):
    eval_id: str
    total_questions: int
    retrieval_recall: float
    retrieval_mrr: float
    faithfulness_score: float
    groundedness_score: float
    answer_relevance: float
    passed_ci_threshold: bool
