"""Reconciliation check variants for bulk cargo consignments.

Scenarios cover the exact boundary, below it, one unit over
through several counted child states, excluded parent and child
states, several consignments at once and a zero declaration.
"""

from __future__ import annotations

from collections import deque
from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker
from manifestline import catalog, checks_bulk_cargo
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, counted parent state, initial state, count field,
#  child, counted child states, excluded child state, detail template)
SPECS: list[tuple[Any, ...]] = [
    (
        "bauxite-loaded-barges-exceed-consignment",
        "bauxite_consignment",
        "washed",
        "contracted",
        "barge_count",
        "bauxite_barge_loading_order",
        ("filled", "trimmed", "despatched"),
        "berthed",
        "barge loading orders trimmed {total} barges against {declared} consigned",
    ),
    (
        "alumina-bagged-bags-exceed-consignment",
        "alumina_consignment",
        "bagged",
        "contracted",
        "bag_count",
        "alumina_bagging_order",
        ("filled", "sealed", "palletised", "despatched"),
        "requested",
        "bagging orders sealed {total} alumina bags against {declared} consigned",
    ),
    (
        "urea-palletised-pallets-exceed-consignment",
        "urea_consignment",
        "conditioned",
        "booked",
        "pallet_count",
        "urea_palletising_order",
        ("stacked", "wrapped", "labelled", "despatched"),
        "requested",
        "palletising orders wrapped {total} urea pallets against {declared} consigned",
    ),
    (
        "sulphur-loaded-hoppers-exceed-consignment",
        "sulphur_consignment",
        "formed",
        "contracted",
        "hopper_count",
        "sulphur_hopper_loading_order",
        ("filled", "sealed", "despatched"),
        "spotted",
        "hopper loading orders sealed {total} sulphur hoppers against {declared} consigned",
    ),
    (
        "bitumen-filled-drums-exceed-consignment",
        "bitumen_consignment",
        "heated",
        "contracted",
        "drum_count",
        "bitumen_drum_filling_order",
        ("filled", "sealed", "despatched"),
        "staged",
        "drum filling orders sealed {total} bitumen drums against {declared} consigned",
    ),
    (
        "ethanol-loaded-tanks-exceed-consignment",
        "ethanol_consignment",
        "denatured",
        "contracted",
        "tank_count",
        "ethanol_tank_loading_order",
        ("filled", "sealed", "despatched"),
        "berthed",
        "tank loading orders sealed {total} ethanol tanks against {declared} consigned",
    ),
]

