# System overview

The platform separates a global control plane from cell-aware data planes. The control plane manages tenants, entitlements, and placement; the data plane owns CRM transactions. A tenant is an organization with multiple workspaces and scoped memberships. Client tenant identifiers are never sufficient authorization.

```mermaid
flowchart LR
  Clients --> Edge --> Placement[Cached cell placement]
  Placement --> Cell[Data plane cell]
  Cell --> Core[Go domain services]
  Core --> PG[(PostgreSQL source of truth)]
  Core --> Outbox[Transactional outbox]
  Outbox --> Kafka[Kafka when needed]
  Kafka --> Temporal[Durable workflows]
  Kafka --> AI[Python AI workers]
  Cell --> Phoenix[Realtime delivery]
  Cell --> Analytics[Analytics projections]
```

Start with one logical cell and a small number of deployables. Extract independently scalable services when workload or ownership boundaries justify it. Python AI, media processing, realtime traffic, analytics, imports, and campaigns have separate resource budgets from latency-sensitive CRM operations.

PostgreSQL is the initial transactional source of truth. Use explicit SQL, additive migrations, tenant-aware foreign keys, scoped transactions, and RLS as defense in depth. Search, vectors, cache, object storage, and analytics independently enforce tenant boundaries.

The initial technology direction is Go for transactional APIs, Rust for measured infrastructure work, Python for AI, Elixir for realtime, TypeScript for web, and native Swift/Kotlin for mobile. Kafka, Temporal, SQS, ClickHouse, OpenSearch, Qdrant, Kubernetes, and GPU hosting are adopted by workload profile rather than being required for core local development.

The proposed latency, availability, RPO, and RTO figures remain goals, not measured outcomes.
