"""SQLite persistence: bound parameters, closed-shape identifiers only.

Identifiers come exclusively from entity declarations (validated names);
values are always bound parameters. IN-lists travel as one JSON
parameter expanded with ``json_each``. The database file and its WAL/SHM
sidecars are created mode 0600.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from manifestline.declarations import INTEGER_KINDS, Entity
from manifestline.errors import refuse

SCHEMA_VERSION = 1
Row = dict[str, Any]


def _column_type(kind: str) -> str:
    return "INTEGER" if kind in INTEGER_KINDS else "TEXT"


class Store:
    """Owns the SQLite connection and all SQL primitives."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._txn_depth = 0
        if os.name == "posix" and str(path) != ":memory:" and not self.path.exists():
            # Create at 0600 so the database never exists at a wider mode.
            os.close(os.open(self.path, os.O_CREAT | os.O_WRONLY, 0o600))
        self.conn = sqlite3.connect(str(self.path), isolation_level=None)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute("PRAGMA foreign_keys=ON")
        self.conn.execute("PRAGMA busy_timeout=5000")
        self._tighten_permissions()

    def _tighten_permissions(self) -> None:
        if os.name != "posix":
            return
        for suffix in ("", "-wal", "-shm"):
            candidate = Path(str(self.path) + suffix)
            if candidate.exists():
                candidate.chmod(0o600)

    def close(self) -> None:
        self.conn.close()

    def adopt(self, other: Store) -> None:
        """Take over another store's live connection (restore handover)."""
        self.conn.close()
        self.conn = other.conn
        self.path = other.path
        self._txn_depth = 0

    @contextmanager
    def transaction(self) -> Iterator[None]:
        """One transaction boundary; nested calls join the outer one."""
        if self._txn_depth:
            self._txn_depth += 1
            try:
                yield
            finally:
                self._txn_depth -= 1
            return
        self.conn.execute("BEGIN IMMEDIATE")
        self._txn_depth = 1
        try:
            yield
        except BaseException:
            self.conn.execute("ROLLBACK")
            raise
        else:
            self.conn.execute("COMMIT")
        finally:
            self._txn_depth = 0
            self._tighten_permissions()

    @contextmanager
    def savepoint(self, name: str) -> Iterator[None]:
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
            raise refuse("bad_value", f"bad savepoint name: {name!r}")
        self.conn.execute(f"SAVEPOINT {name}")
        try:
            yield
        except BaseException:
            self.conn.execute(f"ROLLBACK TO {name}")
            self.conn.execute(f"RELEASE {name}")
            raise
        else:
            self.conn.execute(f"RELEASE {name}")

    def initialise(self, entities: Sequence[Entity]) -> None:
        """Create tables additively; refuse a newer stored schema."""
        with self.transaction():
            self.conn.execute(
                "CREATE TABLE IF NOT EXISTS schema_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
            )
            row = self.conn.execute(
                "SELECT value FROM schema_meta WHERE key = ?", ("version",)
            ).fetchone()
            if row is not None and int(row[0]) > SCHEMA_VERSION:
                raise refuse(
                    "schema_too_new",
                    f"database schema {row[0]} is newer than supported {SCHEMA_VERSION}",
                )
            self.conn.execute(
                "CREATE TABLE IF NOT EXISTS audit_log ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, actor TEXT NOT NULL, "
                "action TEXT NOT NULL, entity TEXT NOT NULL, record_id TEXT NOT NULL, "
                "detail TEXT NOT NULL, at TEXT NOT NULL)"
            )
            self.conn.execute(
                "CREATE TABLE IF NOT EXISTS sequences "
                "(name TEXT PRIMARY KEY, value INTEGER NOT NULL)"
            )
            for entity in entities:
                self._create_table(entity)
            self.conn.execute(
                "INSERT OR REPLACE INTO schema_meta (key, value) VALUES (?, ?)",
                ("version", str(SCHEMA_VERSION)),
            )

    def _create_table(self, entity: Entity) -> None:
        columns = [
            "id TEXT PRIMARY KEY",
            "state TEXT NOT NULL",
            "created_at TEXT NOT NULL",
            "updated_at TEXT NOT NULL",
        ]
        for item in entity.fields:
            column = f"{item.name} {_column_type(item.kind)}"
            if item.kind == "ref" and item.ref:
                column += f" REFERENCES {item.ref}(id)"
            columns.append(column)
        self.conn.execute(f"CREATE TABLE IF NOT EXISTS {entity.name} ({', '.join(columns)})")
        existing = {row[1] for row in self.conn.execute(f"PRAGMA table_info({entity.name})")}
        for item in entity.fields:
            if item.name not in existing:
                self.conn.execute(
                    f"ALTER TABLE {entity.name} ADD COLUMN {item.name} {_column_type(item.kind)}"
                )
        for name in entity.unique:
            self.conn.execute(
                f"CREATE UNIQUE INDEX IF NOT EXISTS idx_{entity.name}_{name} "
                f"ON {entity.name}({name}) WHERE {name} IS NOT NULL"
            )
        self.conn.execute(
            f"CREATE INDEX IF NOT EXISTS idx_{entity.name}_state ON {entity.name}(state)"
        )
        for item in entity.fields:
            if item.kind == "ref":
                self.conn.execute(
                    f"CREATE INDEX IF NOT EXISTS idx_{entity.name}_{item.name} "
                    f"ON {entity.name}({item.name})"
                )

    def next_id(self, entity_name: str) -> str:
        row = self.conn.execute(
            "INSERT INTO sequences (name, value) VALUES (?, 1) "
            "ON CONFLICT(name) DO UPDATE SET value = value + 1 RETURNING value",
            (entity_name,),
        ).fetchone()
        return f"{entity_name}-{int(row[0]):06d}"

    def insert(self, entity: Entity, values: Row) -> None:
        names = list(values)
        placeholders = ", ".join("?" for _ in names)
        try:
            self.conn.execute(
                f"INSERT INTO {entity.name} ({', '.join(names)}) VALUES ({placeholders})",
                [values[name] for name in names],
            )
        except sqlite3.IntegrityError as exc:
            raise refuse("unique_violation", f"{entity.name}: {exc}") from exc

    def update(self, entity: Entity, record_id: str, values: Row) -> None:
        assignments = ", ".join(f"{name} = ?" for name in values)
        try:
            cursor = self.conn.execute(
                f"UPDATE {entity.name} SET {assignments} WHERE id = ?",
                [*values.values(), record_id],
            )
        except sqlite3.IntegrityError as exc:
            raise refuse("unique_violation", f"{entity.name}: {exc}") from exc
        if cursor.rowcount == 0:
            raise refuse("not_found", f"{entity.name} {record_id} not found")

    def get(self, entity: Entity, record_id: str) -> Row | None:
        row = self.conn.execute(
            f"SELECT * FROM {entity.name} WHERE id = ?", (record_id,)
        ).fetchone()
        return dict(row) if row is not None else None

    def find(self, entity: Entity, filters: Row) -> list[Row]:
        clauses, params = [], []
        for name, value in filters.items():
            if name not in {"id", "state"} and not entity.has_field(name):
                raise refuse("unknown_field", f"{entity.name} has no field {name!r}")
            if value is None:
                clauses.append(f"{name} IS NULL")
            else:
                clauses.append(f"{name} = ?")
                params.append(value)
        where = f" WHERE {' AND '.join(clauses)}" if clauses else ""
        rows = self.conn.execute(
            f"SELECT * FROM {entity.name}{where} ORDER BY id", params
        ).fetchall()
        return [dict(row) for row in rows]

    def find_in(self, entity: Entity, field_name: str, values: Sequence[Any]) -> list[Row]:
        if field_name not in {"id", "state"} and not entity.has_field(field_name):
            raise refuse("unknown_field", f"{entity.name} has no field {field_name!r}")
        rows = self.conn.execute(
            f"SELECT * FROM {entity.name} WHERE {field_name} IN "
            "(SELECT value FROM json_each(?)) ORDER BY id",
            (json.dumps(list(values)),),
        ).fetchall()
        return [dict(row) for row in rows]

    def _where(
        self,
        entity: Entity,
        *,
        filters: Row | None = None,
        exclude_states: Sequence[str] = (),
        include_states: Sequence[str] = (),
    ) -> tuple[str, list[Any]]:
        """Bound WHERE clause from equality filters and state sets."""
        clauses: list[str] = []
        params: list[Any] = []
        for name, value in (filters or {}).items():
            self._checked(entity, name)
            if value is None:
                clauses.append(f"{name} IS NULL")
            else:
                clauses.append(f"{name} = ?")
                params.append(value)
        if exclude_states:
            clauses.append("state NOT IN (SELECT value FROM json_each(?))")
            params.append(json.dumps(list(exclude_states)))
        if include_states:
            clauses.append("state IN (SELECT value FROM json_each(?))")
            params.append(json.dumps(list(include_states)))
        return (f" WHERE {' AND '.join(clauses)}" if clauses else ""), params

    def group_count(
        self,
        entity: Entity,
        field_name: str,
        *,
        exclude_states: Sequence[str] = (),
        include_states: Sequence[str] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        if field_name != "state" and not entity.has_field(field_name):
            raise refuse("unknown_field", f"{entity.name} has no field {field_name!r}")
        where, params = self._where(
            entity,
            filters=filters,
            exclude_states=exclude_states,
            include_states=include_states,
        )
        rows = self.conn.execute(
            f"SELECT {field_name} AS k, COUNT(*) AS n FROM {entity.name}{where} "
            f"GROUP BY {field_name}",
            params,
        ).fetchall()
        return {str(row["k"]): int(row["n"]) for row in rows}

    def money_totals(self, entity: Entity, field_name: str) -> tuple[int, int]:
        """(sum, known_count) for an integer field, aggregated in SQL."""
        if not entity.has_field(field_name):
            raise refuse("unknown_field", f"{entity.name} has no field {field_name!r}")
        row = self.conn.execute(
            f"SELECT COALESCE(SUM({field_name}), 0) AS total, "
            f"COUNT({field_name}) AS known FROM {entity.name}"
        ).fetchone()
        return int(row["total"]), int(row["known"])

    def _checked(self, entity: Entity, field_name: str) -> str:
        if field_name not in {"id", "state"} and not entity.has_field(field_name):
            raise refuse("unknown_field", f"{entity.name} has no field {field_name!r}")
        return field_name

    def group_totals(
        self,
        entity: Entity,
        group_field: str,
        sum_field: str,
        *,
        exclude_states: Sequence[str] = (),
        include_states: Sequence[str] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        """SUM(sum_field) grouped by group_field, aggregated in SQL."""
        self._checked(entity, group_field)
        self._checked(entity, sum_field)
        where, params = self._where(
            entity,
            filters=filters,
            exclude_states=exclude_states,
            include_states=include_states,
        )
        rows = self.conn.execute(
            f"SELECT {group_field} AS k, COALESCE(SUM({sum_field}), 0) AS total "
            f"FROM {entity.name}{where} GROUP BY {group_field}",
            params,
        ).fetchall()
        return {str(row["k"]): int(row["total"]) for row in rows}

    def field_totals(
        self,
        entity: Entity,
        sum_fields: Sequence[str],
        *,
        include_states: Sequence[str] = (),
        exclude_states: Sequence[str] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        """SUM of each named integer field in one SQL pass."""
        for name in sum_fields:
            self._checked(entity, name)
        selects = ", ".join(f"COALESCE(SUM({name}), 0) AS {name}" for name in sum_fields)
        where, params = self._where(
            entity,
            filters=filters,
            exclude_states=exclude_states,
            include_states=include_states,
        )
        row = self.conn.execute(f"SELECT {selects} FROM {entity.name}{where}", params).fetchone()
        return {name: int(row[name]) for name in sum_fields}

    def field_extremes(
        self, entity: Entity, field_name: str, *, filters: Row | None = None
    ) -> tuple[int | None, int | None, int]:
        """(min, max, known_count) for an integer field, in SQL."""
        self._checked(entity, field_name)
        where, params = self._where(entity, filters=filters)
        row = self.conn.execute(
            f"SELECT MIN({field_name}) AS lo, MAX({field_name}) AS hi, "
            f"COUNT({field_name}) AS known FROM {entity.name}{where}",
            params,
        ).fetchone()
        lo = int(row["lo"]) if row["lo"] is not None else None
        hi = int(row["hi"]) if row["hi"] is not None else None
        return lo, hi, int(row["known"])

    def count_due(
        self,
        entity: Entity,
        date_field: str,
        before: str,
        *,
        include_states: Sequence[str] = (),
        filters: Row | None = None,
    ) -> int:
        """Count rows whose date field is strictly before a bound date."""
        self._checked(entity, date_field)
        where, params = self._where(entity, filters=filters, include_states=include_states)
        clause = f"{date_field} IS NOT NULL AND {date_field} < ?"
        where = f"{where} AND {clause}" if where else f" WHERE {clause}"
        row = self.conn.execute(
            f"SELECT COUNT(*) AS n FROM {entity.name}{where}", [*params, before]
        ).fetchone()
        return int(row["n"])

    def pair_totals(
        self,
        parent: Entity,
        group_fields: tuple[str, str],
        child: Entity,
        child_ref: str,
        child_sum: str,
        parent_sum: str,
        *,
        exclude_child_states: Sequence[str] = (),
    ) -> list[Row]:
        """Two-column group totals with a joined child sum, one SQL pass.

        Counts parent rows once (COUNT DISTINCT), sums a parent integer
        field once per parent via a pre-aggregated child subquery, and
        sums the child field over joined rows. Identifiers come only
        from declared fields; state exclusions are bound parameters.
        """
        first, second = group_fields
        for name in (first, second, parent_sum):
            self._checked(parent, name)
        self._checked(child, child_ref)
        self._checked(child, child_sum)
        state_clause, params = "", []
        if exclude_child_states:
            state_clause = " AND c.state NOT IN (SELECT value FROM json_each(?))"
            params.append(json.dumps(list(exclude_child_states)))
        rows = self.conn.execute(
            f"SELECT g.first_key, g.second_key, g.parents, g.parent_total, "
            f"COALESCE(j.child_total, 0) AS child_total FROM ("
            f"SELECT {first} AS first_key, {second} AS second_key, "
            f"COUNT(*) AS parents, COALESCE(SUM({parent_sum}), 0) AS parent_total "
            f"FROM {parent.name} GROUP BY {first}, {second}) g LEFT JOIN ("
            f"SELECT p.{first} AS first_key, p.{second} AS second_key, "
            f"SUM(c.{child_sum}) AS child_total FROM {parent.name} p "
            f"JOIN {child.name} c ON c.{child_ref} = p.id{state_clause} "
            f"GROUP BY p.{first}, p.{second}) j "
            f"ON j.first_key = g.first_key AND j.second_key = g.second_key",
            params,
        ).fetchall()
        return [dict(row) for row in rows]

    def group_count_where_ref_in(
        self,
        entity: Entity,
        group_field: str,
        key_field: str,
        other: Entity,
        other_ref: str,
    ) -> dict[str, int]:
        """Count rows per group whose key appears in another table's ref."""
        self._checked(entity, group_field)
        self._checked(entity, key_field)
        self._checked(other, other_ref)
        rows = self.conn.execute(
            f"SELECT {group_field} AS k, COUNT(*) AS n FROM {entity.name} "
            f"WHERE {key_field} IN (SELECT {other_ref} FROM {other.name} "
            f"WHERE {other_ref} IS NOT NULL) GROUP BY {group_field}"
        ).fetchall()
        return {str(row["k"]): int(row["n"]) for row in rows}

    def chain_totals(
        self,
        child: Entity,
        child_ref: str,
        mid: Entity,
        mid_ref: str,
        target: Entity,
        target_ref: str,
        sum_field: str,
    ) -> dict[str, int]:
        """SUM(child.sum_field) grouped by target id through two joins.

        child.child_ref -> mid.id and target.target_ref = mid.mid_ref,
        aggregated in one SQL pass instead of Python dict chaining.
        """
        self._checked(child, child_ref)
        self._checked(child, sum_field)
        self._checked(mid, mid_ref)
        self._checked(target, target_ref)
        rows = self.conn.execute(
            f"SELECT t.id AS k, COALESCE(SUM(c.{sum_field}), 0) AS total "
            f"FROM {child.name} c JOIN {mid.name} m ON c.{child_ref} = m.id "
            f"JOIN {target.name} t ON t.{target_ref} = m.{mid_ref} GROUP BY t.id"
        ).fetchall()
        return {str(row["k"]): int(row["total"]) for row in rows}

    def ageing_buckets(
        self,
        entity: Entity,
        date_field: str,
        total_field: str,
        paid_field: str,
        include_states: Sequence[str],
        today: str,
    ) -> dict[str, int]:
        """Outstanding (total - paid) by days-overdue bucket, in SQL."""
        for name in (date_field, total_field, paid_field):
            self._checked(entity, name)
        outstanding = f"(COALESCE({total_field}, 0) - COALESCE({paid_field}, 0))"
        days = f"CAST(julianday(?) - julianday({date_field}) AS INTEGER)"
        row = self.conn.execute(
            f"SELECT "
            f"COALESCE(SUM(CASE WHEN {date_field} IS NULL OR {days} <= 0 "
            f"THEN {outstanding} END), 0) AS current, "
            f"COALESCE(SUM(CASE WHEN {days} BETWEEN 1 AND 30 "
            f"THEN {outstanding} END), 0) AS b1_30, "
            f"COALESCE(SUM(CASE WHEN {days} BETWEEN 31 AND 60 "
            f"THEN {outstanding} END), 0) AS b31_60, "
            f"COALESCE(SUM(CASE WHEN {days} BETWEEN 61 AND 90 "
            f"THEN {outstanding} END), 0) AS b61_90, "
            f"COALESCE(SUM(CASE WHEN {days} > 90 THEN {outstanding} END), 0) AS over_90 "
            f"FROM {entity.name} WHERE state IN (SELECT value FROM json_each(?))",
            [today] * 5 + [json.dumps(list(include_states))],
        ).fetchone()
        return {
            "current": int(row["current"]),
            "1_30": int(row["b1_30"]),
            "31_60": int(row["b31_60"]),
            "61_90": int(row["b61_90"]),
            "over_90": int(row["over_90"]),
        }

    def project(
        self, entity: Entity, columns: Sequence[str], filters: Row | None = None
    ) -> list[Row]:
        """Selected columns only, for scans that need a narrow slice."""
        for name in columns:
            self._checked(entity, name)
        where, params = self._where(entity, filters=filters)
        rows = self.conn.execute(
            f"SELECT {', '.join(columns)} FROM {entity.name}{where} ORDER BY id",
            params,
        ).fetchall()
        return [dict(row) for row in rows]

    def ref_set(self, entity: Entity, field_name: str, *, state: str | None = None) -> set[str]:
        """Distinct non-null values of a reference field, in SQL."""
        self._checked(entity, field_name)
        where = " AND state = ?" if state is not None else ""
        params = (state,) if state is not None else ()
        rows = self.conn.execute(
            f"SELECT DISTINCT {field_name} AS k FROM {entity.name} "
            f"WHERE {field_name} IS NOT NULL{where}",
            params,
        ).fetchall()
        return {str(row["k"]) for row in rows}

    def rows_due(
        self,
        entity: Entity,
        date_field: str,
        on_or_before: str,
        *,
        state: str | None = None,
        exclusive: bool = False,
    ) -> list[Row]:
        if not entity.has_field(date_field):
            raise refuse("unknown_field", f"{entity.name} has no field {date_field!r}")
        operator = "<" if exclusive else "<="
        state_clause = " AND state = ?" if state is not None else ""
        params: tuple[str, ...] = (on_or_before, state) if state is not None else (on_or_before,)
        rows = self.conn.execute(
            f"SELECT * FROM {entity.name} WHERE {date_field} IS NOT NULL "
            f"AND {date_field} {operator} ?{state_clause} ORDER BY {date_field}, id",
            params,
        ).fetchall()
        return [dict(row) for row in rows]

    def search_rows(
        self, entity: Entity, field_names: list[str], pattern: str, limit: int
    ) -> tuple[int, list[Row]]:
        """LIKE search over declared text-like fields; pattern is bound.

        Returns (total hits, first ``limit`` rows) from one query: the
        window count keeps truncation explicit without fetching every
        matching row into Python.
        """
        allowed = {item.name for item in entity.fields if item.kind in {"text", "enum", "ref"}}
        unknown = [name for name in field_names if name not in allowed]
        if unknown:
            raise refuse("unknown_field", f"{entity.name} cannot search {unknown!r}")
        if not field_names:
            return 0, []
        clauses = " OR ".join(f"{name} LIKE ? ESCAPE '\\'" for name in field_names)
        rows = self.conn.execute(
            f"SELECT *, COUNT(*) OVER () AS _hits FROM {entity.name} "
            f"WHERE {clauses} ORDER BY id LIMIT ?",
            [*([pattern] * len(field_names)), limit],
        ).fetchall()
        total = int(rows[0]["_hits"]) if rows else 0
        records = []
        for row in rows:
            record = dict(row)
            record.pop("_hits")
            records.append(record)
        return total, records

    def count(self, entity: Entity) -> int:
        row = self.conn.execute(f"SELECT COUNT(*) AS n FROM {entity.name}").fetchone()
        return int(row["n"])

    def counts(self, entities: Sequence[Entity]) -> dict[str, int]:
        """Record count per entity, UNION ALL in chunks under SQLite limits."""
        totals: dict[str, int] = {}
        for start in range(0, len(entities), 200):
            query = " UNION ALL ".join(
                f"SELECT '{entity.name}' AS entity, COUNT(*) AS n FROM {entity.name}"
                for entity in entities[start : start + 200]
            )
            totals.update({str(row["entity"]): int(row["n"]) for row in self.conn.execute(query)})
        return totals

    def audit(
        self, actor: str, action: str, entity: str, record_id: str, detail: str, at: str
    ) -> None:
        self.conn.execute(
            "INSERT INTO audit_log (actor, action, entity, record_id, detail, at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (actor, action, entity, record_id, detail, at),
        )

    def audit_trail(self, limit: int = 100) -> list[Row]:
        rows = self.conn.execute(
            "SELECT * FROM audit_log ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

    def audit_counts(self) -> list[Row]:
        rows = self.conn.execute(
            "SELECT actor, action, COUNT(*) AS n FROM audit_log "
            "GROUP BY actor, action ORDER BY actor, action"
        ).fetchall()
        return [dict(row) for row in rows]

    def integrity_ok(self) -> bool:
        row = self.conn.execute("PRAGMA integrity_check").fetchone()
        return bool(row) and row[0] == "ok"
