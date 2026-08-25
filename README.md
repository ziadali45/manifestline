# Manifestline

International freight-forwarding operations CLI. Manifestline tracks
shippers and consignees, bookings, shipments and bills of lading,
carriers and routes, customs declarations and duty, documents,
tracking milestones, charges and invoicing, sanctions screening and
compliance, operations, staffing and client-portal sharing, plus
modal practice areas (cold chain, air, rail, road, port operations),
container leasing and equipment control, freight audit, overseas
agents, export controls, packaging, fumigation, cargo survey,
demurrage, electronic bills of lading, customer onboarding, credit
control and treasury/FX — in one
local SQLite database with an audited, typed command surface.

Scope: freight forwarding only. It is not a public-transit planner,
not inventory or warehousing software, and not a marina system.

## Features

- 1848 declared record types across 231 areas, each with a workflow
  (states and legal transitions), validated fields and audit trail.
- Exact arithmetic: money in integer cents, rates in basis points,
  mass in grams, length in millimetres. Fractional cents are refused.
- Cross-record services: booking confirmation, quote acceptance, duty
  assessment, invoice issue/payment, sanctions screening,
  consolidation closing, milestone advance, credit position, reefer
  excursion position, audit recovery position, onboarding readiness
  and credit exposure position.
- 905 reports (per-area books plus named freight reports), 205
  reconciliation checks, a dated diary, 238 freight calculators,
  import/export with
  jsonschema contracts and per-row quarantine, scoped portal exports,
  authorised backup/restore, Prometheus metrics and health checks.
- Staff registry with roles (admin/operator/viewer). Actor is
  attribution, not authentication — see `docs/security.md`.

## Installation

Requires Python 3.11+.

```bash
pip install -e ".[dev]"
manifestline --help
```

Or with pip:

```bash
pip install .
manifestline --help
```

## Quick start

```bash
manifestline --db demo.db init
manifestline --db demo.db entity create shipper \
  --set code=ACME --set name="Acme Exports" --set country=EG
manifestline --db demo.db entity create consignee \
  --set code=BUYER --set name="Buyer GmbH" --set country=DE
manifestline --db demo.db report run catalogue-summary
manifestline --db demo.db check run all
manifestline --db demo.db sweep --today 2027-01-01
manifestline --db demo.db search Acme
manifestline --db demo.db analytics pharma-lane-health
manifestline --db demo.db calc run volumetric-grams \
  --set length_mm=1200 --set width_mm=1000 --set height_mm=800 --set divisor=6000
```

Exit codes: `0` answered, `1` negative or partial answer (findings,
quarantined import rows), `2` unusable input or environment. Add
`--json` for machine-readable output. `--actor` (or `MANIFESTLINE_ACTOR`) names the acting
staff member for attribution and authorisation; there is no
default actor, and commands other than `init`/`health`/`metrics`
refuse without one.

## Configuration

| Variable | Meaning | Default |
|---|---|---|
| `MANIFESTLINE_DB` | SQLite database path | `./manifestline.db` |
| `MANIFESTLINE_ACTOR` | Acting staff code/name | *(required)* |
| `MANIFESTLINE_LOG_LEVEL` | DEBUG/INFO/WARNING/ERROR | `INFO` |
| `MANIFESTLINE_SENTRY_DSN` | Optional error-tracking DSN | unset |
| `MANIFESTLINE_VAT_BP` | VAT rate in basis points | `2000` |
| `MANIFESTLINE_DETENTION_FREE_DAYS` | Detention free days | `7` |

See `.env.example`. Secrets come from the environment only.

## Deployment

The database is a single SQLite file created mode `0600` (including
WAL/SHM sidecars). Back it up with `manifestline backup create PATH`
and restore with `manifestline backup restore PATH`; restore verifies
integrity and schema version before atomically replacing the live
file. A container image is provided:

```bash
docker build -t manifestline .
docker run --rm -v manifestline-data:/data manifestline \
  --db /data/manifestline.db health
```

`compose.yaml` wires the same volume for local use. Run one writer at
a time; SQLite WAL plus `BEGIN IMMEDIATE` transactions serialise
writers safely for a small operations team.

## Data rules

- Unknown stays unknown: an unrecorded quantity is reported as
  `null` in JSON, never silently coerced to zero, and a ratio with
  an unknown denominator is `null` rather than a fabricated share.
- Every mutation is audited with the acting staff code, and
  multi-row writes commit or roll back as one transaction.
- Imports validate each row against a contract derived from the
  declarations; bad rows are quarantined with a typed reason while
  good rows land, and the command exits 1 for a partial answer.
- Exit codes are stable: 0 answered, 1 negative or partial,
  2 unusable input or environment. Errors carry stable codes.

## Operations

- The database file and its WAL sidecars are created mode `0600`;
  back it up with the authorised `backup` command rather than
  copying a live file, and restore verifies schema before replacing.
- `health` answers liveness plus record counts; `metrics` emits
  Prometheus text for scraping. Structured logs go to stderr.
- Schema changes are additive only: opening an older database
  migrates it in place, and a newer schema is refused, not guessed.

## Documentation

- `docs/guide.md` — worked operations guide with executed examples.
- `docs/command-reference.md` — generated command reference.
- `docs/architecture.md` — layering, data model, transaction rules.
- `docs/security.md` — threat model and residual risks.
- `docs/runbook.md` — backup, restore, and incident procedures.
- `CONTRIBUTING.md` — development workflow and quality gates.
- `CHANGELOG.md` — release history.

## Development

```bash
pip install -e ".[dev]" --all-groups
make gate
```

The gate runs ruff, mypy strict, the duplication checker, pip-audit
and the test suite with coverage. See `CONTRIBUTING.md`.

## Security

- The database and its WAL/SHM sidecars are created mode `0600`;
  keep the file on a volume only the operations team can read.
- Actor codes attribute and authorise work against the staff
  registry; they are not authentication. Put the CLI behind your
  normal host access controls and see `docs/security.md` for the
  threat model, residual risks and secret-rotation procedure.
- Secrets (error-tracking DSN, vault credentials) come from the
  environment only and are never written to the database or logs.
- Backup and restore require the `staff.manage` seat once a staff
  registry exists, and restore verifies integrity and schema
  version before replacing the live file.

## Troubleshooting

- Exit `2` with a stable error code means the input or environment
  is unusable: read the code, fix the named field or path, and
  retry; nothing was written.
- Exit `1` is a negative or partial answer, not a crash: check
  findings, quarantined import rows or a refused transition in the
  output (add `--json` for the machine-readable form).
- A locked database means another writer holds the transaction;
  retry once it finishes. Writers serialise through WAL and
  `BEGIN IMMEDIATE`, so a lock is brief under normal use.
- A schema-version refusal means the database was written by a
  newer release; upgrade the CLI rather than editing the file.
- `manifestline --db PATH health` reports liveness, record counts
  and schema version for a first look at any suspect database.

## Licence

MIT. See `LICENSE`.
