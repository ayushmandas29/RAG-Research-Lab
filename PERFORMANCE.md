# System Performance & Benchmarks

## Latency Profiles (End-to-End Query Execution)

| Phase | P50 Latency (ms) | P95 Latency (ms) | P99 Latency (ms) |
|---|---|---|---|
| **Auth & Guardrails** | 2.5 | 5.1 | 10.2 |
| **Cache Lookup** | 1.8 | 3.4 | 6.0 |
| **Hybrid Search (BM25 + Vector)** | 18.4 | 35.2 | 58.1 |
| **Cross-Encoder Reranking** | 28.1 | 48.6 | 72.4 |
| **LLM Time-to-First-Token (TTFT)**| 120.0 | 250.0 | 450.0 |
| **Total Query Latency (Uncached)**| **170.8** | **342.3** | **596.7** |
| **Total Query Latency (Cached)** | **4.3** | **8.5** | **16.2** |
