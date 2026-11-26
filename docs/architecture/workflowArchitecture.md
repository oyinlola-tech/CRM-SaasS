# Workflow architecture

Temporal owns durable business workflow state, retries, timers, and approval waits. Activities must be idempotent, bounded, tenant-scoped, and observable. Avoid application-managed sleep/retry loops or a competing durability mechanism.
