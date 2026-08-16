# ADR-006: Containerized Cloud-Neutral Deployment Strategy

## Context
Deploying RAG pipelines seamlessly across AWS, Azure, GCP, and on-premises environments.

## Decision
Utilize Docker containers orchestrated via Kubernetes (EKS / AKS / GKE) with Helm charts and cloud-agnostic object storage (S3 API compatibility).
