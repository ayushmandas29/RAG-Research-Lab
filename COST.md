# RAG Cost Engineering & Optimization Model

## 1. Unit Cost Breakdown per Request
- **Embedding Cost**: ~1,500 input tokens $\times \$0.00002 / 1\text{k} = \$0.00003$
- **Vector DB Search**: ~$\$0.00010$ (Qdrant cluster operational allocation)
- **LLM Context & Generation**:
  - Input (800 prompt tokens + 1,200 context tokens = 2,000 tokens): $2.0 \times \$0.005 / 1\text{k} = \$0.01000$
  - Output (150 completion tokens): $0.15 \times \$0.015 / 1\text{k} = \$0.00225$
- **Total Uncached Cost per Query**: **~$\$0.01238$**

## 2. Cost Reduction Strategies
- **Semantic Caching**: Achieves 40-60% cache hit rate, reducing cost per query to **~$\$0.00495$**.
- **Model Routing**: Routes simple queries to smaller local/cheaper models (Llama-3-70B), reducing LLM costs by **70%**.
