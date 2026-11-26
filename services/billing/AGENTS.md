# Service guidance

Follow the repository Ansofra layers and keep dependencies pointing inward. Commands own writes; queries own reads. Inject dependencies with constructors and consumer-owned interfaces. Require trusted tenant/workspace context for tenant-owned operations. Do not access another service database. Run `go test ./...` and `go vet ./...`.
