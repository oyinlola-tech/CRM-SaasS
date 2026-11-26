# Realtime architecture

Phoenix owns persistent connections, channel delivery, presence, typing state, and live notifications. It authenticates membership and workspace scope at join and rechecks sensitive operations. It does not own authoritative CRM records; durable message and booking writes go through domain services.
