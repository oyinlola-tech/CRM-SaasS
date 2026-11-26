# CRM Platform

A polyglot monorepo foundation for a global, AI-native, multi-tenant CRM and business automation platform. The repository separates platform control operations from cell-aware business data planes and assigns each service a clear owner.

## Current status

This is a Phase Zero initialization repository. It contains language and application starters, service health probes, contracts, local development profiles, architecture rules, and CI workflows. It does not contain CRM workflows, production authentication, tenant data operations, payment processing, customer messaging integrations, or deployment automation. Health routes report process/application availability only; readiness does not imply that future database, queue, model, or provider dependencies are operational.

See [Phase Zero report](docs/engineering/phaseZeroReport.md), [initialization inventory](docs/engineering/initializationInventory.json), and [support matrix](docs/engineering/platformSupport.md) for verified and blocked work.

## Quick start

Requirements: Git, Node.js 26.13.1, pnpm 12.23.0, Go 1.27.4, Rust 1.100.0, Python 3.15.2 with uv 0.13.10, Elixir 1.20.5 with OTP 29, Java 21.0.13 and Android SDK for Android, plus Docker 29.8.0 with Compose for local infrastructure. Native iOS builds require macOS and Xcode. `make doctor` reports missing local tools.

```sh
make doctor
make setup
make dev-core
```

Open another terminal and run `make test-unit` for the language starter tests. Stop local containers with `make stop`. Optional Compose profiles are described in [local infrastructure](docs/infrastructure/profiles.md). `make dev-full` starts more dependencies and needs sufficient disk, memory, and ports.

## Validation commands

```sh
make format-check
make lint
make typecheck
make check-health
make check-architecture
make test-contracts test-tenancy test-unit
make validate
```

`make validate` covers architecture and structure, source limits, health probe coverage, dependency/configuration/docs checks, contract generation, tenancy guard checks, and unit tests. `make build` builds backend and web packages. `make build-mobile` runs available Android checks and reports native iOS platform constraints. CI has dedicated jobs for web, backend languages, Android, iOS, Tauri desktop, containers, contracts, dependency/security checks, and static analysis. See [CI and checks](docs/engineering/ci.md) for the exact matrix and local equivalents.

## Repository map

- `apps/` — Next.js website and booking, React dashboard/admin/portal, Preact chat widget, iOS, Android, and Tauri desktop.
- `services/` — 10 Go services, 3 Python services, Rust media engine, and Elixir realtime service.
- `workers/` — reserved ownership boundaries for separately scaled asynchronous consumers; no worker behavior is implemented yet.
- `packages/` — OpenAPI contracts, generated TypeScript contract, design system, SDK foundations, Kotlin Multiplatform shared code.
- `databases/` — PostgreSQL migrations/schema ownership and future analytical/search/vector assets.
- `infrastructure/` — Compose development dependencies and documented future deployment boundaries.
- `tests/` — architecture, tenancy, contract, integration, performance, chaos, and AI evaluation checks.
- `docs/` — architecture, operations, security, onboarding, engineering evidence, and support policy.
- `scripts/` — bootstrap, development helpers, and repository validation.

## Architecture rules

- PostgreSQL is the source of truth for transactional CRM data. Services use explicit SQL and migrations.
- Every tenant operation, record, event, and workflow uses validated `organizationId`, `workspaceId`, and `cellId` context. Never authorize from client-supplied tenant IDs.
- Each service owns its database and contracts. Cross-service access goes through APIs or events, not another service's tables.
- Ansofra centralized layers enforce transport → DTO/validation → command/query → policy → repository contract → persistence direction. Commands mutate; queries read.
- AI agents and integrations are restricted identities. Domain writes pass authorization and produce audit records.
- Optional infrastructure is selected by workload and remains disabled unless requested. A directory is not a deployment.

Read [architecture overview](docs/architecture/overview.md), [Ansofra standard](docs/architecture/ansofraStandard.md), and [service ownership](docs/architecture/serviceOwnership.md) before changing cross-service behavior.

## Documentation index

- [Development setup and command reference](DEVELOPMENT.md)
- [Contributing and pull request requirements](CONTRIBUTING.md)
- [Technology stack and toolchain](STACK.md)
- [Security boundaries](SECURITY.md)
- [Architecture](ARCHITECTURE.md)
- [Roadmap and scope](ROADMAP.md)
- [Initialization report](docs/engineering/phaseZeroReport.md)
- [CI matrix](docs/engineering/ci.md)
- [Health probes](docs/engineering/healthChecks.md)
- [Local development guide](docs/onboarding/localDevelopment.md)
