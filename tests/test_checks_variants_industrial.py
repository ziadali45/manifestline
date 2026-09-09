"""Variant depth for the industrial reconciliation checks.

Each check is exercised at its boundary, below it, summed over
several counted child states, and with cancelled or uncounted rows
that must not move the total; parent and child state eligibility
is pinned state by state with distinct declared quantities. The
parent is each area catalogue head and the counted child its
packing order, whose middle states are the counted ones.
"""

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker, seed_walk
from manifestline import catalog, checks_industrial
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (area, check, declared quantity); DETAILS aligns by index
CASES = [
    ("semiconductor_logistics", "chip-packed-cassettes-exceed-consignment", 317),
    ("wind_turbine_component_logistics", "turbine-component-secured-pieces-exceed-consignment", 29),
    ("rail_rolling_stock_logistics", "rolling-stock-coupled-vehicles-exceed-consignment", 53),
    ("ship_engine_logistics", "ship-engine-crated-engines-exceed-consignment", 11),
    ("transformer_logistics", "power-transformer-braced-units-exceed-consignment", 23),
    ("data_centre_equipment_logistics", "data-centre-packed-racks-exceed-consignment", 211),
    ("medical_imaging_logistics", "medical-imaging-crated-scanners-exceed-consignment", 17),
]
DETAILS = [
    "moisture packing orders sealed {total} cassettes against {declared} consigned",
    "securing orders lashed {total} turbine components against {declared} consigned",
    "coupling orders despatched {total} vehicles against {declared} consigned",
    "crating orders despatched {total} engines against {declared} consigned",
    "bracing orders despatched {total} transformer units against {declared} consigned",
    "shock packing orders despatched {total} racks against {declared} consigned",
    "crating orders despatched {total} scanners against {declared} consigned",
]


def _case(index: int):
    area, name, declared = CASES[index]
    entities = catalog.by_area(area)
    parent, child = entities[0], entities[6]
    field = next(f.name for f in parent.fields if f.kind == "count")
    return (
        name,
        parent.name,
        parent.states[1:4],
        parent.initial_state,
        field,
        child.name,
        child.states[1:4],
        declared,
        DETAILS[index],
    )


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_industrial.REGISTRY[name](engine, ACTOR, TODAY)


def _parent(
    engine: Engine, seed, case, ref: str, state: str, declared: int | None = None
) -> dict[str, Any]:
    _name, parent, eligible, initial, field, _child, _counted, base, _d = case
    if state == initial:
        states: tuple[str, ...] = ()
    elif state == "cancelled":
        states = ("cancelled",)
    else:
        states = eligible[: eligible.index(state) + 1]
    return seed_walk(
        engine,
        seed,
        parent,
        states,
        reference=ref,
        **{field: base if declared is None else declared},
    )


def _finding(case, parent_id: str, total: int, declared: int) -> dict[str, Any]:
    name, parent, *_rest, detail = case
    return {
        "check": name,
        "entity": parent,
        "id": parent_id,
        "detail": detail.format(total=total, declared=declared),
    }


IDS = [name for _area, name, _declared in CASES]
INDEXES = pytest.mark.parametrize("index", range(7), ids=IDS)


