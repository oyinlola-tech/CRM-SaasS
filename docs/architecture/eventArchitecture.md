# Event architecture

The owning service commits business changes and an outbox record in the same PostgreSQL transaction. An idempotent publisher emits a versioned contract to Kafka when event replay/fan-out is required. Do not duplicate the same business event into multiple brokers without an ADR. Consumers validate tenant/cell context, deduplicate, and record offsets/progress. SQS is for suitable work queues, not a second event log. NATS remains optional.
