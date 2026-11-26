# Health probes

## Server services

All 15 backend service starters expose:

- `GET /health/live` — process can accept HTTP work; use for liveness/restart decisions.
- `GET /health/ready` — starter is currently ready to receive work.

The Go services are `controlPlane`, `coreApi`, `identity`, `billing`, `messaging`, `webhookGateway`, `automation`, `aiGateway`, `notifications`, and `voiceEngine`. Python services are `aiRuntime`, `knowledgeEngine`, and `analytics`; Rust is `mediaEngine`; Elixir/Phoenix is `realtime`.

Each service has unit tests covering both route paths. `make check-health` checks the route and test declarations across the service set so a new service cannot silently miss the health contract. The route test runs are part of `make test-unit` and the per-language CI jobs.

These are scaffolding probes. Current `/health/ready` handlers do not prove database, queue, model, provider, or tenant-isolation readiness because those integrations are not implemented. When a service adds required dependencies, readiness must perform bounded dependency checks and return unavailable without exposing secrets. Liveness should remain independent of downstream dependencies to avoid restart cascades.

## Web apps

The Next.js `website` and `booking` apps expose `GET /api/health` and test a JSON ready response. The static React/Preact apps (`dashboard`, `platformAdmin`, `developerPortal`, `chatWidget`, `desktop`) publish `/healthz.json` so a CDN or static host can verify the deployed artifact is reachable. This asset only proves the file is served; it does not prove API connectivity or full UI operation.

## Native apps

iOS and Android are client applications, not HTTP services. Their startup/initialization and platform build/test jobs are the appropriate basic health signals. A local app's availability does not establish successful sync, offline conflict resolution, push delivery, or backend readiness.

## Deployment mapping

Kubernetes probes should map `live` to liveness and `ready` to readiness for backend services. Public website/booking probes use `/api/health`; static hosting probes use `/healthz.json`. Do not configure these stubs as production SLO evidence before dependency checks and runtime behavior are implemented and observed.
