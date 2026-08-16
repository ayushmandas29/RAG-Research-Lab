import logging
from datetime import datetime
from typing import Dict, Any, List

logger = logging.getLogger("rag.versioning")


class LineageTracker:
    """
    MLOps Document & Index Versioning Tracker.
    Maintains provenance linking Generated Answer -> Chunk ID -> Document ID -> Checksum.
    """

    def __init__(self):
        self.lineage_db: List[Dict[str, Any]] = []

    def record_ingestion(
        self,
        doc_id: str,
        version: int,
        checksum: str,
        tenant_id: str,
        chunk_count: int,
        embedding_model: str,
        chunking_strategy: str
    ) -> Dict[str, Any]:
        record = {
            "doc_id": doc_id,
            "version": version,
            "checksum": checksum,
            "tenant_id": tenant_id,
            "chunk_count": chunk_count,
            "embedding_model": embedding_model,
            "chunking_strategy": chunking_strategy,
            "indexed_at": datetime.utcnow().isoformat()
        }
        self.lineage_db.append(record)
        logger.info(f"Recorded lineage provenance for doc '{doc_id}' v{version}")
        return record

    def get_lineage(self, doc_id: str) -> List[Dict[str, Any]]:
        return [r for r in self.lineage_db if r["doc_id"] == doc_id]