# (spec index, reference prefix, parents, expected findings)
# parent: (state, declared, ((child state, count), ...))
# finding: (parent index, exact detail)
CASES: list[tuple[Any, ...]] = [
    (
        0,
        "CHK-96-0",
        (
            (
                "washed",
                96,
                (("filled", 32), ("despatched", 64), ("berthed", 288), ("cancelled", 192)),
            ),
        ),
        (),
    ),
    (0, "CHK-96-1", (("washed", 103, (("despatched", 102),)),), ()),
    (
        0,
        "CHK-96-2",
        (("washed", 113, (("filled", 38), ("trimmed", 38), ("despatched", 38))),),
        ((0, "barge loading orders trimmed 114 barges against 113 consigned"),),
    ),
    (
        0,
        "CHK-96-3",
        (("contracted", 119, (("despatched", 186),)), ("cancelled", 125, (("despatched", 187),))),
        (),
    ),
    (
        0,
        "CHK-96-4",
        (
            ("delivered", 127, (("despatched", 140),)),
            ("shipped", 133, (("filled", 132),)),
            ("washed", 137, (("despatched", 137),)),
        ),
        ((0, "barge loading orders trimmed 140 barges against 127 consigned"),),
    ),
    (
        0,
        "CHK-96-5",
        (("washed", 0, (("filled", 1),)), ("washed", 139, ())),
        ((0, "barge loading orders trimmed 1 barges against 0 consigned"),),
    ),
    (
        1,
        "CHK-1754-0",
        (
            (
                "bagged",
                1754,
                (("filled", 584), ("despatched", 1170), ("requested", 5262), ("cancelled", 3508)),
            ),
        ),
        (),
    ),
    (1, "CHK-1754-1", (("bagged", 1761, (("despatched", 1760),)),), ()),
    (
        1,
        "CHK-1754-2",
        (
            (
                "bagged",
                1771,
                (("filled", 443), ("sealed", 443), ("palletised", 443), ("despatched", 443)),
            ),
        ),
        ((0, "bagging orders sealed 1772 alumina bags against 1771 consigned"),),
    ),
    (
        1,
        "CHK-1754-3",
        (
            ("contracted", 1777, (("despatched", 1844),)),
            ("cancelled", 1783, (("despatched", 1845),)),
        ),
        (),
    ),
    (
        1,
        "CHK-1754-4",
        (
            ("delivered", 1785, (("despatched", 1798),)),
            ("shipped", 1791, (("filled", 1790),)),
            ("bagged", 1795, (("despatched", 1795),)),
        ),
        ((0, "bagging orders sealed 1798 alumina bags against 1785 consigned"),),
    ),
    (
        1,
        "CHK-1754-5",
        (("bagged", 0, (("filled", 2),)), ("bagged", 1797, ())),
        ((0, "bagging orders sealed 2 alumina bags against 0 consigned"),),
    ),
    (
        2,
        "CHK-632-0",
        (
            (
                "conditioned",
                632,
                (("stacked", 210), ("despatched", 422), ("requested", 1896), ("cancelled", 1264)),
            ),
        ),
        (),
    ),
    (2, "CHK-632-1", (("conditioned", 639, (("despatched", 638),)),), ()),
    (
        2,
        "CHK-632-2",
        (
            (
                "conditioned",
                649,
                (("stacked", 162), ("wrapped", 162), ("labelled", 162), ("despatched", 164)),
            ),
        ),
        ((0, "palletising orders wrapped 650 urea pallets against 649 consigned"),),
    ),
    (
        2,
        "CHK-632-3",
        (("booked", 655, (("despatched", 722),)), ("cancelled", 661, (("despatched", 723),))),
        (),
    ),
    (
        2,
        "CHK-632-4",
        (
            ("delivered", 663, (("despatched", 676),)),
            ("shipped", 669, (("stacked", 668),)),
            ("conditioned", 673, (("despatched", 673),)),
        ),
        ((0, "palletising orders wrapped 676 urea pallets against 663 consigned"),),
    ),
    (
        2,
        "CHK-632-5",
        (("conditioned", 0, (("stacked", 3),)), ("conditioned", 675, ())),
        ((0, "palletising orders wrapped 3 urea pallets against 0 consigned"),),
    ),
    (
        3,
        "CHK-164-0",
        (
            (
                "formed",
                164,
                (("filled", 54), ("despatched", 110), ("spotted", 492), ("cancelled", 328)),
            ),
        ),
        (),
    ),
    (3, "CHK-164-1", (("formed", 171, (("despatched", 170),)),), ()),
    (
        3,
        "CHK-164-2",
        (("formed", 181, (("filled", 60), ("sealed", 60), ("despatched", 62))),),
        ((0, "hopper loading orders sealed 182 sulphur hoppers against 181 consigned"),),
    ),
    (
        3,
        "CHK-164-3",
        (("contracted", 187, (("despatched", 254),)), ("cancelled", 193, (("despatched", 255),))),
        (),
    ),
    (
        3,
        "CHK-164-4",
        (
            ("delivered", 195, (("despatched", 208),)),
            ("shipped", 201, (("filled", 200),)),
            ("formed", 205, (("despatched", 205),)),
        ),
        ((0, "hopper loading orders sealed 208 sulphur hoppers against 195 consigned"),),
    ),
    (
        3,
        "CHK-164-5",
        (("formed", 0, (("filled", 4),)), ("formed", 207, ())),
        ((0, "hopper loading orders sealed 4 sulphur hoppers against 0 consigned"),),
    ),
    (
        4,
        "CHK-2330-0",
        (
            (
                "heated",
                2330,
                (("filled", 776), ("despatched", 1554), ("staged", 6990), ("cancelled", 4660)),
            ),
        ),
        (),
    ),
    (4, "CHK-2330-1", (("heated", 2337, (("despatched", 2336),)),), ()),
    (
        4,
        "CHK-2330-2",
        (("heated", 2347, (("filled", 782), ("sealed", 782), ("despatched", 784))),),
        ((0, "drum filling orders sealed 2348 bitumen drums against 2347 consigned"),),
    ),
    (
        4,
        "CHK-2330-3",
        (
            ("contracted", 2353, (("despatched", 2420),)),
            ("cancelled", 2359, (("despatched", 2421),)),
        ),
        (),
    ),
    (
        4,
        "CHK-2330-4",
        (
            ("delivered", 2361, (("despatched", 2374),)),
            ("shipped", 2367, (("filled", 2366),)),
            ("heated", 2371, (("despatched", 2371),)),
        ),
        ((0, "drum filling orders sealed 2374 bitumen drums against 2361 consigned"),),
    ),
    (
        4,
        "CHK-2330-5",
        (("heated", 0, (("filled", 5),)), ("heated", 2373, ())),
        ((0, "drum filling orders sealed 5 bitumen drums against 0 consigned"),),
    ),
    (
        5,
        "CHK-110-0",
        (
            (
                "denatured",
                110,
                (("filled", 36), ("despatched", 74), ("berthed", 330), ("cancelled", 220)),
            ),
        ),
        (),
    ),
    (5, "CHK-110-1", (("denatured", 117, (("despatched", 116),)),), ()),
    (
        5,
        "CHK-110-2",
        (("denatured", 127, (("filled", 42), ("sealed", 42), ("despatched", 44))),),
        ((0, "tank loading orders sealed 128 ethanol tanks against 127 consigned"),),
    ),
    (
        5,
        "CHK-110-3",
        (("contracted", 133, (("despatched", 200),)), ("cancelled", 139, (("despatched", 201),))),
        (),
    ),
    (
        5,
        "CHK-110-4",
        (
            ("delivered", 141, (("despatched", 154),)),
            ("shipped", 147, (("filled", 146),)),
            ("denatured", 151, (("despatched", 151),)),
        ),
        ((0, "tank loading orders sealed 154 ethanol tanks against 141 consigned"),),
    ),
    (
        5,
        "CHK-110-5",
        (("denatured", 0, (("filled", 6),)), ("denatured", 153, ())),
        ((0, "tank loading orders sealed 6 ethanol tanks against 0 consigned"),),
    ),
]


