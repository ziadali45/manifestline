"""Check variants for the fruit reconciliation checks (banana to berry).

Each packed-count check is exercised at its exact boundary, below
it, and above it, with several parents in eligible and ineligible
states at once, and with packing orders in counted and uncounted
states. Counts differ per area so no two findings share a detail.
The eligible state, count field and packing order are read from the
catalogue and shared fruit rows; the check name and detail wording
are rebuilt from the area and unit noun and pinned by the registry
test below.
"""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import ACTOR, child_walker, seed_walk
from manifestline import catalog, checks_fruit
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (consignment, unit noun, declared count, over-by, below-by)
CASES = [
    ("banana_consignment", "banana cartons", 317, 13, 29),
    ("citrus_consignment", "citrus cartons", 289, 7, 41),
    ("avocado_consignment", "avocado trays", 401, 19, 53),
    ("mango_consignment", "mango cartons", 233, 11, 37),
    ("pineapple_consignment", "pineapple cartons", 359, 23, 43),
    ("grape_consignment", "grape cartons", 271, 17, 31),
    ("berry_consignment", "berry punnets", 613, 29, 71),
]
IDS = [case[0] for case in CASES]


def _check_name(case) -> str:
    area, noun = case[0].removesuffix("_consignment"), case[1]
    return f"{area}-packed-{noun.split()[1]}-exceed-consignment"


def _findings(engine: Engine, case) -> list[dict[str, Any]]:
    return checks_fruit.REGISTRY[_check_name(case)](engine, ACTOR, TODAY)


def _parent(engine: Engine, seed, case, reference: str, route: str, declared: int):
    """Seed a consignment in the named route state; return id, walker, child, field."""
    parent = case[0]
    eligible = catalog.entity(parent).states[1]
    field = next(name for name in FRUIT_ROWS[parent] if name.endswith("_count"))
    area = parent.removesuffix("_consignment")
    child = next(
        entity.name
        for entity in catalog.ENTITIES
        if entity.name.startswith(f"{area}_") and entity.name.endswith("_packing_order")
    )
    routes = {
        "eligible": (eligible,),
        "shipped": (eligible, "shipped"),
        "delivered": (eligible, "shipped", "delivered"),
        "contracted": (),
        "cancelled": ("cancelled",),
    }
    row = seed_walk(engine, seed, parent, routes[route], reference=reference, **{field: declared})
    return row["id"], child_walker(engine, seed, parent, row["id"]), child, field


def _finding(case, parent_id: str, total: int, declared: int) -> dict[str, Any]:
    noun = case[1]
    return {
        "check": _check_name(case),
        "entity": case[0],
        "id": parent_id,
        "detail": (
            f"{noun.split()[1][:-1]} packing orders sealed {total} {noun} "
            f"against {declared} consigned"
        ),
    }


def test_registry_names() -> None:
    assert sorted(checks_fruit.REGISTRY) == [
        "avocado-packed-trays-exceed-consignment",
        "banana-packed-cartons-exceed-consignment",
        "berry-packed-punnets-exceed-consignment",
        "citrus-packed-cartons-exceed-consignment",
        "grape-packed-cartons-exceed-consignment",
        "mango-packed-cartons-exceed-consignment",
        "pineapple-packed-cartons-exceed-consignment",
    ]
    assert sorted(_check_name(case) for case in CASES) == sorted(checks_fruit.REGISTRY)


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_exact_boundary_across_counted_states_is_clean(engine: Engine, seed, case) -> None:
    declared = case[2]
    _pid, walk, child, field = _parent(engine, seed, case, "FRU-EXACT", "eligible", declared)
    quarter = declared // 4
    walk(child, "lined", **{field: quarter})
    walk(child, "filled", **{field: quarter + 1})
    walk(child, "sealed", **{field: quarter + 2})
    walk(child, "despatched", **{field: declared - 3 * quarter - 3})
    walk(child, "requested", **{field: 9_999})
    walk(child, "cancelled", **{field: 8_888})
    assert _findings(engine, case) == []


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_below_boundary_is_clean(engine: Engine, seed, case) -> None:
    declared, below = case[2], case[4]
    _pid, walk, child, field = _parent(engine, seed, case, "FRU-BELOW", "shipped", declared)
    walk(child, "despatched", **{field: declared - below})
    walk(child, "sealed", **{field: below - 1})
    walk(child, "requested", **{field: declared + 500})
    assert _findings(engine, case) == []


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_over_boundary_split_across_orders(engine: Engine, seed, case) -> None:
    declared, over = case[2], case[3]
    pid, walk, child, field = _parent(engine, seed, case, "FRU-OVER", "eligible", declared)
    walk(child, "sealed", **{field: declared // 2})
    walk(child, "despatched", **{field: declared - declared // 2 + over})
    walk(child, "requested", **{field: 7_777})
    assert _findings(engine, case) == [_finding(case, pid, declared + over, declared)]


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_multiple_parents_only_the_over_one_is_reported(engine: Engine, seed, case) -> None:
    declared, over, below = case[2], case[3], case[4]
    over_id, walk, child, field = _parent(engine, seed, case, "FRU-M-OVER", "eligible", declared)
    walk(child, "despatched", **{field: declared + over})
    _exact, walk, child, field = _parent(
        engine, seed, case, "FRU-M-EXACT", "shipped", declared + 100
    )
    walk(child, "sealed", **{field: declared + 60})
    walk(child, "despatched", **{field: 40})
    _below, walk, child, field = _parent(
        engine, seed, case, "FRU-M-BELOW", "delivered", declared + 200
    )
    walk(child, "despatched", **{field: declared + 200 - below})
    assert _findings(engine, case) == [_finding(case, over_id, declared + over, declared)]


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_shipped_and_delivered_parents_reported_in_state_order(engine: Engine, seed, case) -> None:
    declared, over = case[2], case[3]
    _exact, walk, child, field = _parent(engine, seed, case, "FRU-S-EXACT", "eligible", declared)
    walk(child, "despatched", **{field: declared})
    shipped_id, walk, child, field = _parent(
        engine, seed, case, "FRU-S-SHIP", "shipped", declared + 10
    )
    walk(child, "filled", **{field: declared + 10 + over})
    delivered_id, walk, child, field = _parent(
        engine, seed, case, "FRU-S-DELV", "delivered", declared + 20
    )
    walk(child, "lined", **{field: declared + 20 + over + 3})
    assert _findings(engine, case) == [
        _finding(case, shipped_id, declared + 10 + over, declared + 10),
        _finding(case, delivered_id, declared + 20 + over + 3, declared + 20),
    ]


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_cancelled_and_contracted_parents_are_excluded(engine: Engine, seed, case) -> None:
    declared, over = case[2], case[3]
    _cid, walk, child, field = _parent(engine, seed, case, "FRU-X-CANC", "cancelled", declared)
    walk(child, "despatched", **{field: declared + over})
    _kid, walk, child, field = _parent(
        engine, seed, case, "FRU-X-CONT", "contracted", declared + 30
    )
    walk(child, "despatched", **{field: declared + 30 + over + 5})
    assert _findings(engine, case) == []
