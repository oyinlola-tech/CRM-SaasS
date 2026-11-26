# Ansofra engineering standard

Ansofra is the repository standard for responsibility, operation execution, dependency direction, and maintainability. It is not a feature-folder convention.

## Centralized layers

Transport adapters (`apis`, `routes`, `middlewares`, `controllers`) translate requests and responses. `validators` validates input; `dtos` represent transport/application data. `services/<domain>/commands` contain state changes; `services/<domain>/queries` contain reads. `policies` authorize operations. `interfaces` define consumer-owned contracts. `repositories` implement persistence; `databases` contain drivers and transaction support. `models`, `events`, `jobs`, `loaders`, `presenters`, `configs`, `core`, and `utils` have their specific cross-cutting roles.

Keep dependencies directed inward. Commands and queries depend on interfaces, not HTTP frameworks or concrete providers. Constructor injection is explicit. Do not create alternative `modules/` trees or routine pass-through handlers.

## Flow

`Route → middleware → controller → validator/DTO → command or query → policy → repository contract → repository implementation → database`. Validation can be a route adapter.

## Naming and tests

Use language idioms. Go uses snake_case file names; TypeScript/Python use their conventional naming. State-changing operations and security boundaries need focused positive and negative tests.
