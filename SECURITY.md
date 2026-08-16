# Enterprise Security Framework

## 1. Authentication & Authorization
- **OAuth2 & JWT**: All API requests require JWT bearer tokens carrying user identity, tenant association, and RBAC roles.
- **Tenant Isolation**: Row-Level Security (RLS) is enforced on all vector queries via payload filtering (`tenant_id == user.tenant_id`).

## 2. Encryption & Secrets
- **Data at Rest**: Vector payloads and metadata DB encrypted using AES-256.
- **Data in Transit**: TLS 1.3 mandated across all external API endpoints and internal inter-service gRPC communication.
- **Secrets Management**: Credentials injected via Kubernetes Secrets or AWS Secrets Manager; zero credentials in git.

## 3. Defense-in-Depth Guardrails
- **Pre-Retrieval**: Regex pattern matching and classifier filters block prompt injection attacks.
- **Post-Generation**: Automatic PII redaction (email, SSN) and grounding verification prevent data leakage and hallucinations.
