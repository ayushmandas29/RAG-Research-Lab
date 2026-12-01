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


def test_retrieve_returns_empty_list_when_tenant_has_no_documents():
    retriever = HybridRetriever()

    results = retriever.retrieve("enterprise architecture", tenant_id="tenant-with-no-data")

    assert results == []


def test_retrieve_does_not_return_another_tenants_documents_when_empty():
    retriever = HybridRetriever()
    retriever.add_document(
        doc_id="doc-tenant-a",
        tenant_id="tenant-a",
        text_chunks=["Private project details for tenant A."],
        metadata={"source": "private.pdf"}
    )

    results = retriever.retrieve("private project details", tenant_id="tenant-b")

    assert results == []
