# System Design Case Study: High-Scale Customer Support RAG

## 1. System Overview & Requirements
- **Goal**: Real-time agent assistance and self-service deflection for 500,000+ support tickets/day.
- **Constraints**: Sub-500ms P95 latency, 99.99% availability, automatic sync with Zendesk/Jira.

## 2. Architectural Design
- **Semantic Caching Layer**: Redis semantic cache intercepts 45% of incoming user tickets.
- **Asynchronous Ingestion**: Kafka event bus ingests support ticket updates in real time.
