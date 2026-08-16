from src.core.llm_gateway import LLMGateway


def test_llm_gateway_generation_and_cost_calculation():
    gateway = LLMGateway()
    res = gateway.generate(
        prompt="Explain RAG tri-factor evaluation metrics.",
        context=["Recall, MRR, Faithfulness, and Answer Relevance form the tri-factor evaluation suite."],
        model="gpt-4o"
    )
    
    assert "text" in res
    assert res["model_used"] in ["gpt-4o", "claude-3-5-sonnet", "llama-3-70b"]
    assert res["tokens"]["input"] > 0
    assert res["cost_usd"] >= 0.0
