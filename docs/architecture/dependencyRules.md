# Dependency rules

Business operations depend on interfaces and validated context. Transport and framework code stays at the edge. Repository implementations are the only application layer that talks directly to owned persistence. Services communicate through contracts, API calls, or documented events; they never query one another’s databases. Shared packages contain stable contracts and tooling, not shared business ownership.
