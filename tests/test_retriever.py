from src.core.retriever import HybridRetriever


def test_hybrid_retrieval_and_tenant_isolation():
    retriever = HybridRetriever()

    # Add chunks for Tenant A
    retriever.add_document(
        doc_id="doc-tenant-a",
        tenant_id="tenant-a",
        text_chunks=["Tenant A secret project details on cloud storage."],
        metadata={"source": "a.pdf"}
    )

    # Add chunks for Tenant B
    retriever.add_document(
        doc_id="doc-tenant-b",
        tenant_id="tenant-b",
        text_chunks=["Tenant B financial statements and quarterly report."],
        metadata={"source": "b.pdf"}
    )

    # Query as Tenant A -> should NOT retrieve Tenant B data
    results_a = retriever.retrieve("financial report", tenant_id="tenant-a", top_k=5)
    for result in results_a:
        assert result["tenant_id"] == "tenant-a"
        assert "Tenant B" not in result["text"]


def test_indexed_metadata_is_detached_from_input_and_between_chunks():
    retriever = HybridRetriever()
    metadata = {"source": "report.pdf", "details": {"classification": "internal"}}

    retriever.add_document(
        doc_id="doc-metadata",
        tenant_id="tenant-a",
        text_chunks=["first chunk", "second chunk"],
        metadata=metadata
    )

    metadata["details"]["classification"] = "public"
    results = retriever.retrieve("chunk", tenant_id="tenant-a", top_k=5, enable_reranking=False)

    assert len(results) == 2
    assert all(result["metadata"]["details"]["classification"] == "internal" for result in results)

    results[0]["metadata"]["details"]["classification"] = "modified by caller"
    assert results[1]["metadata"]["details"]["classification"] == "internal"


def test_retrieval_metadata_is_detached_from_internal_index():
    retriever = HybridRetriever()
    retriever.add_document(
        doc_id="doc-metadata",
        tenant_id="tenant-a",
        text_chunks=["private project details"],
        metadata={"source": "private.pdf", "tags": ["internal"]}
    )

    first_results = retriever.retrieve("private project", tenant_id="tenant-a", enable_reranking=False)
    first_results[0]["metadata"]["tags"].append("caller-change")

    second_results = retriever.retrieve("private project", tenant_id="tenant-a", enable_reranking=False)

    assert second_results[0]["metadata"]["tags"] == ["internal"]
