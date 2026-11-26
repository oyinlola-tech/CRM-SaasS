# webhookGateway

**Status: INITIALIZED** — minimal Go HTTP bootstrap using Chi with liveness/readiness endpoints and graceful shutdown. No CRM business operations are implemented.

Run `go run ./cmd/api` (default `:8080`; configure with `HTTP_ADDRESS`). Test with `go test ./...`.

## Health probes

- `GET /health/live` reports process liveness.
- `GET /health/ready` reports starter readiness.

Both routes are covered by the service health tests. The current readiness handler is process-level only; it does not verify database, queue, model, or provider health.
