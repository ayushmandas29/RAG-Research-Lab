# ADR-002: Document Chunking & Parsing Strategy

## Context
Chunking directly impacts retrieval recall and precision. Fixed-size naive character splitting disrupts semantic boundaries, whereas document-structure-aware chunking preserves paragraph and table integrity.

## Decision
Adopt **Semantic Sliding-Window Chunking with Document Structure Awareness** (250–400 words per chunk with 50-word overlap), retaining parent document headers and table formatting.

## Tradeoffs
- Higher preprocessing complexity vs superior retrieval recall and lower context fragmentation.
