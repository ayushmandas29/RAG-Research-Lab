# ADR-009: OpenTelemetry & Prometheus Observability Standard

## Context
Full system visibility into query latency distributions (P50/P95/P99), token costs, and component health.

## Decision
Instrument RAG service with Prometheus client metrics and OpenTelemetry trace propagation (`X-Request-ID`), exporting `/metrics` and metrics dashboards.
