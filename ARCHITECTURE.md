# Enterprise RAG Reference & Cloud Architecture

## 1. End-to-End Enterprise Reference Architecture

```mermaid
graph TD
    Users([Enterprise Users / Applications]) -->|HTTPS / REST| APIGateway[API Gateway / NGINX Ingress]
    APIGateway --> AuthN[AuthN / AuthZ: OAuth2 + JWT + RBAC]
    AuthN --> Middleware[Rate Limiter & Request Context Middleware]
    Middleware --> QueryRouter[Query Understanding & Model Router]

    subgraph Query Execution Engine
        QueryRouter --> Cache[Semantic & Retrieval Cache]
        Cache -->|Cache Miss| Retriever[Hybrid Retriever Engine]
        Retriever -->|Sparse Search| BM25[BM25 Index]
        Retriever -->|Dense Vector Search| Qdrant[(Qdrant Vector Cluster)]
        Retriever -->|Graph Traversal| GraphDB[(Knowledge Graph)]
        
        BM25 & Qdrant & GraphDB --> Reranker[Cross-Encoder Reranker]
        Reranker --> ContextBuilder[Context Builder & Token Truncator]
        ContextBuilder --> LLMGateway[LLM Gateway Abstraction]
    end

    LLMGateway -->|API Routing| Providers[LLM Providers: OpenAI / Anthropic / Local vLLM]
    Providers --> OutputGuard[Output Guardrail & Grounding Verifier]
    OutputGuard --> Telemetry[OpenTelemetry & Prometheus Collector]
    Telemetry --> Response([Validated Citation Response])

    subgraph Data Ingestion Pipeline
        Docs[Multi-Format Docs: PDF, DOCX, CSV, HTML] --> Ingestor[Ingestion Engine & OCR]
        Ingestor --> Quality[Quality & Duplicate Validator]
        Quality --> Chunker[Semantic Chunker & Metadata Generator]
        Chunker --> Embedder[Embedding Service]
        Embedder --> Qdrant
        Chunker --> Lineage[(Lineage & Version DB)]
    end
```

---

## 2. Cloud Architecture Comparison (AWS vs Azure vs GCP)

| Component | AWS Cloud Native | Azure Cloud Native | GCP Cloud Native | Cloud-Neutral (Standard) |
|---|---|---|---|---|
| **Compute** | AWS EKS | Azure AKS | GCP GKE | Kubernetes (K8s) |
| **Vector DB** | OpenSearch Vector / Qdrant Cloud | Azure Cosmos DB / Qdrant | Vertex AI Vector Search / Qdrant | Qdrant / pgvector |
| **Object Storage** | AWS S3 | Azure Blob Storage | Google Cloud Storage | MinIO / S3 API |
| **LLM Gateway** | AWS Bedrock / SageMaker | Azure OpenAI Service | GCP Vertex AI Models | Local vLLM / LiteLLM |
| **Secrets** | AWS Secrets Manager | Azure Key Vault | GCP Secret Manager | HashiCorp Vault |
| **API Gateway** | AWS API Gateway | Azure API Management | GCP Apigee | NGINX / Kong |
| **Observability** | CloudWatch + X-Ray | Azure Monitor + App Insights | GCP Cloud Logging + Trace | Prometheus + Grafana + Jaeger |

---

## 3. High-Scale Multi-Tenant Architecture

```mermaid
graph LR
    TenantA[Tenant A Requests] --> TenantFilterA[Filter: tenant_id == 'tenant-a']
    TenantB[Tenant B Requests] --> TenantFilterB[Filter: tenant_id == 'tenant-b']
    
    TenantFilterA & TenantFilterB --> VectorIndex[(Shared Vector Index)]
    
    subgraph Row-Level Security Enforcer
        VectorIndex --> RLSCheck{RLS Audit & Authorization}
        RLSCheck -->|Authorized| ReturnChunks[Isolated Chunks]
        RLSCheck -->|Unauthorized| Block[Access Denied]
    end
```
