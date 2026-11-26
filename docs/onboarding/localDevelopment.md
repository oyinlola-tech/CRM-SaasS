# Local development

## Prerequisites

Node.js 26.13.1, pnpm 12.23.0, Go 1.27.4, Rust 1.100.0, Python 3.15.2 with uv 0.13.10, Elixir 1.20.5 with OTP 29, and Docker 29.8.0 with Compose. Android requires Java 21.0.13, Android Studio, and a supported Android SDK. iOS requires macOS and Xcode; the Linux toolchain uses Swift 6.4.2.

Run `make doctor`, `make setup`, then `make dev-core`. Copy `.env.example` to a local `.env` only if needed. Start optional profiles with `make dev-messaging`, `make dev-ai`, `make dev-analytics`, `make dev-observability`, or `make dev-full`. Stop containers with `make stop`.
