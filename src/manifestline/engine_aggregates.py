"""Authorised aggregate/read primitives, mixed into the engine.

Every method authorises the read seat first, then delegates to one
SQL primitive on the store; identifiers resolve through the catalogue.
"""

from __future__ import annotations

from typing import Any

from manifestline import catalog
from manifestline.store import Row, Store


class EngineAggregates:
    """Read-side aggregate surface of the engine."""

    store: Store

    def authorize_read(self, actor: str) -> None:
        raise NotImplementedError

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

    def group_count_in(
        self, actor: str, entity_name: str, field_name: str, values: list[Any]
    ) -> dict[str, int]:
        self.authorize_read(actor)
        return self.store.group_count_in(catalog.entity(entity_name), field_name, values)

    def shared_value_rows(
        self,
        actor: str,
        entity_name: str,
        other_name: str,
        field_name: str,
        columns: tuple[str, ...],
    ) -> list[Row]:
        self.authorize_read(actor)
        return self.store.shared_value_rows(
            catalog.entity(entity_name), catalog.entity(other_name), field_name, columns
        )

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
