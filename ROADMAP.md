# Roadmap

This roadmap describes decision gates; it does not claim that a phase is delivered.

## Phase Zero — repository foundation

Initialize service/app boundaries, Ansofra layers, toolchains and lockfiles, health probes, contracts, local dependency profiles, architecture documentation, and CI coverage. The current evidence is in [Phase Zero report](docs/engineering/phaseZeroReport.md) and [support matrix](docs/engineering/platformSupport.md).

## Phase One — safe first transactional workflow

Before adding a customer workflow:

1. Approve the CRM domain model, organization/workspace membership model, cell placement, and authorization policy in ADRs.
2. Implement authenticated context derivation and deny-by-default resource policies.
3. Add additive PostgreSQL migrations, tenant-aware foreign keys, RLS roles/policies, transaction-scoped tenant context, and cross-tenant negative tests.
4. Select one owned vertical slice (for example contact creation) with explicit API contract, commands/queries, repository SQL, audit record, and outbox event.
5. Make readiness checks reflect only required dependencies and add integration checks against disposable services.
6. Run threat modeling and realistic load tests before publishing reliability or capacity objectives.

## Later expansion gates

Add billing, communications, automation, AI agents, analytics/search, offline sync, and enterprise cell isolation only after their owners, data classification, authorization, failure handling, tenant fairness, operations, and success measures are documented and tested. Introduce dedicated infrastructure based on measured workload and operational need.
