# Technology stack and toolchain

The versions below are repository targets or versions observed during Phase Zero. CI setup actions define the supported CI versions. Local patch versions can differ; run `make doctor` for installed tool availability.

| Component        | Repository target                           | Verification / notes                                                                |
| ---------------- | ------------------------------------------- | ----------------------------------------------------------------------------------- |
| Go               | 1.27.4                                      | 10 services; Go modules/workspace; explicit Chi/pgx/sqlc direction                  |
| Rust / Cargo     | 1.100.0 (pinned in `rust-toolchain.toml`)   | `mediaEngine` and Tauri native shell                                                |
| Python           | 3.15.2; uv 0.13.10                          | 3 FastAPI services; uv lockfiles; optional AI/ML dependencies separate              |
| Node.js          | 26.13.1; pnpm 12.23.0                       | pnpm workspace; Next.js, React/Vite, Preact/Vite                                    |
| Elixir / OTP     | 1.20.5 / 29.0                               | Phoenix, Bandit, Mix lockfile                                                       |
| Swift / Xcode    | Swift 6.4.2 on Linux; no Xcode              | SwiftUI, Swift Package Manager, XcodeGen; iOS simulator builds need macOS/Xcode     |
| Kotlin / Android | JDK 21.0.13, Gradle wrapper 8.14.3          | Android Gradle Plugin and Compose pinned in catalog; requires Android SDK           |
| Bazel            | 9.3.3 (`.bazelversion`, repository wrapper) | Bzlmod metadata exists; full cross-language Bazel targets are not yet authoritative |
| Docker           | 29.8.0 client/server                        | Docker Compose is used for local dependencies and profile validation                |

| Docker Compose   | Docker Compose v2                            | Validates local profiles; not required for language unit tests                      |

## Dependency management

- JavaScript/TypeScript: `pnpm-lock.yaml` and workspace catalog/configuration.
- Go: per-service `go.mod`/`go.sum`, with `go.work` for Go service development.
- Python: per-service `uv.lock`; Python 3.15.2 and uv 0.13.10; heavyweight model and document groups remain optional.
- Rust: per-project Cargo lockfiles where committed.
- Elixir: `mix.lock`.
- iOS: Swift Package Manager manifest; native resolution/build is performed on macOS CI.
- Android: Gradle wrapper and version catalog.

Use lockfile-enforcing CI commands. Avoid broad upgrades in feature changes; update a lockfile together with the owning manifest and verification.

## Runtime boundaries

PostgreSQL owns transactional records. Valkey is cache/ephemeral coordination, Kafka durable event streaming, Temporal durable workflows, SQS queued work, ClickHouse analytics, OpenSearch text search, pgvector/Qdrant semantic retrieval, and S3-compatible storage objects. These responsibilities are architectural choices, not a statement that every dependency is deployed or connected. See `docs/infrastructure/profiles.md` and `docs/architecture/overview.md`.
