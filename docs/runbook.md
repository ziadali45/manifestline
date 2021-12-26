# Runbook

## Daily checks

```bash
manifestline health
manifestline check run all
manifestline diary
```

A non-zero exit from `check run all` lists reconciliation findings
(overdue invoices, missed milestones, open exceptions, screening
hits). Work the findings; do not edit the database directly.

## Backup

```bash
manifestline backup create /backups/manifestline-2026-12-27.db
```

Backups require the `backup` permission once staff are registered,
are written mode 0600, and are audited. Keep backups off the same
disk as the live database.

## Restore

```bash
manifestline backup restore /backups/manifestline-2026-12-27.db
```

Restore stages a copy, verifies integrity and schema version, then
atomically replaces the live file and audits the restore. A backup
from a newer schema is refused.

## Import problems

Quarantined rows are reported with index, code and detail. Fix the
source rows and re-import only those; landed rows are already
committed and re-importing them would duplicate records (unique
fields will refuse the duplicates loudly).

## Screening hit

A `hit` screening check creates an open sanction hit. Review it,
then transition the hit to `confirmed` or `false_positive`. Do not
book freight for a confirmed restricted party.
