# ADR-004: Two-Stage Retrieval with Cross-Encoder Reranking

## Context
Dense vector search alone suffers from false-positive top-K results due to embedding compression losses.

## Decision
Implement two-stage retrieval: Stage 1 retrieves Top-20 candidates using Hybrid Search (BM25 + Vector RRF); Stage 2 reranks candidates down to Top-5 using a Cross-Encoder model (`bge-reranker-large` / `cohere-rerank`).

## Impact
- Increases Precision@5 by 18-25% at the cost of ~30-50ms additional reranking latency.
