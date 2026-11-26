# Contributing

## Before changing code

Read root `AGENTS.md`, the owning service/app README and `AGENTS.md`, and the relevant architecture documents. For cross-service work, read `docs/architecture/overview.md`, service ownership, and the relevant event/API contract first. Preserve existing ownership and use additive schema/contract changes unless an approved ADR says otherwise.

## Engineering requirements

- Keep Ansofra layer and dependency direction. Controllers adapt transport; validators/DTOs map input; commands and queries own application operations; policies authorize; repository interfaces isolate persistence; implementations own SQL.
- Use explicit SQL, tenant-aware relationships, PostgreSQL migrations, transaction-scoped tenant context, and an outbox for durable cross-service events.
- Validate `organizationId`, `workspaceId`, and `cellId` from authenticated context. Add negative authorization and tenant-isolation tests for tenant-owned behavior.
- Treat integrations and agents as scoped identities; route writes through domain commands and audit them.
- Add dependencies only where needed; keep optional infrastructure optional.
- Keep tests executable and meaningful. Do not weaken checks or describe planned behavior as implemented.
- Update service docs, contracts, architecture, health/readiness behavior, inventory, and root docs when a change affects them.

## Before opening a pull request

Run relevant checks and include their results. At minimum, run `make format-check`, `make lint`, `make typecheck`, `make check-health`, `make check-architecture`, and affected tests. For broad changes use `make validate`. Native platform jobs may need macOS or Android SDK; identify checks that could not run locally.

Pull requests should state purpose, affected ownership boundaries, security/tenancy implications, configuration or migration changes, verification commands and outcomes, and operational risks. Do not include secrets or customer data in logs, fixtures, screenshots, or telemetry.
