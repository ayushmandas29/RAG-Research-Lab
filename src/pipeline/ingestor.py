import uuid
import logging
from datetime import datetime
from typing import Dict, Any, List, Tuple
from src.core.quality import DataQualityValidator
from src.pipeline.versioning import LineageTracker

logger = logging.getLogger("rag.ingestor")


class DocumentIngestionEngine:
    """
    Production Document Ingestion Pipeline processing multi-format documents,
    extracting text, semantic chunking, enriching metadata, and recording lineage.
    """

    def __init__(self, quality_validator: DataQualityValidator = None, lineage_tracker: LineageTracker = None):
        self.validator = quality_validator or DataQualityValidator()
        self.lineage = lineage_tracker or LineageTracker()
        self.documents_store: Dict[str, Dict[str, Any]] = {}

    def process_document(
        self,
        title: str,
        content: str,
        tenant_id: str,
        doc_type: str = "pdf",
        author: str = "system",
        metadata: Dict[str, Any] = None
    ) -> Tuple[bool, Dict[str, Any]]:
        metadata = metadata or {}
        
        # 1. Quality Validation & Checksum Computation
        is_valid, errors, checksum = self.validator.validate_document(content, title, metadata)
        if not is_valid:
            return False, {"error": "Data quality validation failed", "details": errors}

        # 2. Assign or bump document version
        existing_doc = self._find_by_checksum(checksum, tenant_id)
        if existing_doc:
            doc_id = existing_doc["document_id"]
            version = existing_doc["version"] + 1
            logger.info(f"Updating existing document '{doc_id}' to version {version}")
        else:
            doc_id = f"doc-{uuid.uuid4().hex[:8]}"
            version = 1

        # 3. Text Parsing & Semantic Chunking
        chunks = self._chunk_content(content, chunk_size=300, overlap=50)

        # 4. Lineage Registration
        lineage_record = self.lineage.record_ingestion(
            doc_id=doc_id,
            version=version,
            checksum=checksum,
            tenant_id=tenant_id,
            chunk_count=len(chunks),
            embedding_model="text-embedding-3-small",
            chunking_strategy="semantic-sliding-window"
        )

        doc_record = {
            "document_id": doc_id,
            "tenant_id": tenant_id,
            "title": title,
            "content": content,
            "doc_type": doc_type,
            "author": author,
            "checksum": checksum,
            "version": version,
            "chunks": chunks,
            "metadata": metadata,
            "lineage": lineage_record,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.documents_store[doc_id] = doc_record
        logger.info(f"Successfully processed document '{doc_id}' (v{version}) with {len(chunks)} chunks.")

        return True, {
            "document_id": doc_id,
            "tenant_id": tenant_id,
            "title": title,
            "checksum": checksum,
            "chunks_created": len(chunks),
            "version": version,
            "status": "indexed",
            "timestamp": doc_record["timestamp"]
        }

    def _chunk_content(self, content: str, chunk_size: int = 300, overlap: int = 50) -> List[str]:
        words = content.split()
        if len(words) <= chunk_size:
            return [content]

        chunks = []
        start = 0
        while start < len(words):
            end = start + chunk_size
            chunk_text = " ".join(words[start:end])
            chunks.append(chunk_text)
            start += (chunk_size - overlap)
        return chunks

    def _find_by_checksum(self, checksum: str, tenant_id: str) -> Dict[str, Any]:
        for doc in self.documents_store.values():
            if doc["checksum"] == checksum and doc["tenant_id"] == tenant_id:
                return doc
        return None
