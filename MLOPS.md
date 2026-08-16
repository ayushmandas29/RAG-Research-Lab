# RAG MLOps & Experiment Tracking Framework

## 1. Lineage & Metadata Tracking
Every RAG response tracks the entire execution lineage:
`Answer -> Prompt Version -> LLM Model -> Reranker -> Chunk ID -> Embedding Model -> Document Version -> Raw Checksum`

## 2. Reproducibility Standard
Each experiment record contains:
- `experiment_id`
- `git_commit_sha`
- `embedding_model`
- `chunking_strategy`
- `retriever_type`
- `reranker_model`
- `llm_model`
- `eval_scores` (Recall, Faithfulness)
