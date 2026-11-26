# Repository engineering standard

This repository follows the Ansofra architecture documented in `docs/architecture/ansofraStandard.md`. Read `docs/architecture/overview.md` before changing cross-service behavior.

## Boundaries and layers

- Keep each deployable service organized in centralized Ansofra layers. Do not add competing feature-first `modules/` trees or duplicate controllers, validators, repositories, or service layers.
- Preserve dependency direction: routes and controllers adapt transport; validators and DTOs validate/map inputs; commands and queries own application operations; policies authorize; repository contracts isolate persistence; repository implementations own database access.
- Commands mutate state; queries are read-only. Inject dependencies through constructors and small consumer-owned interfaces. Keep application operations independent of HTTP frameworks and concrete providers.
- PostgreSQL is the source of truth for transactional CRM data. Use explicit SQL, migrations, tenant-aware relationships, and transactional outbox patterns where needed.
- Keep service ownership explicit. A service must not read another service's database directly.
- Prefer additive schema and contract changes. Do not rename/remove established layers without an ADR.

## Tenancy and security

- Every organization belongs to an infrastructure cell. Carry authenticated organization/workspace/cell context through applicable requests, jobs, events, and workflows.
- Never trust client-supplied tenant identifiers without authorization. Membership and resource policies are scoped to organization and workspace.
- Every tenant-owned record and asynchronous message must use validated tenant context.
- Treat AI agents and integrations as restricted service identities. Authorize every tool call independently and route writes through domain services with audit records.
- Fail closed on missing or ambiguous authorization. Do not hardcode secrets, disable security controls, or log credentials or private customer payloads.

## Implementation standards

- Keep business rules out of controllers and UI components. Avoid god files, unnecessary abstractions, duplicate provider implementations, and routine handlers that merely forward to existing commands/queries.
- Use provider adapters and contract-first APIs. Do not invent APIs or claim unfinished behavior is operational.
- Add dependencies only to components that need them. Optional infrastructure must be documented as optional and not required by core development.
- Keep filenames and functions idiomatic for their language; split files by responsibility, never numbered fragments.
- Add executable tests for new behavior, including negative authorization and tenant-isolation cases where relevant. Do not weaken tests to pass CI.
- Run the relevant formatter, linter, unit tests, and architecture checks. Report unrun checks honestly.
- Do not claim reliability, throughput, security, provider behavior, production readiness, or build success without evidence.

## Documentation and operations

- Update the owning service README, inventory, and architecture docs when ownership, dependencies, configuration, ports, migrations, or operations change.
- Use structured logs and trace context; keep high-cardinality tenant IDs out of metrics.
- Health endpoints must not reveal secrets. Readiness must reflect the dependencies needed for the operation being advertised.
- Do not provision paid cloud resources, deploy public infrastructure, or commit production credentials as part of local initialization.
