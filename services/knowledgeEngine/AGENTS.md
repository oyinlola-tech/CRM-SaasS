# knowledgeEngine service instructions

Follow the root `AGENTS.md` and `docs/architecture/ansofraStandard.md`. Keep transport, application operations, authorization, contracts, and persistence in their assigned layers. Require trusted organization/workspace/cell context before tenant-owned actions. This service must not read another service's database. Keep optional dependencies optional and document any provider integration boundary.
