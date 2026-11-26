# Messaging profile

Kafka is the durable event log when replay/fan-out is needed. Temporal owns durable workflows. LocalStack provides an SQS-compatible development endpoint for appropriate work queues. NATS JetStream is optional and must not duplicate domain events without an ADR.
