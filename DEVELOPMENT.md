# Development guide

## Prerequisites

Install the toolchains listed in [STACK.md](STACK.md): Node.js 26.13.1 with pnpm 12.23.0, Go 1.27.4, Rust 1.100.0, Python 3.15.2 with uv 0.13.10, and Elixir 1.20.5 with OTP 29. Android uses JDK 21.0.13 and the Android SDK; iOS requires macOS/Xcode. Docker 29.8.0 with Compose is used for local dependencies. `make bootstrap` installs the pinned Buf CLI used for Protobuf contract checks.

```sh
make doctor
make setup
```

`make setup` runs the doctor and the repository bootstrap script. Review `.env.example` and copy values into a local, untracked `.env` only when needed. The example values are for local development; never add real credentials.

## Daily commands

| Command                             | Purpose                                                         |
| ----------------------------------- | --------------------------------------------------------------- |
| `make dev-core`                     | Start PostgreSQL, Valkey, and object storage profile            |
| `make dev-messaging`                | Start core dependencies plus messaging profile                  |
| `make dev-ai`                       | Start core dependencies plus AI profile                         |
| `make dev-analytics`                | Start core dependencies plus analytics profile                  |
| `make dev-observability`            | Start local telemetry profile                                   |
| `make dev-full`                     | Start all optional local profiles                               |
| `make stop`                         | Stop Compose resources                                          |
| `make build`                        | Build backend and web packages                                  |
| `make build-mobile`                 | Build/check Android; reports iOS host availability              |
| `make format` / `make format-check` | Apply/check language formatters                                 |
| `make lint`                         | Run web, Python, Go, Rust, and Elixir linters                   |
| `make typecheck`                    | Run TypeScript and Python static typing                         |
| `make test-unit`                    | Run Go, Python, Rust, Elixir, and web unit tests                |
| `make check-health`                 | Verify all server/UI health probe declarations and tests        |
| `make validate`                     | Run repository checks and unit tests                            |
| `make test-performance`             | Run the k6 smoke script against a running API at `CRM_BASE_URL` |

The runtime integrations are not implemented by the health-only starters. Integration/performance tests requiring business API routes are not evidence of product behavior until those routes exist.

## Service development

Each service has an `AGENTS.md` and README describing ownership and its language-specific commands. Read root `AGENTS.md`, `docs/architecture/overview.md`, and `docs/architecture/ansofraStandard.md` before touching cross-service behavior. Keep code within existing centralized layers. Add explicit SQL and additive migrations for transactional data, validate trusted tenant context at service boundaries, and update the owning service README, contracts, inventory, and architecture documentation when responsibilities change.

Do not add infrastructure merely because a target architecture lists it. Keep optional dependency profiles separate and document why a workload needs them.

## Local infrastructure and health

See [Compose profiles](docs/infrastructure/profiles.md) and [health probes](docs/engineering/healthChecks.md). Health endpoints must not expose credentials or tenant payloads. Readiness may include only dependencies the service truly checks; current starter readiness is process-level and should be upgraded alongside future dependencies.

## Troubleshooting

- Run `make doctor` to see missing or incompatible local tools.
- If pnpm reports an unapproved native build, review `pnpm-workspace.yaml`; only explicitly allowed build scripts should run.
- Android uses the checked-in Gradle wrapper and JDK 21; the system Gradle version is irrelevant.
- iOS cannot be built on Linux; use the macOS CI job or a supported macOS/Xcode host.
- If Compose reports occupied ports or insufficient disk, stop only this repository's profiles with `make stop` and retry the required profile.
