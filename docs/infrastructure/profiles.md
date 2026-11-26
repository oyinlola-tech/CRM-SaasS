# Local infrastructure profiles

| Profile       | Services                                                    | Expected purpose                                    |
| ------------- | ----------------------------------------------------------- | --------------------------------------------------- |
| core          | PostgreSQL/pgvector, Valkey, MinIO                          | Core API and object-storage development             |
| messaging     | Kafka, Temporal, NATS                                       | Event, workflow, and optional messaging integration |
| ai            | Temporal, Qdrant                                            | AI execution and retrieval integration              |
| analytics     | ClickHouse, OpenSearch                                      | Analytics and search projection work                |
| observability | Prometheus, Grafana, Loki, Tempo, Pyroscope, OTel Collector | Local telemetry pipeline                            |
| identity      | Keycloak, OpenFGA                                           | Local identity and authorization integration        |
| integration   | Toxiproxy                                                   | Fault-injection integration tests                   |
| full          | All services above                                          | Full local integration (resource intensive)         |

Profiles are configuration only until containers are started. GPU inference, AWS, Cloudflare, EKS, Istio, and paid cloud resources are not started by Compose.
