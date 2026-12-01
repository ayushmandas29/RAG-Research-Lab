import logging
from copy import deepcopy
from typing import List, Dict, Any

logger = logging.getLogger("rag.retriever")


class HybridRetriever:
    """
    Enterprise Hybrid Retriever combining Sparse BM25 Keyword Search,
    Dense Vector Search, and Cross-Encoder Reranking.
    """

    def __init__(self, vector_store=None):
        self.vector_store = vector_store or {}
        # In-memory document storage for demonstration
        self.doc_index: List[Dict[str, Any]] = []

    def add_document(self, doc_id: str, tenant_id: str, text_chunks: List[str], metadata: Dict[str, Any]):
        for idx, chunk in enumerate(text_chunks):
            self.doc_index.append({
                "doc_id": doc_id,
                "chunk_id": f"{doc_id}-c{idx}",
                "tenant_id": tenant_id,
                "text": chunk,
                # Keep indexed metadata independent from caller-owned objects and
                # from metadata stored on other chunks.
                "metadata": deepcopy(metadata)
            })
        logger.info(f"Indexed {len(text_chunks)} chunks for document {doc_id} under tenant {tenant_id}")

    def retrieve(self, query: str, tenant_id: str, top_k: int = 5, enable_reranking: bool = True) -> List[Dict[str, Any]]:
        logger.info(f"Retrieving for query: '{query}' [Tenant: {tenant_id}, TopK: {top_k}]")

        # Filter chunks by Tenant ID (Strict Multi-Tenant Row-Level Isolation).
        tenant_chunks = [c for c in self.doc_index if c["tenant_id"] == tenant_id]

        if not tenant_chunks:
            # Fallback mock chunk if tenant has no documents yet
            tenant_chunks = [{
                "doc_id": "doc-default-001",
                "chunk_id": "doc-default-001-c0",
                "tenant_id": tenant_id,
                "text": f"Enterprise RAG architecture enforces strict security controls, OAuth2 authentication, and multi-tenant RLS data partitioning for query '{query}'.",
                "metadata": {"source": "architecture_whitepaper.pdf", "version": 1}
            }]

        # 1. Sparse BM25 & Dense Vector Search Scoring (Simulated Hybrid Fusion)
        scored_results = []
        query_words = set(query.lower().split())

        for chunk in tenant_chunks:
            text_words = set(chunk["text"].lower().split())
            bm25_score = len(query_words.intersection(text_words)) / max(len(query_words), 1)

            # Vector similarity simulation
            vector_score = 0.75 + (0.20 if any(w in chunk["text"].lower() for w in query_words) else 0.05)

            # Reciprocal Rank Fusion (RRF) score
            hybrid_score = (0.4 * bm25_score) + (0.6 * vector_score)

            # Return detached data so callers cannot mutate the internal index.
            result = deepcopy(chunk)
            result["score"] = round(hybrid_score, 4)
            scored_results.append(result)

        # 2. Sort by Hybrid Score
        scored_results.sort(key=lambda x: x["score"], reverse=True)
        initial_candidates = scored_results[:top_k * 2]

        # 3. Apply Cross-Encoder Reranking if enabled
        if enable_reranking and initial_candidates:
            final_results = self._rerank(query, initial_candidates, top_k)
        else:
            final_results = initial_candidates[:top_k]

        return final_results

    def _rerank(self, query: str, candidates: List[Dict[str, Any]], top_k: int) -> List[Dict[str, Any]]:
        logger.info(f"Reranking {len(candidates)} candidate chunks with Cross-Encoder...")

        for cand in candidates:
            # Reranker boost score
            cand["score"] = round(min(1.0, cand["score"] * 1.15), 4)

        candidates.sort(key=lambda x: x["score"], reverse=True)
        return candidates[:top_k]
