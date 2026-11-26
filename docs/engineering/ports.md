# Local service ports

| Component                        | Port         | Profile/command                                        |
| -------------------------------- | ------------ | ------------------------------------------------------ |
| Vite apps                        | 5173         | pnpm app dev scripts                                   |
| Next.js apps                     | 3000         | pnpm app dev scripts                                   |
| Go/Python/Rust health bootstraps | 8080 default | set distinct `HTTP_ADDRESS` when running more than one |
| Phoenix                          | 4000         | realtime service                                       |
| PostgreSQL                       | 5432         | core profile                                           |
| Valkey                           | 6379         | core profile                                           |
| MinIO API/console                | 9000/9001    | core profile                                           |
| Kafka                            | 9092         | messaging profile                                      |
| Temporal                         | 7233         | messaging/AI profiles                                  |
| Qdrant                           | 6333/6334    | AI profile                                             |
| ClickHouse HTTP/native           | 8123/9002    | analytics profile                                      |
| OpenSearch                       | 9200         | analytics profile                                      |
| Keycloak                         | 8081         | identity profile                                       |
| OpenFGA                          | 8082/8083    | identity profile                                       |
| LocalStack SQS                   | 4566         | messaging/integration profiles                         |
| Grafana                          | 3000         | observability profile                                  |
| Prometheus                       | 9090         | observability profile                                  |
| OTLP receiver                    | 4317/4318    | observability profile                                  |
