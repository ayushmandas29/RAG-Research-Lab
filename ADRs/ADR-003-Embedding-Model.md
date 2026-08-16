# ADR-003: Embedding Model Standardization

## Context
Standardizing embedding dimensions and model selection across ingestion and query pipelines.

## Decision
Utilize `text-embedding-3-small` (1536 dimensions) for general workloads, with fallback to local `bge-large-en-v1.5` for privacy-sensitive air-gapped deployments.

## Tradeoffs
- High semantic fidelity and low latency vs dependency on external API or GPU hardware for local embedding server.
