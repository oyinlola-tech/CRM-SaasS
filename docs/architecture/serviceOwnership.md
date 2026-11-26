# Service ownership

| Service         | Language | Owns                                                 |
| --------------- | -------- | ---------------------------------------------------- |
| controlPlane    | Go       | Organization lifecycle, cell placement, entitlements |
| coreApi         | Go       | Core CRM domain APIs and transactional records       |
| identity        | Go       | Identity integration boundary and membership context |
| billing         | Go       | Subscription and usage billing operations            |
| messaging       | Go       | Durable communication records and provider adapters  |
| webhookGateway  | Go       | Inbound webhook authentication and ingestion         |
| realtime        | Elixir   | Connections, presence, ephemeral live updates        |
| automation      | Go       | Workflow definitions and domain integration          |
| aiGateway       | Go       | Provider routing, quotas, and AI admission boundary  |
| aiRuntime       | Python   | Agent execution and evaluations                      |
| knowledgeEngine | Python   | Document ingestion and tenant-scoped retrieval       |
| voiceEngine     | Go       | Voice session coordination boundary                  |
| mediaEngine     | Rust     | CPU/memory-sensitive media processing boundary       |
| analytics       | Python   | Analytics ingestion and projection boundary          |
| notifications   | Go       | Notification scheduling and delivery adapters        |

These are planned ownership boundaries. Durable business facts remain in PostgreSQL through their owning domain service. They are not all deployed as separate processes yet.
