from src.eval.evaluator import RAGEvaluator


def test_evaluation_pipeline_and_metrics():
    evaluator = RAGEvaluator()
    
    def dummy_rag(query: str, tenant_id: str):
        return {
            "answer": f"Enterprise RAG answer for query: {query}",
            "citations": [{"document_id": "doc-sec-001", "text_snippet": "security mechanisms row-level security OAuth2"}]
        }

    results = evaluator.evaluate_pipeline(dummy_rag)
    assert "eval_id" in results
    assert results["total_questions"] >= 1
    assert 0.0 <= results["faithfulness_score"] <= 1.0
    assert isinstance(results["passed_ci_threshold"], bool)