def _walk_to(engine: Engine, entity: str, record_id: str, target: str) -> None:
    declared = catalog.entity(entity)
    routes = {declared.states[0]: ()}
    queue = deque([declared.states[0]])
    while queue:
        state = queue.popleft()
        for source, nxt in declared.transitions:
            if source == state and nxt not in routes:
                routes[nxt] = routes[state] + (nxt,)
                queue.append(nxt)
    for state in routes[target]:
        engine.transition(ACTOR, entity, record_id, state)


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_check_variants(engine: Engine, seed, case) -> None:
    index, prefix, parents, expected = case
    name, parent, _counted, _initial, field, child = SPECS[index][:6]
    parent_ids = []
    for number, (state, declared, children) in enumerate(parents):
        seeded = seed(parent, reference=f"{prefix}-{number}", **{field: declared})
        _walk_to(engine, parent, seeded["id"], state)
        parent_ids.append(seeded["id"])
        walk = child_walker(engine, seed, parent, seeded["id"])
        for child_state, count in children:
            walk(child, child_state, **{field: count})
    findings = checks_bulk_cargo.REGISTRY[name](engine, ACTOR, TODAY)
    assert findings == [
        {"check": name, "entity": parent, "id": parent_ids[idx], "detail": detail}
        for idx, detail in expected
    ]


def test_check_registry_and_empty(engine: Engine) -> None:
    assert sorted(checks_bulk_cargo.REGISTRY) == sorted(spec[0] for spec in SPECS)
    for name, check in checks_bulk_cargo.REGISTRY.items():
        assert check(engine, ACTOR, TODAY) == [], name
