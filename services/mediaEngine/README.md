# mediaEngine

**Status: INITIALIZED** — Rust/Axum health bootstrap. CPU-intensive media logic and FFmpeg integration are deferred.

Run `cargo run`; test with `cargo test`.

## Health probes

- `GET /health/live` reports process liveness.
- `GET /health/ready` reports starter readiness.

Both routes are covered by the service health tests. The current readiness handler is process-level only; it does not verify database, queue, model, or provider health.

The optional `sandbox` feature uses Wasmtime 50.0.2 or newer within the 50.x line. Optional SQLx support is limited to PostgreSQL; unused MySQL and SQLite drivers are disabled to reduce the dependency surface.
