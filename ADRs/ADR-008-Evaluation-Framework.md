# ADR-008: Automated Continuous RAG Evaluation in CI/CD

## Context
Preventing regressions in retrieval recall, faithfulness, or grounding when updating prompts, models, or chunking configurations.

## Decision
Run an automated evaluation suite against a curated `golden_questions.json` dataset during CI pipeline execution, blocking deployment if Faithfulness drops below 0.80.
