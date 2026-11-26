# Security model

OIDC/OAuth identity integrates with Keycloak for local development; OpenFGA and OPA are policy boundaries. Authorize organization membership and workspace resource access. PostgreSQL RLS is defense in depth. Secrets use development-only examples locally and managed secret/key services in deployed environments. AI and integrations are restricted identities. This document describes intended controls; production enforcement is incomplete.
