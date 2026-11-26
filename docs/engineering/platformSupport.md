# Platform support and verification boundaries

| Platform                       | Project scaffold           | Automated CI                                        | Local limitation / scope                                                          |
| ------------------------------ | -------------------------- | --------------------------------------------------- | --------------------------------------------------------------------------------- |
| Go services                    | Yes                        | test, vet, Docker builds                            | Health-only starter behavior                                                      |
| Python services                | Yes                        | pytest, Ruff, Pyright, package build, Docker builds | Health-only starter behavior; optional ML/GPU extras are not installed by default |
| Rust media service             | Yes                        | fmt, test, Clippy, Docker build                     | Health-only starter behavior; optional features are not all compiled              |
| Elixir realtime                | Yes                        | format, ExUnit, Credo, Docker build                 | Health-only starter; socket joins fail closed                                     |
| Web apps                       | Yes                        | typecheck, lint, tests, builds, formatting          | Static probe proves artifact availability only                                    |
| Android + Kotlin Multiplatform | Yes                        | compile, unit tests, lint, Detekt, ktlint           | Requires JDK 21 and Android SDK locally                                           |
| iOS                            | Yes                        | simulator XCTest, SwiftLint, SwiftFormat on macOS   | Xcode is unavailable on Linux                                                     |
| Tauri desktop                  | Yes                        | frontend/native build, Rust tests/lints             | Requires platform WebKit/system libraries                                         |
| Local Compose dependencies     | Yes                        | compose config validation                           | CI does not start the full dependency profile                                     |
| AWS/Kubernetes deployments     | Documented boundaries only | No deployment job                                   | No cloud resources are provisioned                                                |

A green scaffold check verifies only the commands and behavior listed for that component. It does not establish security certification, performance, availability, DR, provider integration, or product correctness.
