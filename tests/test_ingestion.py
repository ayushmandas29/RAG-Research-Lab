from src.pipeline.ingestor import DocumentIngestionEngine


def test_document_quality_and_ingestion():
    engine = DocumentIngestionEngine()
    
    # Valid document
    ok, result = engine.process_document(
        title="Architecture Guide",
        content="Enterprise RAG architectures use hybrid retrieval combining BM25 keyword matching and dense vector embeddings.",
        tenant_id="tenant-test"
    )
    assert ok is True
    assert result["status"] == "indexed"
    assert result["chunks_created"] == 1

    # Empty document failure
    ok_empty, res_empty = engine.process_document(
        title="Empty File",
        content="",
        tenant_id="tenant-test"
    )
    assert ok_empty is False
    assert "Empty or blank document" in str(res_empty)
