# PostgreSQL

Transactional source of truth. Core local profile uses PostgreSQL 17 with pgvector. Service-owned migrations live with the owning Go service; central database-level policies and bootstrap extensions live here. No product tables are defined yet.
