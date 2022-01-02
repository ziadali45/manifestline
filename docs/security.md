# Security

## Threat model (STRIDE summary)

- **Spoofing**: the actor string is attribution, not authentication.
  Anyone with shell access to the database host can act as any actor.
  Mitigation: host access control, database file mode 0600, audit
  trail on every mutation. Residual risk accepted and documented.
- **Tampering**: direct SQLite writes bypass domain validation.
  Mitigation: foreign keys, unique indexes, integrity checks on
  health and restore. Residual risk: a determined local attacker.
- **Repudiation**: mitigated by the append-only audit log recording
  actor, action, entity, record and timestamp for every mutation,
  including backup create/restore.
- **Information disclosure**: portal exports require the `portal.export`
  seat (admin/operator, never viewer) and are scoped by client
  account joins; backup files are mode 0600; secrets come from the
  environment only and are never stored in the database.
- **Denial of service**: import size is capped; list output is
  exhaustive by default with explicit `--limit` paging.
- **Elevation of privilege**: role permissions are checked in the
  engine on every operation, including export and backup paths. The
  empty-registry single-operator mode ends permanently once the first
  admin registers.

## Secrets

`MANIFESTLINE_SENTRY_DSN` and any future credentials are read from the
environment only. `.env` files are gitignored and guarded by a test;
`.env.example` carries no real values.

## Rotation

Rotate the Sentry DSN by updating the environment and restarting;
no database migration is involved. API key records store only a
prefix, never the key itself.
