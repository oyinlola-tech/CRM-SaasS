# Multi-tenancy

Organization membership is many-to-many. Organizations contain independent workspaces/projects with scoped staff, customers, locations, channels, agents, knowledge bases, workflows, and integrations. Every organization is assigned to a cell. Authenticate membership and resource access before accepting tenant context. Propagate trusted organization/workspace/cell identifiers through transactions, events, and workflow metadata. Use composite tenant-aware foreign keys and transaction-scoped PostgreSQL RLS as defense in depth. Cache, search, vector, object, and analytics stores need their own tenant isolation.

The canonical context fields are `organizationId`, `workspaceId`, and `cellId`. They must be populated from authenticated membership and server-side tenant placement, never accepted as authority from an untrusted client. Async messages and workflow metadata carry the validated identifiers needed by their consumer.
