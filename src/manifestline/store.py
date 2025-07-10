"""SQLite persistence: bound parameters, closed-shape identifiers only.

Identifiers come exclusively from entity declarations (validated names);
values are always bound parameters. IN-lists travel as one JSON
parameter expanded with ``json_each``. The database file and its WAL/SHM
sidecars are created mode 0600.
"""

from __future__ import annotations

import hashlib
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
from manifestline.store_aggregates import AggregateQueries

SCHEMA_VERSION = 1
Row = dict[str, Any]


def _column_type(kind: str) -> str:
    return "INTEGER" if kind in INTEGER_KINDS else "TEXT"


class Store(AggregateQueries):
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

    @staticmethod
    def _catalogue_digest(entities: Sequence[Entity]) -> str:
        """Hash of every declaration that shapes DDL, for init skipping."""
        digest = hashlib.sha256()
        for entity in entities:
            digest.update(entity.name.encode())
            for item in entity.fields:
                digest.update(f"|{item.name}:{item.kind}:{item.ref or ''}".encode())
            digest.update(f"#{','.join(entity.unique)};".encode())
        return digest.hexdigest()

    def initialise(self, entities: Sequence[Entity]) -> None:
        """Create tables additively; refuse a newer stored schema.

        When the stored catalogue fingerprint matches, the DDL pass is
        skipped: opening an existing database stays O(1) however many
        record types are declared. Any declaration change re-runs the
        additive pass and rewrites the fingerprint.
        """
        fingerprint = self._catalogue_digest(entities)
        with self.transaction():
            self.conn.execute(
                "CREATE TABLE IF NOT EXISTS schema_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
            )
            meta = {
                row[0]: row[1] for row in self.conn.execute("SELECT key, value FROM schema_meta")
            }
            version = meta.get("version")
            if version is not None and int(version) > SCHEMA_VERSION:
                raise refuse(
                    "schema_too_new",
                    f"database schema {version} is newer than supported {SCHEMA_VERSION}",
                )
            if meta.get("catalogue_fingerprint") == fingerprint:
                present = {
                    row[0]
                    for row in self.conn.execute(
                        "SELECT name FROM sqlite_master WHERE type = 'table'"
                    )
                }
                if {entity.name for entity in entities} <= present:
                    return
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
            self.conn.executemany(
                "INSERT OR REPLACE INTO schema_meta (key, value) VALUES (?, ?)",
                [("version", str(SCHEMA_VERSION)), ("catalogue_fingerprint", fingerprint)],
            )

    def _create_table(self, entity: Entity) -> None:
        columns = [
            "id TEXT PRIMARY KEY",
            "state TEXT NOT NULL",
            "created_at TEXT NOT NULL",
            "updated_at TEXT NOT NULL",
        ]
        definitions = {}
        for item in entity.fields:
            column = f"{item.name} {_column_type(item.kind)}"
            if item.kind == "ref" and item.ref:
                column += f" REFERENCES {item.ref}(id)"
            definitions[item.name] = column
            columns.append(column)
        self.conn.execute(f"CREATE TABLE IF NOT EXISTS {entity.name} ({', '.join(columns)})")
        existing = {row[1] for row in self.conn.execute(f"PRAGMA table_info({entity.name})")}
        for item in entity.fields:
            if item.name not in existing:
                # Same definition as CREATE, so a migrated reference column
                # keeps its foreign key instead of becoming plain text.
                self.conn.execute(f"ALTER TABLE {entity.name} ADD COLUMN {definitions[item.name]}")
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

    @staticmethod
    def _filter_where(entity: Entity, filters: Row) -> tuple[str, list[Any]]:
        """Bound-parameter WHERE fragment for equality filters.

        Field names are validated against the declaration (closed
        shape); values are always bound, never interpolated.
        """
        clauses: list[str] = []
        params: list[Any] = []
        for name, value in filters.items():
            if name not in {"id", "state"} and not entity.has_field(name):
                raise refuse("unknown_field", f"{entity.name} has no field {name!r}")
            if value is None:
                clauses.append(f"{name} IS NULL")
            else:
                clauses.append(f"{name} = ?")
                params.append(value)
        where = f" WHERE {' AND '.join(clauses)}" if clauses else ""
        return where, params

    def find(self, entity: Entity, filters: Row, limit: int | None = None) -> list[Row]:
        where, params = self._filter_where(entity, filters)
        sql = f"SELECT * FROM {entity.name}{where} ORDER BY id"
        if limit is not None:
            sql += " LIMIT ?"
            params = [*params, limit]
        rows = self.conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]

    def first_where_any(self, entity: Entity, filters: Row) -> Row | None:
        """First row matching any equality filter, one bound point query."""
        clauses: list[str] = []
        params: list[Any] = []
        for name, value in filters.items():
            if name not in {"id", "state"} and not entity.has_field(name):
                raise refuse("unknown_field", f"{entity.name} has no field {name!r}")
            clauses.append(f"{name} = ?")
            params.append(value)
        if not clauses:
            raise refuse("bad_value", "first_where_any needs at least one filter")
        row = self.conn.execute(
            f"SELECT * FROM {entity.name} WHERE {' OR '.join(clauses)} ORDER BY id LIMIT 1",
            params,
        ).fetchone()
        return dict(row) if row is not None else None

    def count_filtered(self, entity: Entity, filters: Row) -> int:
        where, params = self._filter_where(entity, filters)
        row = self.conn.execute(f"SELECT COUNT(*) FROM {entity.name}{where}", params).fetchone()
        return int(row[0])

    def latest(self, entity: Entity, filters: Row) -> Row | None:
        where, params = self._filter_where(entity, filters)
        row = self.conn.execute(
            f"SELECT * FROM {entity.name}{where} ORDER BY id DESC LIMIT 1", params
        ).fetchone()
        return dict(row) if row is not None else None

    def find_in(self, entity: Entity, field_name: str, values: Sequence[Any]) -> list[Row]:
        if field_name not in {"id", "state"} and not entity.has_field(field_name):
            raise refuse("unknown_field", f"{entity.name} has no field {field_name!r}")
        rows = self.conn.execute(
            f"SELECT * FROM {entity.name} WHERE {field_name} IN "
            "(SELECT value FROM json_each(?)) ORDER BY id",
            (json.dumps(list(values)),),
        ).fetchall()
        return [dict(row) for row in rows]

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

    def diary_rows(self, entities: Sequence[Entity], on_or_before: str) -> list[Row]:
        """Open dated records across entities, UNION ALL in chunks.

        One query per chunk instead of one per entity; terminal states
        are excluded in SQL with bound parameters.
        """
        dated = [entity for entity in entities if entity.diary_date]
        rows: list[Row] = []
        for start in range(0, len(dated), 100):
            selects: list[str] = []
            params: list[str] = []
            for entity in dated[start : start + 100]:
                field = entity.diary_date
                terminal = sorted(entity.terminal_states)
                marks = ", ".join("?" for _ in terminal)
                clause = f" AND state NOT IN ({marks})" if terminal else ""
                selects.append(
                    f"SELECT '{entity.name}' AS entity, id, state, {field} AS due "
                    f"FROM {entity.name} WHERE {field} IS NOT NULL AND {field} <= ?{clause}"
                )
                params.append(on_or_before)
                params.extend(terminal)
            query = " UNION ALL ".join(selects) + " ORDER BY due, entity, id"
            rows.extend(dict(row) for row in self.conn.execute(query, params))
        rows.sort(key=lambda row: (str(row["due"]), str(row["entity"]), str(row["id"])))
        return rows

    def search_all(
        self, searchable: Sequence[tuple[Entity, list[str]]], pattern: str, limit: int
    ) -> dict[str, tuple[int, list[str]]]:
        """Catalogue-wide LIKE search in chunked UNION ALL queries.

        One branch per entity returns its hit total (window count) and
        the first ``limit`` matching ids (row number); branches are
        chunked so bound parameters stay under SQLite limits. Returns
        entity name -> (total hits, matching ids) for entities with
        hits only. Field names are validated against declarations;
        the pattern is always bound.
        """
        branches: list[tuple[str, list[str]]] = []
        for entity, field_names in searchable:
            allowed = {item.name for item in entity.fields if item.kind in {"text", "enum", "ref"}}
            unknown = [name for name in field_names if name not in allowed]
            if unknown:
                raise refuse("unknown_field", f"{entity.name} cannot search {unknown!r}")
            if not field_names:
                continue
            clauses = " OR ".join(f"{name} LIKE ? ESCAPE '\\'" for name in field_names)
            branches.append(
                (
                    f"SELECT '{entity.name}' AS entity, id, COUNT(*) OVER () AS hits, "
                    f"ROW_NUMBER() OVER (ORDER BY id) AS rn FROM {entity.name} WHERE {clauses}",
                    [pattern] * len(field_names),
                )
            )
        found: dict[str, tuple[int, list[str]]] = {}
        chunk: list[tuple[str, list[str]]] = []
        chunk_params = 0

        def flush() -> None:
            if not chunk:
                return
            query = " UNION ALL ".join(branch for branch, _ in chunk)
            params = [value for _, values in chunk for value in values]
            rows = self.conn.execute(
                f"SELECT entity, id, hits FROM ({query}) WHERE rn <= ? ORDER BY entity, id",
                [*params, limit],
            ).fetchall()
            for row in rows:
                name = str(row["entity"])
                total, ids = found.get(name, (int(row["hits"]), []))
                ids.append(str(row["id"]))
                found[name] = (total, ids)

        for branch in branches:
            if chunk and chunk_params + len(branch[1]) > 400:
                flush()
                chunk, chunk_params = [], 0
            chunk.append(branch)
            chunk_params += len(branch[1])
        flush()
        return found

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
