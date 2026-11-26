# knowledgeEngine

**Status: INITIALIZED** — FastAPI health bootstrap with optional AI, retrieval, ML, documents, and voice dependency groups. No product operations are implemented.

Run `uv run --directory services/knowledgeEngine uvicorn knowledge_engine.main:app --reload`; test with `uv run --directory services/knowledgeEngine pytest`.

Optional heavy model dependencies are isolated in optional groups and are not installed by default. GPU runtime remains deferred.

## Health probes

- `GET /health/live` reports process liveness.
- `GET /health/ready` reports starter readiness.

Both routes are covered by the service health tests. The current readiness handler is process-level only; it does not verify database, queue, model, or provider health.
