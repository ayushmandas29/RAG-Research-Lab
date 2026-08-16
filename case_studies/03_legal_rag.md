# System Design Case Study: Legal & Contract Analysis RAG

## 1. System Overview & Requirements
- **Goal**: Multi-document clause comparison, contract risk scoring, and precedent retrieval.
- **Constraints**: Multi-page document reasoning, strict version control, zero hallucination.

## 2. Architectural Design
- **Parent-Child Chunking**: Parent document context preserved while matching on fine-grained child clause chunks.
- **Cross-Encoder Reranking**: Re-ranks top-50 retrieved contract clauses to identify exact governing law and liability terms.
