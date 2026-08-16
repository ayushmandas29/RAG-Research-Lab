# RAG Tri-Factor Evaluation & Regression Suite

## 1. Evaluation Tri-Factor Metrics

```
                    ┌─────────────────────────┐
                    │   Retrieval Quality     │
                    │   - Recall@K            │
                    │   - MRR (Mean Rec. Rank)│
                    │   - nDCG                │
                    └────────────┬────────────┘
                                 │
         ┌───────────────────────┴───────────────────────┐
         ▼                                               ▼
┌─────────────────────────┐             ┌─────────────────────────┐
│   Generation Quality    │             │   Grounding & Citation  │
│   - Faithfulness        │             │   - Citation Accuracy   │
│   - Answer Relevance    │             │   - Grounding Score     │
└─────────────────────────┘             └─────────────────────────┘
```

## 2. Automated Quality Gate in CI/CD
During pull request builds, the pipeline runs `POST /api/v1/evaluate` against `data/golden_questions.json`.
If **Faithfulness $< 0.80$**, the CI pipeline automatically fails, preventing quality regressions from reaching production.
