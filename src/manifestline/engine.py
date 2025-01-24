"""Domain engine: validated, authorised, audited record operations.

Actor is attribution, not authentication (see docs/security.md). While
the staff registry is empty the system runs in single-operator mode;
the first staff member must be an admin and registration then locks
the registry behind the ``staff.manage`` permission.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any

from manifestline import catalog
from manifestline.declarations import Entity, Field
from manifestline.errors import refuse
from manifestline.store import Row, Store
from manifestline.validation import parse_date

ROLES = ("admin", "operator", "viewer")
_PERMISSIONS = {
    "admin": {"read", "write", "staff.manage", "backup", "portal.export"},
    "operator": {"read", "write", "portal.export"},
    "viewer": {"read"},
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Engine:
    """Validated CRUD + workflow transitions over the catalogue."""

    def __init__(self, store: Store) -> None:
        self.store = store
        self._read_seat: tuple[str, int, int] | None = None
        self._staff_generation = 0
        store.initialise(catalog.ENTITIES)

    # -- authorisation -------------------------------------------------
    def _staff(self) -> list[Row]:
        return self.store.find(catalog.entity("staff_member"), {})

    def _actor_row(self, actor: str, staff: list[Row]) -> Row | None:
        if not actor or not actor.strip():
            raise refuse("actor_required", "an actor is required for every operation")
        for row in staff:
            if row["code"] == actor or row["name"] == actor:
                return row
        return None

    def authorize(self, actor: str, permission: str) -> None:
        staff = self._staff()
        if not staff:
            if not actor or not actor.strip():
                raise refuse("actor_required", "an actor is required")
            return  # single-operator mode until first admin registers
        row = self._actor_row(actor, staff)
        if row is None:
            raise refuse("forbidden", f"actor {actor!r} is not registered staff")
        if row["state"] != "active":
            raise refuse("forbidden", f"actor {actor!r} is not active")
        if permission not in _PERMISSIONS.get(str(row["role"]), set()):
            raise refuse("forbidden", f"role {row['role']} lacks {permission}")

    def authorize_read(self, actor: str) -> None:
        seat = self._read_seat
        if seat is not None and seat[0] == actor and seat[2] == self._staff_generation:
            return  # already authorised once for this run, staff unchanged
        self.authorize(actor, "read")
        if seat is not None and seat[0] == actor:
            # Staff changed mid-run (e.g. suspension) and the actor still
            # passed: refresh the seat so later reads skip rescanning.
            self._read_seat = (actor, seat[1], self._staff_generation)

    @contextmanager
    def read_seat(self, actor: str) -> Iterator[None]:
        """Authorise ``actor`` for reading once for a whole run.

        Report and check runs touch many entities; each engine read
        primitive would otherwise rescan the staff registry. Inside the
        seat, reads by the same actor skip re-authorisation, while a
        different actor is still authorised (and refused) as usual.
        Nested seats for the same actor join the outer seat.
        """
        if self._read_seat is not None and self._read_seat[0] == actor:
            seat = self._read_seat
            self._read_seat = (actor, seat[1] + 1, seat[2])
            try:
                yield
            finally:
                current = self._read_seat
                self._read_seat = (actor, current[1] - 1, current[2])
            return
        self.authorize(actor, "read")
        outer = self._read_seat
        self._read_seat = (actor, 1, self._staff_generation)
        try:
            yield
        finally:
            self._read_seat = outer

    # -- validation ----------------------------------------------------
    def _authorize_write(self, actor: str, entity_name: str) -> None:
        # Staff records carry roles: only staff managers may write them,
        # on every path, not just create.
        self.authorize(actor, "staff.manage" if entity_name == "staff_member" else "write")

    def _validate_value(self, entity: Entity, item: Field, value: Any) -> Any:
        if value is None:
            if item.required:
                raise refuse("missing_field", f"{entity.name}.{item.name} is required")
            return None
        if item.kind in {"cents", "count", "bp", "grams", "mm"}:
            if isinstance(value, bool) or not isinstance(value, int):
                raise refuse("bad_value", f"{entity.name}.{item.name} must be an integer")
            if item.minimum is not None and value < item.minimum:
                raise refuse("bad_value", f"{entity.name}.{item.name} must be >= {item.minimum}")
            return value
        if item.kind == "bool":
            if not isinstance(value, bool):
                raise refuse("bad_value", f"{entity.name}.{item.name} must be true/false")
            return int(value)
        if not isinstance(value, str) or not value.strip():
            raise refuse("bad_value", f"{entity.name}.{item.name} must be non-blank text")
        value = value.strip()
        if item.kind == "date":
            return parse_date(value, field=item.name)
        if item.kind == "enum" and value not in item.choices:
            raise refuse(
                "bad_value",
                f"{entity.name}.{item.name} must be one of {', '.join(item.choices)}",
            )
        if item.kind == "ref":
            target = catalog.entity(str(item.ref))
            if self.store.get(target, value) is None:
                raise refuse("unknown_reference", f"{item.ref} {value!r} does not exist")
        return value

    def _validate_payload(self, entity: Entity, payload: Row, *, partial: bool) -> Row:
        values: Row = {}
        for name, value in payload.items():
            item = entity.field(name)
            if item.readonly:
                raise refuse("readonly_field", f"{entity.name}.{name} is derived")
            values[name] = self._validate_value(entity, item, value)
        if not partial:
            for item in entity.fields:
                if item.name not in values:
                    values[item.name] = self._validate_value(entity, item, None)
        return values

    # -- operations ----------------------------------------------------
    def create(self, actor: str, entity_name: str, payload: Row) -> Row:
        entity = catalog.entity(entity_name)
        if entity_name == "staff_member":
            staff = self._staff()
            if not staff:
                if payload.get("role") != "admin":
                    raise refuse("staff_bootstrap", "the first staff member must be an admin")
            else:
                self.authorize(actor, "staff.manage")
        else:
            self.authorize(actor, "write")
        with self.store.transaction():
            values = self._validate_payload(entity, payload, partial=False)
            stamp = now_iso()
            record_id = self.store.next_id(entity_name)
            row: Row = {
                "id": record_id,
                "state": entity.initial_state,
                "created_at": stamp,
                "updated_at": stamp,
                **values,
            }
            self.store.insert(entity, row)
            self.store.audit(
                actor, "create", entity_name, record_id, json.dumps(payload, default=str), stamp
            )
            if entity_name == "staff_member":
                self._staff_generation += 1
            return row

    def get(self, actor: str, entity_name: str, record_id: str) -> Row:
        self.authorize_read(actor)
        entity = catalog.entity(entity_name)
        row = self.store.get(entity, record_id)
        if row is None:
            raise refuse("not_found", f"{entity_name} {record_id} not found")
        return row

    def list_rows(self, actor: str, entity_name: str, filters: Row | None = None) -> list[Row]:
        self.authorize_read(actor)
        entity = catalog.entity(entity_name)
        return self.store.find(entity, filters or {})

    def list_page(
        self, actor: str, entity_name: str, filters: Row | None = None, limit: int | None = None
    ) -> tuple[int, list[Row]]:
        """One page plus the full filtered total, both computed in SQL."""
        self.authorize_read(actor)
        entity = catalog.entity(entity_name)
        total = self.store.count_filtered(entity, filters or {})
        return total, self.store.find(entity, filters or {}, limit=limit)

    def count_filtered(self, actor: str, entity_name: str, filters: Row) -> int:
        self.authorize_read(actor)
        return self.store.count_filtered(catalog.entity(entity_name), filters)

    def latest_row(self, actor: str, entity_name: str, filters: Row) -> Row | None:
        self.authorize_read(actor)
        return self.store.latest(catalog.entity(entity_name), filters)

    def all_rows(self, actor: str, entity_name: str) -> list[Row]:
        """Export path; still passes the read seat."""
        return self.list_rows(actor, entity_name)

    def update(self, actor: str, entity_name: str, record_id: str, payload: Row) -> Row:
        self._authorize_write(actor, entity_name)
        entity = catalog.entity(entity_name)
        with self.store.transaction():
            current = self.store.get(entity, record_id)
            if current is None:
                raise refuse("not_found", f"{entity_name} {record_id} not found")
            if current["state"] in entity.terminal_states:
                raise refuse(
                    "state_conflict",
                    f"{entity_name} {record_id} is {current['state']} and closed to edits",
                )
            values = self._validate_payload(entity, payload, partial=True)
            stamp = now_iso()
            self.store.update(entity, record_id, {**values, "updated_at": stamp})
            self.store.audit(
                actor, "update", entity_name, record_id, json.dumps(payload, default=str), stamp
            )
            if entity_name == "staff_member":
                self._staff_generation += 1
            updated = self.store.get(entity, record_id)
            if updated is None:
                raise refuse("database_error", f"{entity_name} {record_id} vanished")
            return updated

    def write_derived(self, actor: str, entity_name: str, record_id: str, payload: Row) -> Row:
        """Service-only write for derived totals, still validated/audited."""
        self._authorize_write(actor, entity_name)
        entity = catalog.entity(entity_name)
        with self.store.transaction():
            if self.store.get(entity, record_id) is None:
                raise refuse("not_found", f"{entity_name} {record_id} not found")
            values: Row = {}
            for name, value in payload.items():
                values[name] = self._validate_value(entity, entity.field(name), value)
            stamp = now_iso()
            self.store.update(entity, record_id, {**values, "updated_at": stamp})
            self.store.audit(
                actor, "derive", entity_name, record_id, json.dumps(payload, default=str), stamp
            )
            updated = self.store.get(entity, record_id)
            if updated is None:
                raise refuse("database_error", f"{entity_name} {record_id} vanished")
            return updated

    def transition(self, actor: str, entity_name: str, record_id: str, target: str) -> Row:
        self._authorize_write(actor, entity_name)
        entity = catalog.entity(entity_name)
        if target not in entity.states:
            raise refuse("bad_value", f"{entity_name} has no state {target!r}")
        with self.store.transaction():
            current = self.store.get(entity, record_id)
            if current is None:
                raise refuse("not_found", f"{entity_name} {record_id} not found")
            if not entity.can_transition(str(current["state"]), target):
                raise refuse(
                    "invalid_transition",
                    f"{entity_name} cannot move {current['state']} -> {target}",
                )
            stamp = now_iso()
            self.store.update(entity, record_id, {"state": target, "updated_at": stamp})
            if entity_name == "staff_member":
                self._staff_generation += 1
            self.store.audit(
                actor, "transition", entity_name, record_id, f"{current['state']}->{target}", stamp
            )
            updated = self.store.get(entity, record_id)
            if updated is None:
                raise refuse("database_error", f"{entity_name} {record_id} vanished")
            return updated

    def find_in(
        self, actor: str, entity_name: str, field_name: str, values: list[Any]
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.find_in(catalog.entity(entity_name), field_name, values)

    def group_count(
        self,
        actor: str,
        entity_name: str,
        field_name: str,
        *,
        exclude_states: tuple[str, ...] = (),
        include_states: tuple[str, ...] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.group_count(
            catalog.entity(entity_name),
            field_name,
            exclude_states=exclude_states,
            include_states=include_states,
            filters=filters,
        )

    def money_totals(self, actor: str, entity_name: str, field_name: str) -> tuple[int, int]:
        self.authorize_read(actor)
        return self.store.money_totals(catalog.entity(entity_name), field_name)

    def group_totals(
        self,
        actor: str,
        entity_name: str,
        group_field: str,
        sum_field: str,
        *,
        exclude_states: tuple[str, ...] = (),
        include_states: tuple[str, ...] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.group_totals(
            catalog.entity(entity_name),
            group_field,
            sum_field,
            exclude_states=exclude_states,
            include_states=include_states,
            filters=filters,
        )

    def field_totals(
        self,
        actor: str,
        entity_name: str,
        sum_fields: tuple[str, ...],
        *,
        include_states: tuple[str, ...] = (),
        exclude_states: tuple[str, ...] = (),
        filters: Row | None = None,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.field_totals(
            catalog.entity(entity_name),
            sum_fields,
            include_states=include_states,
            exclude_states=exclude_states,
            filters=filters,
        )

    def field_extremes(
        self, actor: str, entity_name: str, field_name: str, *, filters: Row | None = None
    ) -> tuple[int | None, int | None, int]:
        self.authorize_read(actor)
        return self.store.field_extremes(catalog.entity(entity_name), field_name, filters=filters)

    def count_due(
        self,
        actor: str,
        entity_name: str,
        date_field: str,
        before: str,
        *,
        include_states: tuple[str, ...] = (),
        filters: Row | None = None,
    ) -> int:
        self.authorize_read(actor)
        return self.store.count_due(
            catalog.entity(entity_name),
            date_field,
            before,
            include_states=include_states,
            filters=filters,
        )

    def pair_totals(
        self,
        actor: str,
        parent_name: str,
        group_fields: tuple[str, str],
        child_name: str,
        child_ref: str,
        child_sum: str,
        parent_sum: str,
        *,
        exclude_child_states: tuple[str, ...] = (),
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.pair_totals(
            catalog.entity(parent_name),
            group_fields,
            catalog.entity(child_name),
            child_ref,
            child_sum,
            parent_sum,
            exclude_child_states=exclude_child_states,
        )

    def group_count_where_ref_in(
        self,
        actor: str,
        entity_name: str,
        group_field: str,
        key_field: str,
        other_name: str,
        other_ref: str,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.group_count_where_ref_in(
            catalog.entity(entity_name),
            group_field,
            key_field,
            catalog.entity(other_name),
            other_ref,
        )

    def chain_totals(
        self,
        actor: str,
        child_name: str,
        child_ref: str,
        mid_name: str,
        mid_ref: str,
        target_name: str,
        target_ref: str,
        sum_field: str,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.chain_totals(
            catalog.entity(child_name),
            child_ref,
            catalog.entity(mid_name),
            mid_ref,
            catalog.entity(target_name),
            target_ref,
            sum_field,
        )

    def ageing_buckets(
        self,
        actor: str,
        entity_name: str,
        date_field: str,
        total_field: str,
        paid_field: str,
        include_states: tuple[str, ...],
        today: str,
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.ageing_buckets(
            catalog.entity(entity_name),
            date_field,
            total_field,
            paid_field,
            include_states,
            today,
        )

    def project(
        self,
        actor: str,
        entity_name: str,
        columns: tuple[str, ...],
        filters: Row | None = None,
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.project(catalog.entity(entity_name), columns, filters)

    def rows_due(
        self,
        actor: str,
        entity_name: str,
        date_field: str,
        on_or_before: str,
        *,
        state: str | None = None,
        exclusive: bool = False,
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.rows_due(
            catalog.entity(entity_name),
            date_field,
            on_or_before,
            state=state,
            exclusive=exclusive,
        )

    def ref_set(
        self, actor: str, entity_name: str, field_name: str, *, state: str | None = None
    ) -> set[str]:
        self.authorize_read(actor)
        return self.store.ref_set(catalog.entity(entity_name), field_name, state=state)

    def rows_field_gt(
        self, actor: str, entity_name: str, left: str, right: str, columns: tuple[str, ...]
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.rows_field_gt(catalog.entity(entity_name), left, right, columns)

    def duplicate_value_rows(
        self, actor: str, entity_name: str, field_name: str, columns: tuple[str, ...]
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.duplicate_value_rows(catalog.entity(entity_name), field_name, columns)

    def joined_ref_rows(
        self,
        actor: str,
        entity_name: str,
        ref_field: str,
        other_name: str,
        columns: tuple[str, ...],
        other_columns: tuple[str, ...],
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.joined_ref_rows(
            catalog.entity(entity_name),
            ref_field,
            catalog.entity(other_name),
            columns,
            other_columns,
        )

    def parent_child_totals(
        self,
        actor: str,
        parent_name: str,
        child_name: str,
        child_ref: str,
        sum_field: str,
        parent_columns: tuple[str, ...],
        *,
        order_field: str = "id",
        include_child_states: tuple[str, ...] = (),
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.parent_child_totals(
            catalog.entity(parent_name),
            catalog.entity(child_name),
            child_ref,
            sum_field,
            parent_columns,
            order_field=order_field,
            include_child_states=include_child_states,
        )

    def joined_date_diff_stats(
        self,
        actor: str,
        entity_name: str,
        ref_field: str,
        other_name: str,
        date_field: str,
        other_date_field: str,
    ) -> dict[str, int | None]:
        self.authorize_read(actor)
        return self.store.joined_date_diff_stats(
            catalog.entity(entity_name),
            ref_field,
            catalog.entity(other_name),
            date_field,
            other_date_field,
        )
