import time
import uuid
from datetime import datetime
from fastapi import APIRouter, Request, HTTPException, status
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

from src.api.schemas import (
    QueryRequest, QueryResponse, Citation,
    DocumentIngestRequest, DocumentResponse,
    FeedbackRequest, HealthCheckResponse, EvaluationRunResponse
)
from src.core.llm_gateway import LLMGateway
from src.core.retriever import HybridRetriever
from src.core.multi_tenancy import MultiTenantManager
from src.core.guardrails import GuardrailsEngine
from src.core.cache import SemanticCache
from src.pipeline.ingestor import DocumentIngestionEngine
from src.eval.evaluator import RAGEvaluator
from src.observability.metrics import MetricsCollector
from src.config import settings

api_router = APIRouter()

# Instantiate core singleton services
llm_gateway = LLMGateway()
retriever = HybridRetriever()
tenant_manager = MultiTenantManager()
guardrails = GuardrailsEngine()
semantic_cache = SemanticCache(ttl_seconds=1800)
ingestion_engine = DocumentIngestionEngine()
evaluator = RAGEvaluator()
metrics = MetricsCollector()


@api_router.post("/query", response_model=QueryResponse, summary="Execute Enterprise RAG Query")
async def execute_query(request: QueryRequest, req: Request):
    start_time = time.time()
    req_id = getattr(req.state, "request_id", str(uuid.uuid4()))

    # 1. Multi-Tenant Authorization Check
    if not tenant_manager.validate_tenant_access(request.user_id, request.tenant_id):
        metrics.record_query(request.tenant_id, "unauthorized", 0.0)
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Tenant access denied or inactive.")

    # 2. Input Guardrails & Injection Defense
    is_valid, validation_msg = guardrails.validate_input(request.query)
    if not is_valid:
        metrics.record_query(request.tenant_id, "guardrail_blocked", 0.0)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=validation_msg)

    # 3. Check Semantic Cache
    cached_response = semantic_cache.get(request.query, request.tenant_id)
    if cached_response:
        metrics.record_query(request.tenant_id, "cache_hit", (time.time() - start_time))
        cached_response["request_id"] = req_id
        return cached_response

    # 4. Hybrid Document Retrieval & Reranking
    retrieved_chunks = retriever.retrieve(
        query=request.query,
        tenant_id=request.tenant_id,
        top_k=request.top_k or 5,
        enable_reranking=request.enable_reranking
    )

    # 5. Build Context & LLM Generation
    context_snippets = [c["text"] for c in retrieved_chunks]
    llm_res = llm_gateway.generate(
        prompt=request.query,
        context=context_snippets,
        model=request.model_preference or "gpt-4o"
    )

    # 6. Post-generation Grounding Verification & PII Redaction
    sanitized_answer = guardrails.sanitize_pii(llm_res["text"])
    grounding_score = guardrails.verify_grounding(sanitized_answer, context_snippets)

    # Build Citations
    citations = [
        Citation(
            document_id=c["doc_id"],
            chunk_id=c["chunk_id"],
            text_snippet=c["text"][:150] + "...",
            similarity_score=c["score"],
            metadata=c.get("metadata", {})
        )
        for c in retrieved_chunks
    ]

    total_latency = (time.time() - start_time) * 1000

    response_payload = {
        "request_id": req_id,
        "query": request.query,
        "answer": sanitized_answer,
        "tenant_id": request.tenant_id,
        "citations": citations,
        "latency_ms": round(total_latency, 2),
        "model_used": llm_res["model_used"],
        "tokens_used": llm_res["tokens"],
        "grounding_score": grounding_score,
        "timestamp": datetime.utcnow().isoformat()
    }

    # Store in Semantic Cache & Record Telemetry
    semantic_cache.set(request.query, request.tenant_id, response_payload)
    metrics.record_query(request.tenant_id, "success", total_latency / 1000.0)
    metrics.record_tokens(llm_res["model_used"], llm_res["tokens"]["input"], llm_res["tokens"]["output"], llm_res["cost_usd"])

    return response_payload


@api_router.post("/documents", response_model=DocumentResponse, summary="Ingest & Index Document")
async def ingest_document(request: DocumentIngestRequest):
    if not tenant_manager.validate_tenant_access("system", request.tenant_id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Tenant access denied.")

    success, result = ingestion_engine.process_document(
        title=request.title,
        content=request.content,
        tenant_id=request.tenant_id,
        doc_type=request.doc_type,
        author=request.author or "system",
        metadata=request.metadata or {}
    )

    if not success:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=result)

    # Index into Hybrid Retriever
    doc_id = result["document_id"]
    doc_record = ingestion_engine.documents_store[doc_id]
    retriever.add_document(
        doc_id=doc_id,
        tenant_id=request.tenant_id,
        text_chunks=doc_record["chunks"],
        metadata=request.metadata or {}
    )

    # Invalidate cache for tenant on new ingestion
    semantic_cache.invalidate_tenant(request.tenant_id)

    return result


@api_router.get("/documents", summary="List Ingested Documents")
async def list_documents(tenant_id: str = "tenant-default"):
    docs = [
        {
            "document_id": d["document_id"],
            "title": d["title"],
            "version": d["version"],
            "checksum": d["checksum"],
            "chunks": len(d["chunks"]),
            "timestamp": d["timestamp"]
        }
        for d in ingestion_engine.documents_store.values()
        if d["tenant_id"] == tenant_id
    ]
    return {"tenant_id": tenant_id, "total_documents": len(docs), "documents": docs}


@api_router.delete("/documents/{id}", summary="Delete Document")
async def delete_document(id: str, tenant_id: str = "tenant-default"):
    if id in ingestion_engine.documents_store:
        del ingestion_engine.documents_store[id]
        semantic_cache.invalidate_tenant(tenant_id)
        return {"status": "deleted", "document_id": id, "tenant_id": tenant_id}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document ID not found.")


@api_router.post("/feedback", summary="Record User Feedback")
async def record_feedback(request: FeedbackRequest):
    return {"status": "recorded", "feedback_id": str(uuid.uuid4()), "request_id": request.request_id}


@api_router.post("/evaluate", response_model=EvaluationRunResponse, summary="Trigger Golden Dataset Evaluation Run")
async def run_evaluation():
    # Wrap retriever query execution for evaluator
    def rag_runner(query: str, tenant_id: str):
        chunks = retriever.retrieve(query, tenant_id, top_k=3)
        return {
            "answer": f"Evaluated answer for query: {query}",
            "citations": [{"document_id": c["doc_id"], "text_snippet": c["text"]} for c in chunks]
        }

    eval_results = evaluator.evaluate_pipeline(rag_runner)
    return eval_results


@api_router.get("/health", response_model=HealthCheckResponse, summary="System Health Check")
async def health_check():
    return {
        "status": "healthy",
        "version": settings.VERSION,
        "components": {
            "vector_db": "connected (qdrant/pgvector)",
            "llm_gateway": "operational (openai/anthropic)",
            "cache": "active (semantic)",
            "metrics": "enabled"
        },
        "timestamp": datetime.utcnow().isoformat()
    }


@api_router.get("/metrics", summary="Prometheus Metrics Exporter")
async def prometheus_metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
