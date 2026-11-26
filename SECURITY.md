# Security policy and current boundaries

## Reporting

Do not publish suspected vulnerabilities, exploit details, credentials, customer data, or security-sensitive configuration in public issues. A private reporting channel has not yet been configured for this scaffold. Until maintainers establish one, coordinate privately with the repository owner and avoid including sensitive payloads in source control.

## Repository requirements

- Never commit credentials, production data, signing material, provider keys, or private customer payloads.
- Treat client-supplied organization/workspace/cell identifiers as selectors, never as proof of authorization.
- Fail closed when identity, membership, resource policy, or AI tool authorization is missing or ambiguous.
- Route all transactional writes through domain services and record security-relevant actions.
- Keep health responses generic; do not expose configuration, stack traces, tenant IDs, or dependency secrets.
- Keep security controls enabled in local and hosted environments. Do not add demo bypasses that can reach production.

## Verification

`make test-security` and the security CI workflow run a repository secret-pattern scanner and Rust dependency checks. CodeQL and Semgrep are configured in separate workflows. These checks have different coverage and do not prove the absence of vulnerabilities. A clean local scan is not a hosted provider scan, penetration test, audit, certification, or production security guarantee.

## Known gaps

This repository is a starter scaffold. Production identity, authorization enforcement, tenant RLS, key management, security incident response, dependency review policy, vulnerability reporting ownership, and deployment hardening are not yet implemented. See `docs/security/securityModel.md`; update it whenever these controls become operational.
