# ADR-005: Multi-Provider LLM Gateway Architecture

## Context
Preventing single-vendor lock-in and handling model API outages gracefully.

## Decision
Build a provider-agnostic `LLMGateway` supporting OpenAI, Anthropic, Google Vertex AI, and local vLLM/Ollama endpoints with automated fallback routing and token cost tracking.
