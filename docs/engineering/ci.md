# Continuous integration and checks

The required `Validate` workflow runs on every pull request and push to `main`; it has separate jobs so a failure is attributable to a stack. Other workflows add native platform, container, contract, and security coverage. CI checks do not imply deployment or production readiness.

| Workflow/job                           | Coverage                                                                                                                                                                                                       |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Validate / repository`                | pnpm frozen install; Ansofra/structure rules; file/function length; health routes; dependency/config/documentation checks; secret-pattern scan; OpenAPI generation; tenancy checks; full Compose configuration |
| `Validate / go`                        | All 10 Go services: tests and `go vet`                                                                                                                                                                         |
| `Validate / python`                    | All 3 Python services: locked sync, pytest, Ruff, wheel build, Pyright                                                                                                                                         |
| `Validate / rust`                      | `mediaEngine`: format, tests, Clippy with warnings denied                                                                                                                                                      |
| `Validate / realtime`                  | Elixir dependency resolution, formatting, ExUnit, Credo                                                                                                                                                        |
| `Validate / web`                       | All pnpm workspaces: ESLint, TypeScript checks, tests, builds, Prettier check                                                                                                                                  |
| `Android`                              | Android app/shared KMP compile and unit tests, Android lint, Detekt, ktlint                                                                                                                                    |
| `iOS`                                  | XcodeGen, iOS simulator XCTest, SwiftLint, SwiftFormat                                                                                                                                                         |
| `Desktop`                              | Tauri frontend/native build, Rust format, tests, and Clippy                                                                                                                                                    |
| `Container build validation`           | Full Compose config and Docker image builds for all 15 backend services                                                                                                                                        |
| `Contracts`                            | OpenAPI TypeScript generation and drift check; Buf protobuf formatting and lint                                                                                                                                |
| `CodeQL`, `Semgrep`, `Security checks` | Static analysis, local secret pattern check, Rust dependency audit/license policy                                                                                                                              |
| `SBOM`                                 | SPDX dependency inventory artifact                                                                                                                                                                             |

The native jobs require macOS/Xcode or Android SDK and cannot be replaced by Linux-only checks. Workflow definitions live in `.github/workflows/`. CI does not deploy infrastructure. Review hosted check results on the pull request; a local check or workflow file alone is not evidence that a hosted run passed.

CodeQL uses source-only extraction for TypeScript and Python, the pinned Go toolchain for Go autobuild, an explicit Android Gradle build for Java/Kotlin, and the generated Xcode project plus iOS simulator test build for Swift. The pnpm workspace enforces a seven-day minimum release age; exact package-version exceptions are limited to reviewed versions already recorded in the lockfile.

## Local equivalents

Web `lint` runs ESLint and the package-level compiler checks; `typecheck` repeats TypeScript and adds Python Pyright as a separate typed-analysis gate. Run `make validate`, `make lint`, `make typecheck`, and `make format-check`. Use `make build` for web and backend builds. Native equivalents are `apps/android/gradlew assembleDebug testDebugUnitTest lint detekt ktlintCheck` with JDK 21, and the `ios.yml` commands on macOS. Desktop native compilation needs Tauri's Linux system libraries; `desktop.yml` installs them on its runner.
