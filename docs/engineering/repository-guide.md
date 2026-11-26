# Repository guide

## Directory ownership

`apps/` contains user-facing applications; `services/` contains deployable API/domain boundaries; `workers/` contains asynchronous consumers. `packages/` holds versioned contracts and reusable libraries. `infrastructure/` contains deployment and cloud definitions. `databases/` contains schema, migrations, and projection definitions. `tests/` is for cross-boundary suites.

The initial directory map includes future product areas. Service directories use the standard layout and language manifests, but remain implementation-free until work starts.

## Language boundaries

- Go owns transactional domain behavior and public/internal APIs.
- Python owns AI, evaluation, and document intelligence workloads.
- Rust is for measured performance-sensitive or sandboxed infrastructure.
- Elixir owns realtime connections and ephemeral collaboration state.
- TypeScript owns web applications, design system, and browser SDKs.
- Swift and Kotlin own native client experiences; share mobile logic only where it preserves native UX.

## Build and contracts

Bazel is the planned top-level build/test orchestrator. Each real package should have a native manifest and a Bazel target when introduced. OpenAPI and Protocol Buffers are contract sources; generated artifacts should be reproducible and checked in only under an explicit repository convention. Avoid hand-maintained duplicate API schemas.
