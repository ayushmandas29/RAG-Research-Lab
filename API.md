# Enterprise RAG OpenAPI & API Documentation

## 1. Overview
The Enterprise RAG Laboratory provides a production REST API built with FastAPI. It features request validation, tenant context propagation, rate limiting, and Prometheus metric instrumentation.

Interactive OpenAPI UI: `http://localhost:8000/docs`

---

## 2. API Endpoints Summary

### `POST /api/v1/query`
Executes an enterprise RAG query with hybrid retrieval, reranking, and citation attribution.

**Request Payload:**
```json
{
  "query": "What are the security compliance requirements for multi-tenant data?",
  "tenant_id": "tenant-acme-corp",
  "user_id": "user-alice",
  "top_k": 5,
  "enable_reranking": true,
  "model_preference": "gpt-4o"
}
```

**Response Payload:**
```json
{
  "request_id": "8f3b2a1c-4d5e-6f7a-8b9c-0d1e2f3a4b5c",
  "query": "What are the security compliance requirements for multi-tenant data?",
  "answer": "Based on the enterprise documentation: The system enforces strict tenant isolation, role-based access control (RBAC), and end-to-end telemetry.",
  "tenant_id": "tenant-acme-corp",
  "citations": [
    {
      "document_id": "doc-sec-001",
      "chunk_id": "doc-sec-001-c0",
      "text_snippet": "This policy mandates OAuth2 authentication, tenant data encryption at rest...",
      "similarity_score": 0.892,
      "metadata": { "source": "security_policy.pdf" }
    }
  ],
  "latency_ms": 142.5,
  "model_used": "gpt-4o",
  "tokens_used": { "input": 84, "output": 42 },
  "grounding_score": 0.95,
  "timestamp": "2026-08-16T22:30:00Z"
}
```

---

### `POST /api/v1/documents`
Ingests, processes, chunks, and indexes a new document.

### `DELETE /api/v1/documents/{id}`
Deletes an ingested document and invalidates tenant cache.

### `GET /api/v1/documents`
Lists all documents belonging to a tenant.

### `GET /api/v1/health`
Returns system component health (Vector DB, LLM Gateway, Cache, Metrics).

### `GET /api/v1/metrics`
Exports raw Prometheus metrics for Grafana scraping.
