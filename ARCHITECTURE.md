# Architecture at a glance

## System boundaries

The platform is intended to separate a control plane from data-plane cells. The control plane owns organization provisioning, plans, entitlements, placement, and platform administration. Cells own tenant business traffic and can scale or fail independently when the deployment architecture is eventually implemented. Current repository directories express ownership intent only; cells and cloud infrastructure are not running.

## Service ownership

- Go services own transactional CRM, identity, billing, integration ingress, messaging coordination, and domain APIs. PostgreSQL remains the source of truth.
- Python services own AI execution, knowledge/document processing, and analytics-specific application work.
- Rust `mediaEngine` is a specialized media processing boundary.
- Elixir `realtime` owns transient connections, presence, and live event fanout; durable business messages remain owned by domain services.
- Web, native mobile, and Tauri apps are clients. They cannot bypass domain authorization for writes.

The detailed mapping is in [service ownership](docs/architecture/serviceOwnership.md). API/event dependencies belong in contracts; one service never reads another service's database directly.

## Request and data rules

All tenant-owned work carries server-validated `organizationId`, `workspaceId`, and `cellId`. A client may choose a workspace only when membership and resource policy authorize it. Commands change state and queries read state. Routes/controllers adapt protocols; policies authorize; repository interfaces isolate persistence; repositories implement explicit SQL. Use tenant-aware foreign keys and transaction-scoped PostgreSQL RLS as defense in depth.

Asynchronous work carries validated tenant context and idempotency metadata. Durable state changes and event publication use a transactional outbox. Consumers tolerate retries and duplicate delivery. AI agents and integrations are scoped identities; each tool invocation is authorized and recorded before a domain command mutates state.

## Storage and infrastructure

PostgreSQL owns transactional records. Other stores have explicit secondary responsibilities: Valkey for ephemeral coordination, Kafka for durable streams, Temporal for durable workflows, SQS for queued tasks, ClickHouse for analytics, OpenSearch for text search, vector stores for retrieval, and S3-compatible object storage. Do not add every listed technology by default. Local Compose profiles are development dependencies; see [profile guide](docs/infrastructure/profiles.md).

## Current implementation state

Services currently expose health routes only. They have no domain schema, business API, authorization graph, tenant RLS enforcement, outbox, production integrations, or deployed cell control plane. Readiness is process-level. The architecture documents describe constraints for future work, not verified production behavior.

Read [architecture overview](docs/architecture/overview.md), [Ansofra standard](docs/architecture/ansofraStandard.md), [multi-tenancy](docs/architecture/multiTenancy.md), [event architecture](docs/architecture/eventArchitecture.md), and [workflow architecture](docs/architecture/workflowArchitecture.md) before making corresponding changes.
