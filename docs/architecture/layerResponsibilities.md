# Ansofra layer responsibilities

| Layer                          | Responsibility                                                |
| ------------------------------ | ------------------------------------------------------------- |
| apis                           | Contract source definitions                                   |
| configs                        | Validated startup configuration                               |
| constants/enums                | Stable named values and enumerations                          |
| controllers/routes/middlewares | Transport adaptation, routing, cross-cutting request policies |
| validators/dtos/presenters     | Input validation and transport mapping                        |
| services/\*/commands           | State-changing application operations                         |
| services/\*/queries            | Read-only application operations                              |
| policies                       | Authorization and domain access rules                         |
| interfaces                     | Consumer-owned ports                                          |
| repositories                   | Persistence implementations                                   |
| databases                      | Database drivers and transaction boundary                     |
| models                         | Durable domain persistence representations                    |
| events/jobs                    | Event schemas and background work adapters                    |
| loaders                        | Explicit application assembly and dependency construction     |
| core                           | Reusable service-local infrastructure primitives              |
| lib/utils                      | Small service-local support code without business ownership   |

Layers are centralized and not duplicated beneath domain feature directories.
