# Enterprise RAG Observability & Monitoring Framework

## 1. Key Metrics & Telemetry
- **Latency Distribution**: P50, P95, P99 latency broken down by retrieval, reranking, and LLM generation phases.
- **Query Throughput**: Total queries per second (QPS) grouped by tenant and status (`success`, `cache_hit`, `guardrail_blocked`, `unauthorized`).
- **Token Consumption**: Active input and output token counts per model provider.
- **Cost Tracking**: Cumulative estimated cloud and API costs in USD.

## 2. Prometheus Endpoint
Access raw Prometheus metrics at: `GET /api/v1/metrics`

Prometheus scrapers scrape port `9090` or `/api/v1/metrics` every 15s.
