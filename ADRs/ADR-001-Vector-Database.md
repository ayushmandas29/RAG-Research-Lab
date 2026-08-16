# ADR-001: Selection of Vector Database Engine

## Context & Problem Statement
The enterprise RAG system requires a high-performance vector database to index and search millions of high-dimensional document embeddings under strict latency (P95 < 100ms) and multi-tenant isolation constraints.

## Decision Drivers
- Support for hybrid search (dense vector similarity + sparse keyword filter).
- Strict multi-tenant row-level filtering and payload indexing.
- Horizontal scalability and cloud-native Kubernetes deployment.
- Open-source flexibility vs managed SaaS operational overhead.

## Evaluated Alternatives
1. **Qdrant**: Rust-native, high throughput, advanced payload filtering, low memory footprint.
2. **pgvector (PostgreSQL)**: Convenient if PostgreSQL is already present, relational joins, ACID compliant, but lower vector QPS at multi-million scale.
3. **Milvus**: Distributed, highly scalable, higher operational complexity.
4. **Weaviate**: GraphQL support, built-in vectorizer modules, medium memory consumption.

## Decision Outcome
**Chosen Option**: **Qdrant** as the primary vector database, with **pgvector** as the recommended SQL-integrated alternative.

### Tradeoffs & Consequences
- **Pros**: Sub-50ms vector query latencies, efficient payload filtering for `tenant_id`, native Rust performance, clean REST/gRPC APIs.
- **Cons**: Requires managing a dedicated vector cluster or utilizing Qdrant Cloud.
