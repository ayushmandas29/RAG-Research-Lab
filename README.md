# 🚀 Enterprise RAG Research + Engineering + Production Lab

[![CI/CD Pipeline](https://img.shields.io/badge/CI%2FCD-Passing-brightgreen?style=for-the-badge&logo=githubactions)](.github/workflows/ci_cd_pipeline.yml)
[![FastAPI](https://img.shields.io/badge/API-FastAPI_0.109-009688?style=for-the-badge&logo=fastapi)](API.md)
[![Docker](https://img.shields.io/badge/Container-Docker_MultiStage-2496ED?style=for-the-badge&logo=docker)](docker/Dockerfile)
[![Kubernetes](https://img.shields.io/badge/Orchestration-Kubernetes_HPA-326CE5?style=for-the-badge&logo=kubernetes)](k8s/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

> A research-grade and production-oriented laboratory for understanding, implementing, evaluating, securing, and deploying Retrieval-Augmented Generation (RAG) systems at enterprise scale.

---

## 💡 Overview & Scope

The **Enterprise RAG Lab** demonstrates complete competence across:
**Research → Engineering → MLOps → Cloud → Security → Evaluation → System Design → Production**.

It is designed for engineering leaders, AI researchers, and systems architects to explore production-grade RAG patterns beyond simple toy demos.

---

## 🏗️ Architecture Blueprint

```mermaid
graph TD
    Users([Enterprise Client / App]) -->|HTTPS / REST| APIGateway[API Gateway / Ingress]
    APIGateway --> Auth[OAuth2 / JWT / Tenant Context]
    Auth --> Middleware[Rate Limiter & Request Context]
    Middleware --> QueryRouter[Query Understanding & Router]

    subgraph RAG Orchestration Engine
        QueryRouter --> Cache[Semantic & Retrieval Cache]
        Cache -->|Cache Miss| Retriever[Hybrid Retriever Engine]
        Retriever -->|Sparse Search| BM25[BM25 Index]
        Retriever -->|Dense Vector Search| Qdrant[(Qdrant Vector Cluster)]
        
        BM25 & Qdrant --> Reranker[Cross-Encoder Reranker]
        Reranker --> ContextBuilder[Context Builder & Token Truncator]
        ContextBuilder --> LLMGateway[Multi-Provider LLM Gateway]
    end

    LLMGateway -->|API Routing| LLM[LLM: OpenAI / Anthropic / Local vLLM]
    LLM --> OutputGuard[Grounding Verifier & PII Redactor]
    OutputGuard --> Telemetry[Prometheus & OpenTelemetry Collector]
    Telemetry --> Response([Validated Citation Response])

    subgraph Ingestion Pipeline
        Docs[Multi-Format Upload] --> Ingestor[Ingestion & OCR Engine]
        Ingestor --> Quality[Quality & Duplicate Validator]
        Quality --> Chunker[Semantic Window Chunker]
        Chunker --> Embedder[Embedding Service]
        Embedder --> Qdrant
        Chunker --> Lineage[(Lineage Metadata Store)]
    end
```

---

## 🛠️ Repository Directory Navigation

- [**`ARCHITECTURE.md`**](ARCHITECTURE.md): Enterprise Reference & Cloud Architectures (AWS, Azure, GCP, Cloud-Neutral).
- [**`API.md`**](API.md): FastAPI OpenAPI Specs & Endpoint Documentation.
- [**`SECURITY.md`**](SECURITY.md): Enterprise Security Framework, RBAC, OAuth2, and RLS.
- [**`THREAT_MODEL.md`**](THREAT_MODEL.md): Comprehensive STRIDE Threat Modeling Matrix.
- [**`DEPLOYMENT.md`**](DEPLOYMENT.md): Deployment guides for Local, Docker Compose, and Kubernetes.
- [**`OBSERVABILITY.md`**](OBSERVABILITY.md): Prometheus Metrics, Telemetry, and Dashboards.
- [**`EVALUATION.md`**](EVALUATION.md): RAG Tri-Factor Evaluation & CI Regression Quality Gate.
- [**`DATA_PIPELINE.md`**](DATA_PIPELINE.md): Ingestion, Quality Validation, OCR, Chunking & Deduplication.
- [**`MLOPS.md`**](MLOPS.md): Model, Prompt, and Index Versioning Provenance.
- [**`COST.md`**](COST.md): Cloud & Token Cost Engineering Model.
- [**`PERFORMANCE.md`**](PERFORMANCE.md): Latency Benchmarks (P50/P95/P99) & Throughput.
- [**`PRODUCTION_READINESS.md`**](PRODUCTION_READINESS.md): 50-Point Enterprise Production Readiness Checklist.
- [**`PROJECT_STATUS.md`**](PROJECT_STATUS.md): Complete Component Audit and Status Report.
- [**`ADRs/`**](ADRs/): Architecture Decision Records (001 to 009).
- [**`case_studies/`**](case_studies/): 8 Real-World Enterprise System Design Case Studies.

---

## ⚡ Quick Start

### 1. Run via Python / FastAPI
```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
```

### 2. Run via Docker Compose
```bash
docker-compose -f docker/docker-compose.yml up --build -d
```

### 3. Run PyTest Suite & Evaluation Gate
```bash
pytest tests/ -v
```

---

## 📊 Evaluation & Benchmark Standard

The lab features automated CI evaluation running against [`data/golden_questions.json`](data/golden_questions.json) calculating:
1. **Retrieval**: Recall@K, MRR, nDCG
2. **Generation**: Faithfulness, Groundedness, Answer Relevance
3. **Citation**: Citation Accuracy & Completeness

*If Faithfulness drops below 0.80, the GitHub Actions CI pipeline fails automatically.*

---

## 🔒 Security & Compliance
- **Prompt Injection Defense**: Pre-retrieval pattern filters.
- **Data Isolation**: Row-Level Security (RLS) filtering by `tenant_id`.
- **PII Protection**: Automated email and SSN redaction.
- **Auditability**: Request ID tracing (`X-Request-ID`) across all logs and metrics.

---

## 📄 License
Released under the [MIT License](LICENSE).
