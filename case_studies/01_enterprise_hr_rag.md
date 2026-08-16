# System Design Case Study: Enterprise HR & Employee Benefits RAG

## 1. System Overview & Requirements
- **Goal**: Provide automated, accurate employee policy & benefits answers across 50,000+ staff.
- **Constraints**: Strict PII compliance (HIPAA, GDPR), department-level permission boundaries, zero hallucination tolerance for medical policy rules.

## 2. Architectural Design
```mermaid
graph TD
    Employee([Employee]) --> HRGateway[HR Portal API]
    HRGateway --> AuthZ[RBAC / Department Filter]
    AuthZ --> RAGEngine[Enterprise RAG Engine]
    RAGEngine --> HRVectorDB[(HR Vector DB)]
    RAGEngine --> LLM[LLM Gateway + PII Redactor]
    LLM --> VerifiedAnswer[Verified Benefits Response]
```

## 3. Key Components & Implementation
- **RBAC Filtering**: Metadata tags include `department: [hr, sales, eng]` and `access_level: tier-1`.
- **PII Scrubbing**: Pre-generation and post-generation regex filters redact employee SSNs, insurance IDs, and medical record numbers.

## 4. Scaling & Failure Modes
- **Cache Hit Ratio**: 68% of common queries ("How many PTO days do I get?", "Dental insurance coverage") served via semantic cache.
- **Fallback**: Direct connection to HR Helpdesk ticketing system when grounding score $< 0.75$.
