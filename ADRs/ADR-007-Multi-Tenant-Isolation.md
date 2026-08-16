# ADR-007: Multi-Tenant Data Isolation Strategy

## Context
Preventing cross-tenant data leakage in shared vector indices and metadata stores.

## Decision
Mandate metadata payload filtering (`tenant_id == request.tenant_id`) enforced at the database abstraction layer, backed by tenant-specific encryption keys for enterprise tiers.
