"""Shared analytics scope: engine aggregates bound to one actor."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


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


def assayed_health(
    q: Scope,
    parent: str,
    kind_field: str,
    count_field: str,
    test_entity: str,
    lot: tuple[str, str, str, str],
    declaration: tuple[str, str],
    noun: str = "consignments",
) -> dict[str, Any]:
    """Standard consignment health: loads, assay pass share, done lots.

    ``lot`` is (entity, grams field, done state, group field) and
    ``declaration`` is (entity, kind field); result keys derive from
    the entity and field names so every area reads the same way.
    """
    loads = q.totals(parent, (count_field, "freight_cents"), (), ("cancelled",))
    checks = q.count(test_entity)
    done = q.totals(lot[0], (lot[1],), (lot[2],))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    done_key = f"{lot[2]}_{lot[1]}"
    return {
        f"{noun}_by_state": q.count(parent),
        f"{noun}_by_{kind_field}": q.count(parent, kind_field),
        count_field: loads[count_field],
        "freight_cents": loads["freight_cents"],
        f"{test_entity}_by_state": checks,
        f"{test_entity}_pass_bp": ratio_bp(passed, passed + failed),
        done_key: done[lot[1]],
        f"{done_key}_by_{lot[3]}": q.group(lot[0], lot[3], lot[1], (lot[2],)),
        f"{declaration[0]}_by_{declaration[1]}": q.count(declaration[0], declaration[1]),
    }


def health_spec(
    q: Scope,
    parent: tuple[str, str, str, str],
    test: tuple[str, str, str],
    done: tuple[str, str, tuple[str, ...], str],
    group: tuple[str, str, str, tuple[str, ...], str],
    count: tuple[str, str, str],
) -> dict[str, Any]:
    """Health payload from explicit entity/field/key specifications.

    ``parent`` is (entity, kind field, count field, noun); ``test`` is
    (entity, by-state key, pass-bp key); ``done`` and ``group`` carry
    their result keys last; ``count`` is (entity, field, key).
    """
    loads = q.totals(parent[0], (parent[2], "freight_cents"), (), ("cancelled",))
    checks = q.count(test[0])
    done_totals = q.totals(done[0], (done[1],), done[2])
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        f"{parent[3]}_by_state": q.count(parent[0]),
        f"{parent[3]}_by_{parent[1]}": q.count(parent[0], parent[1]),
        parent[2]: loads[parent[2]],
        "freight_cents": loads["freight_cents"],
        test[1]: checks,
        test[2]: ratio_bp(passed, passed + failed),
        done[3]: done_totals[done[1]],
        group[4]: q.group(group[0], group[1], group[2], group[3]),
        count[2]: q.count(count[0], count[1]),
    }


def health_functions(
    specs: dict[str, tuple[Any, ...]], *, module: str | None = None
) -> dict[str, Any]:
    """Build assayed-health functions from a spec table.

    Each entry maps the public function name to ``(parent, kind,
    count, test, lot, declaration, noun)`` exactly as
    ``assayed_health`` takes them after the scope.
    """
    functions: dict[str, Any] = {}
    for name, spec in specs.items():

        def run(engine: Engine, actor: str, _spec: tuple[Any, ...] = spec) -> dict[str, Any]:
            return assayed_health(Scope(engine, actor), *_spec)

        run.__name__ = name
        run.__doc__ = f"Area health analytics: {name.replace('_', ' ')}."
        if module is not None:
            run.__module__ = module
        functions[name] = run
    return functions
