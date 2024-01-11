"""Shared analytics scope: engine aggregates bound to one actor."""

from __future__ import annotations

from dataclasses import dataclass

from manifestline.engine import Engine


@dataclass(frozen=True)
class Scope:
    """Engine aggregates bound to one actor."""

    engine: Engine
    actor: str

    def count(self, entity: str, field: str = "state") -> dict[str, int]:
        return self.engine.group_count(self.actor, entity, field)

    def totals(
        self,
        entity: str,
        fields: tuple[str, ...],
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.field_totals(
            self.actor, entity, fields, include_states=include, exclude_states=exclude
        )

    def group(
        self,
        entity: str,
        field: str,
        sum_field: str,
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.group_totals(
            self.actor,
            entity,
            field,
            sum_field,
            include_states=include,
            exclude_states=exclude,
        )
