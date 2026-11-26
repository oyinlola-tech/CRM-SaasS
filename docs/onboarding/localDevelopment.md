# Local development

## Prerequisites

Node.js 24+, pnpm 11, Go 1.26, Rust stable, Python 3.14 with uv, Elixir/OTP, Docker Compose. Android requires Android Studio and a supported Android SDK. iOS requires macOS and Xcode.

Run `make doctor`, `make setup`, then `make dev-core`. Copy `.env.example` to a local `.env` only if needed. Start optional profiles with `make dev-messaging`, `make dev-ai`, `make dev-analytics`, `make dev-observability`, or `make dev-full`. Stop containers with `make stop`.
