import time
import logging
from prometheus_client import Counter, Histogram, Gauge

logger = logging.getLogger("rag.metrics")

# Prometheus Metrics Definitions
QUERY_COUNTER = Counter(
    "rag_queries_total",
    "Total RAG queries processed",
    ["tenant_id", "status"]
)

LATENCY_HISTOGRAM = Histogram(
    "rag_query_latency_seconds",
    "RAG Query execution latency in seconds",
    ["tenant_id", "phase"],
    buckets=(0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0)
)

TOKEN_COUNTER = Counter(
    "rag_tokens_total",
    "Total LLM tokens consumed",
    ["model", "type"]
)

COST_GAUGE = Gauge(
    "rag_estimated_cost_usd_total",
    "Cumulative estimated API cost in USD"
)


class MetricsCollector:
    """
    Enterprise Prometheus & OpenTelemetry Metrics Collector tracking:
    - Query Throughput & Status Rates
    - Phase-wise Latency Breakdown (Retrieval, Reranking, LLM generation)
    - Token Consumption per model
    - Total Estimated Cloud & API Costs
    """

    def record_query(self, tenant_id: str, status: str, latency_seconds: float):
        QUERY_COUNTER.labels(tenant_id=tenant_id, status=status).inc()
        LATENCY_HISTOGRAM.labels(tenant_id=tenant_id, phase="end_to_end").observe(latency_seconds)
        logger.debug(f"Recorded metric: Query [{tenant_id}] Status: {status} Latency: {latency_seconds:.3f}s")

    def record_tokens(self, model: str, input_tokens: int, output_tokens: int, cost_usd: float):
        TOKEN_COUNTER.labels(model=model, type="input").inc(input_tokens)
        TOKEN_COUNTER.labels(model=model, type="output").inc(output_tokens)
        COST_GAUGE.inc(cost_usd)
        logger.debug(f"Recorded metric: Model [{model}] Tokens: In={input_tokens}, Out={output_tokens}, Cost=${cost_usd:.6f}")
