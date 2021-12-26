# Architecture

## Layers

1. **Declarations** (`declarations.py`, `catalog_*.py`) — every record
   type declared once: fields, kinds, workflow states/transitions,
   unique fields, diary date, money field.
2. **Store** (`store.py`) — SQLite persistence. Identifiers come only
   from declarations; values are always bound parameters; IN-lists
   travel as one JSON parameter via `json_each`. Aggregation
   (`group_count`, `money_totals`, `rows_due`) happens in SQL.
3. **Domain** (`engine.py`, `services.py`, `reports.py`, `checks.py`,
   `diary.py`, `portal.py`, `porting.py`, `backup.py`) — validation,
   authorisation, audit, cross-record rules. One transaction boundary
   per multi-row write; nested calls join the outer transaction;
   imports use a savepoint per row.
4. **CLI** (`cli.py`, `render.py`) — parse, call, format. Renderers
   never derive numbers.

## Data rules

- Money is USD integer cents; rates basis points; mass grams; length
  millimetres. Fractional cents are refused, never rounded silently.
- Unknown values are `None` end to end, rendered as `unknown`, never
  coerced to zero.
- Typed errors carry stable codes. Exit codes: 0 answered, 1 negative
  or partial, 2 unusable input/environment.
- Every mutation is audited with a required non-blank actor.
- Database and WAL/SHM sidecars are mode 0600. Migrations are
  additive: new tables/columns are created, existing rows preserved,
  a newer stored schema is refused with `schema_too_new`.
- References are foreign keys (`REFERENCES target(id)`), validated in
  the engine before insert so failures are typed, not raw SQLite.

## Authorisation

While the staff registry is empty the system is single-operator. The
first staff member must be an admin; afterwards `staff.manage` is
required to register staff, `write` to mutate, `read` to read, and
`backup` for backup/restore. Actor is attribution, not
authentication — see `security.md`.

## Imports

Import validates each row against a jsonschema contract derived from
the declaration, then creates it inside a savepoint. Bad rows are
quarantined with typed reasons; the result is a partial answer
(exit 1), never a silent success.
