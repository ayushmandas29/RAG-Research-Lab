# RAG System Versioning Specification

## Versioning Model
1. **Document Versioning**: Tracked via `version` integer incremented upon checksum match update.
2. **Embedding Model Versioning**: Tagged with embedding provider and model string (e.g. `text-embedding-3-small-v1`).
3. **Index Versioning**: Vector collection named with version suffix (e.g. `qdrant_collection_v2`).
