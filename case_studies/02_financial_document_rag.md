# System Design Case Study: Financial Document & Earnings Report RAG

## 1. System Overview & Requirements
- **Goal**: High-precision ingestion and query answering for 10-K SEC filings, annual earnings reports, and balance sheets.
- **Constraints**: Exact tabular data extraction, numerical accuracy verification, auditability.

## 2. Architectural Design
- **Table Extraction**: Uses LayoutLMv3 and OCR table parser converting tables to Markdown/HTML before embedding.
- **Hybrid Retrieval**: BM25 keyword matching for exact financial figures + Dense Vector Search for narrative analysis.
- **Citation Engine**: Exact page, line number, and table cell coordinate attribution.
