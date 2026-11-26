# AI architecture

AI execution is isolated from ordinary CRM availability. Treat input documents and messages as untrusted. Agents have restricted identities and tenant budgets; authorize every tool call at execution time. Structured outputs are validated. Write actions go through domain services and are audited, with human approval/handoff for configured actions. Bound runtime, depth, token spend, concurrency, and retries. Python/PydanticAI is the initial agent stack; model providers sit behind a gateway. GPU inference remains optional.