@INDEXES
def test_exactly_declared_is_clean(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, declared, _d = case
    row = _parent(engine, seed, case, "CHK-EXACT", eligible[0])
    child_walker(engine, seed, parent, row["id"])(child, "despatched", **{field: declared})
    assert _findings(engine, name) == []


@INDEXES
def test_one_below_declared_is_clean(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, counted, declared, _d = case
    row = _parent(engine, seed, case, "CHK-BELOW", eligible[1])
    walk = child_walker(engine, seed, parent, row["id"])
    walk(child, counted[0], **{field: declared - 4})
    walk(child, "despatched", **{field: 3})
    assert _findings(engine, name) == []


@INDEXES
def test_one_over_declared_is_a_finding(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, declared, _d = case
    row = _parent(engine, seed, case, "CHK-OVER", eligible[2])
    walk = child_walker(engine, seed, parent, row["id"])
    walk(child, "despatched", **{field: declared + 1})
    assert _findings(engine, name) == [_finding(case, row["id"], declared + 1, declared)]


@INDEXES
def test_counted_states_sum_together(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, counted, declared, _d = case
    row = _parent(engine, seed, case, "CHK-SUM", eligible[0])
    walk = child_walker(engine, seed, parent, row["id"])
    walk(child, counted[0], **{field: declared - 2})
    walk(child, counted[1], **{field: 5})
    walk(child, "despatched", **{field: 4})
    assert _findings(engine, name) == [_finding(case, row["id"], declared + 7, declared)]


@INDEXES
def test_cancelled_and_requested_children_do_not_count(engine, seed, index) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, declared, _d = case
    row = _parent(engine, seed, case, "CHK-CXL", eligible[0])
    walk = child_walker(engine, seed, parent, row["id"])
    walk(child, "cancelled", **{field: declared + 40})
    walk(child, "requested", **{field: declared + 41})
    walk(child, "despatched", **{field: declared - 1})
    assert _findings(engine, name) == []


@INDEXES
def test_ineligible_parent_states_are_clean(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, _e, initial, field, child, _c, declared, _d = case
    for ref, state in (("CHK-INIT", initial), ("CHK-CXL-P", "cancelled")):
        row = _parent(engine, seed, case, ref, state)
        walk = child_walker(engine, seed, parent, row["id"])
        walk(child, "despatched", **{field: declared + 9})
    assert _findings(engine, name) == []


@INDEXES
def test_only_the_over_parent_is_named(engine: Engine, seed, index: int) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, declared, _d = case
    under = _parent(engine, seed, case, "CHK-UNDER", eligible[0])
    exact = _parent(engine, seed, case, "CHK-EQ", eligible[0])
    over = _parent(engine, seed, case, "CHK-OVR", eligible[0])
    child_walker(engine, seed, parent, under["id"])(child, "despatched", **{field: declared - 3})
    child_walker(engine, seed, parent, exact["id"])(child, "despatched", **{field: declared})
    child_walker(engine, seed, parent, over["id"])(child, "despatched", **{field: declared + 6})
    assert _findings(engine, name) == [_finding(case, over["id"], declared + 6, declared)]


@INDEXES
def test_zero_declared_with_one_packed_is_a_finding(engine, seed, index) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, _declared, _d = case
    row = _parent(engine, seed, case, "CHK-ZERO", eligible[0], declared=0)
    child_walker(engine, seed, parent, row["id"])(child, "despatched", **{field: 1})
    assert _findings(engine, name) == [_finding(case, row["id"], 1, 0)]


ELIGIBLE = [(i, s) for i in range(7) for s in _case(i)[2]]
COUNTED = [(i, s) for i in range(7) for s in _case(i)[6]]


@pytest.mark.parametrize("index,state", ELIGIBLE, ids=[f"{CASES[i][1]}-{s}" for i, s in ELIGIBLE])
def test_each_eligible_parent_state_is_checked(engine, seed, index, state) -> None:
    case = _case(index)
    name, parent, _e, _i, field, child, _c, declared, _d = case
    row = _parent(engine, seed, case, "CHK-STATE", state)
    walk = child_walker(engine, seed, parent, row["id"])
    walk(child, "despatched", **{field: declared + 2})
    assert _findings(engine, name) == [_finding(case, row["id"], declared + 2, declared)]


@pytest.mark.parametrize("index,state", COUNTED, ids=[f"{_case(i)[5]}-{s}" for i, s in COUNTED])
def test_each_counted_child_state_counts(engine, seed, index, state) -> None:
    case = _case(index)
    name, parent, eligible, _i, field, child, _c, declared, _d = case
    row = _parent(engine, seed, case, "CHK-CHILD", eligible[0])
    child_walker(engine, seed, parent, row["id"])(child, state, **{field: declared + 3})
    assert _findings(engine, name) == [_finding(case, row["id"], declared + 3, declared)]
