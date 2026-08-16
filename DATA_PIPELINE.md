# Document Ingestion & Data Engineering Pipeline

## 1. Ingestion Pipeline Flow

```mermaid
graph TD
    File[Multi-Format Upload] --> Reader[File Parser: PDF, DOCX, CSV, HTML]
    Reader --> Quality[Quality Validator]
    Quality -->|Pass| Deduplication{Check SHA-256 Checksum}
    Quality -->|Fail| DLQ[Dead Letter Queue / Quarantine]
    Deduplication -->|Unique| Chunker[Semantic Window Chunker]
    Deduplication -->|Duplicate| Versioner[Bump Version Counter]
    Chunker --> Embedder[Vector Embedding Engine]
    Embedder --> VectorDB[(Qdrant Vector DB)]
    Chunker --> Lineage[(Lineage Metadata Store)]
```

## 2. Supported Document Formats
- **PDF & Scanned Documents**: Tesseract OCR fallback for scanned images.
- **Structured Documents**: CSV and JSON tabular parsing.
- **Unstructured Text**: Markdown, HTML, and Microsoft Word DOCX files.
