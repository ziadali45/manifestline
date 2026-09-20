# Security policy

## Supported versions

Only the latest release receives security patches.

| Version | Supported |
|---------|-----------|
| 1.0.x   | Yes       |
| < 1.0   | No        |

## Reporting a vulnerability

Report vulnerabilities privately to the maintainers. Do **not** open a
public issue for a suspected vulnerability.

Response targets: acknowledge within 48 hours, patch within 14 days for
critical issues.

## Threat model

The threat model (STRIDE-based) and accepted residual risks are
documented in `docs/security.md`.

## Security controls

- All SQL values use bound parameters; identifiers are validated against
  the declaration catalogue before interpolation.
- Secrets are read from the environment only and never committed.
- Database files are created with mode 0600.
- Imports are validated against a JSON Schema contract with size limits.
- Dependencies are audited in CI via `pip-audit`.
