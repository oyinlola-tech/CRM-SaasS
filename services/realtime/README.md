# realtime

**Status: INITIALIZED** — Phoenix/Bandit owns live transport, presence, and transient event fanout. Durable CRM records remain owned by domain services. The starter denies unauthenticated socket/channel joins; tenant authentication is not implemented yet.

Run `mix deps.get`, `mix phx.server` (or `mix run --no-halt`), and `mix test`. Formatting and lint checks are `mix format --check-formatted` and `mix credo`.

## Health probes

- `GET /health/live` reports that the process can serve HTTP.
- `GET /health/ready` reports starter readiness.

Both endpoints are tested by `test/realtime/router_test.exs`. The current readiness route does not check external dependencies because none are configured. Do not use it as production dependency readiness evidence.
