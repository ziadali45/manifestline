"""Aggregate SQL queries: group totals, joins and ageing buckets.

Mixed into the store; identifiers come only from entity declarations
and every value is a bound parameter, IN-lists via one JSON parameter
expanded with ``json_each``.
"""

from __future__ import annotations

import json
import sqlite3
from collections.abc import Sequence
from typing import Any

from manifestline.declarations import Entity
from manifestline.errors import refuse

Row = dict[str, Any]


def _key(value: Any) -> str:
    """Group key: SQL NULL is reported as unknown, never the text None."""
    return "unknown" if value is None else str(value)


class AggregateQueries:
    """SQL aggregation primitives over declared entities."""

    conn: sqlite3.Connection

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
        return {_key(row["k"]): int(row["n"]) for row in rows}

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
        return {_key(row["k"]): int(row["total"]) for row in rows}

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
        return {_key(row["k"]): int(row["n"]) for row in rows}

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
        return {_key(row["k"]): int(row["total"]) for row in rows}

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

    def rows_field_gt(
        self, entity: Entity, left: str, right: str, columns: tuple[str, ...]
    ) -> list[Row]:
        """Rows where one numeric field exceeds another, compared in SQL."""
        for name in (left, right, *columns):
            self._checked(entity, name)
        selected = ", ".join(columns)
        rows = self.conn.execute(
            f"SELECT {selected} FROM {entity.name} "
            f"WHERE COALESCE({left}, 0) > COALESCE({right}, 0) ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    def duplicate_value_rows(
        self, entity: Entity, field_name: str, columns: tuple[str, ...]
    ) -> list[Row]:
        """Rows whose field value repeats, found by GROUP BY in SQL."""
        for name in (field_name, *columns):
            self._checked(entity, name)
        selected = ", ".join(columns)
        rows = self.conn.execute(
            f"SELECT {selected} FROM {entity.name} WHERE {field_name} IN ("
            f"SELECT {field_name} FROM {entity.name} "
            f"GROUP BY {field_name} HAVING COUNT(*) > 1) ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    def group_count_in(
        self, entity: Entity, field_name: str, values: Sequence[Any]
    ) -> dict[str, int]:
        """Group counts restricted to the given key values, one query."""
        self._checked(entity, field_name)
        rows = self.conn.execute(
            f"SELECT {field_name}, COUNT(*) FROM {entity.name} "
            f"WHERE {field_name} IN (SELECT value FROM json_each(?)) "
            f"GROUP BY {field_name}",
            [json.dumps(list(values))],
        ).fetchall()
        return {_key(row[0]): int(row[1]) for row in rows}

    def shared_value_rows(
        self, entity: Entity, other: Entity, field_name: str, columns: tuple[str, ...]
    ) -> list[Row]:
        """Rows whose field value also appears on the other entity, one
        SQL EXISTS pass; NULLs never count as shared."""
        self._checked(entity, field_name)
        self._checked(other, field_name)
        for name in columns:
            self._checked(entity, name)
        selected = ", ".join(columns)
        rows = self.conn.execute(
            f"SELECT {selected} FROM {entity.name} WHERE {field_name} IS NOT NULL "
            f"AND EXISTS (SELECT 1 FROM {other.name} "
            f"WHERE {other.name}.{field_name} = {entity.name}.{field_name}) ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    def joined_ref_rows(
        self,
        entity: Entity,
        ref_field: str,
        other: Entity,
        columns: tuple[str, ...],
        other_columns: tuple[str, ...],
    ) -> list[Row]:
        """Rows joined to their referenced record in one SQL pass.

        Own columns keep their names; referenced columns are prefixed
        ``ref_``. Rows whose reference is missing or dangling are
        excluded by the inner join, matching a dict lookup miss.
        """
        self._checked(entity, ref_field)
        for name in columns:
            self._checked(entity, name)
        for name in other_columns:
            self._checked(other, name)
        selected = ", ".join(
            [f"c.{name} AS {name}" for name in columns]
            + [f"p.{name} AS ref_{name}" for name in other_columns]
        )
        rows = self.conn.execute(
            f"SELECT {selected} FROM {entity.name} c "
            f"JOIN {other.name} p ON c.{ref_field} = p.id ORDER BY c.id"
        ).fetchall()
        return [dict(row) for row in rows]

    def parent_child_totals(
        self,
        parent: Entity,
        child: Entity,
        child_ref: str,
        sum_field: str,
        parent_columns: tuple[str, ...],
        *,
        order_field: str = "id",
        include_child_states: Sequence[str] = (),
    ) -> list[Row]:
        """Every parent row with its summed child field, one LEFT JOIN.

        Parents without children report a zero total, never a missing
        row; child state filtering is a bound JSON parameter.
        """
        self._checked(child, child_ref)
        self._checked(child, sum_field)
        for name in parent_columns:
            self._checked(parent, name)
        self._checked(parent, order_field)
        selected = ", ".join(f"p.{name} AS {name}" for name in parent_columns)
        state_clause, params = "", []
        if include_child_states:
            state_clause = " AND c.state IN (SELECT value FROM json_each(?))"
            params.append(json.dumps(list(include_child_states)))
        rows = self.conn.execute(
            f"SELECT {selected}, COALESCE(SUM(c.{sum_field}), 0) AS child_total "
            f"FROM {parent.name} p LEFT JOIN {child.name} c "
            f"ON c.{child_ref} = p.id{state_clause} "
            f"GROUP BY p.id ORDER BY p.{order_field}",
            params,
        ).fetchall()
        return [dict(row) for row in rows]

    def joined_date_diff_stats(
        self,
        entity: Entity,
        ref_field: str,
        other: Entity,
        date_field: str,
        other_date_field: str,
    ) -> dict[str, int | None]:
        """Day-difference statistics across a reference join, in SQL.

        Difference is own date minus referenced date; pairs with either
        date unknown are excluded, never counted as zero.
        """
        self._checked(entity, ref_field)
        self._checked(entity, date_field)
        self._checked(other, other_date_field)
        diff = f"CAST(julianday(c.{date_field}) - julianday(p.{other_date_field}) AS INTEGER)"
        row = self.conn.execute(
            f"SELECT COUNT(*) AS n, MIN({diff}) AS lo, MAX({diff}) AS hi, "
            f"COALESCE(SUM({diff}), 0) AS total, "
            f"COALESCE(SUM(CASE WHEN {diff} < 0 THEN 1 ELSE 0 END), 0) AS negative "
            f"FROM {entity.name} c JOIN {other.name} p ON c.{ref_field} = p.id "
            f"WHERE c.{date_field} IS NOT NULL AND p.{other_date_field} IS NOT NULL"
        ).fetchone()
        return {
            "count": int(row["n"]),
            "min": int(row["lo"]) if row["lo"] is not None else None,
            "max": int(row["hi"]) if row["hi"] is not None else None,
            "total": int(row["total"]),
            "negative": int(row["negative"]),
        }
