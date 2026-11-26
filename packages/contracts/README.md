# Contracts

This package owns public API and internal RPC schemas. The current health contracts include:

- `openapi/health.yaml` — HTTP liveness/readiness schema used to generate the TypeScript type in `packages/sdkTypeScript`.
- `proto/crm/health/v1/health.proto` — versioned Protobuf health service contract.

Generation and checks:

```sh
make test-contracts
make check-proto
```

OpenAPI generation is formatted by Prettier and checked for generated ownership markers. Protobuf schemas use Buf 1.75.0 for canonical formatting and the `STANDARD` lint rules. These files describe contracts; they do not claim that gRPC handlers are implemented by services.
