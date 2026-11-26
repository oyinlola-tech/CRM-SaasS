# ADR 0001: Polyglot, cell-aware monorepo

- Status: Accepted as target direction
- Date: 2026-11-26

## Context

The product brief targets a global multi-tenant CRM with transactional APIs, native clients, AI workloads, realtime communication, and tenant workload isolation. It proposes a polyglot stack and cell-based data plane.

## Decision

Use one monorepo organized by application, service, worker, shared package, infrastructure, database, and test ownership. Target Go for transactional business services, Python for AI, Elixir for realtime, Rust for specialized infrastructure, and TypeScript/Swift/Kotlin for clients. Keep cells as a placement and failure boundary in the architecture from the first deployable API.

Treat the technology list as a set of responsibility choices, not a mandate to deploy every system. PostgreSQL is the initial transactional source of truth. Add brokers, analytical/search/vector stores, and specialized runtimes when concrete requirements justify their operational cost.

## Consequences

- Shared contracts, ownership rules, and cross-language tooling need deliberate maintenance.
- A polyglot monorepo needs a top-level build system plus native language tools.
- Cell awareness and tenant context must cross API, database, events, and workflows.
- The scaffold does not establish production isolation, availability, or capacity; those require implementation and validation.
