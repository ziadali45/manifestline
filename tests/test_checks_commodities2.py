"""Commodity reconciliation checks (zinc concentrate through perlite): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_commodities2
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "zinc-bagged-bags-exceed-consignment",
        "zinc_concentrate_consignment",
        "stockpiled",
        "bag_count",
        "zinc_concentrate_bagging_order",
        "bagging orders sealed 11 zinc concentrate bags against 10 consigned",
    ),
    (
        "lead-sealed-bags-exceed-consignment",
        "lead_concentrate_consignment",
        "sealed",
        "bag_count",
        "lead_concentrate_sealed_bagging_order",
        "sealed bagging orders filled 11 lead concentrate bags against 10 consigned",
    ),
    (
        "tin-drummed-drums-exceed-consignment",
        "tin_concentrate_consignment",
        "drummed",
        "drum_count",
        "tin_concentrate_drumming_order",
        "drumming orders sealed 11 tin concentrate drums against 10 consigned",
    ),
    (
        "cobalt-drummed-drums-exceed-consignment",
        "cobalt_consignment",
        "drummed",
        "drum_count",
        "cobalt_drumming_order",
        "drumming orders sealed 11 cobalt drums against 10 consigned",
    ),
    (
        "tungsten-drummed-drums-exceed-consignment",
        "tungsten_consignment",
        "drummed",
        "drum_count",
        "tungsten_drumming_order",
        "drumming orders sealed 11 tungsten drums against 10 consigned",
    ),
    (
        "molybdenum-drummed-drums-exceed-consignment",
        "molybdenum_consignment",
        "drummed",
        "drum_count",
        "molybdenum_drumming_order",
        "drumming orders sealed 11 molybdenum drums against 10 consigned",
    ),
    (
        "vanadium-drummed-drums-exceed-consignment",
        "vanadium_consignment",
        "drummed",
        "drum_count",
        "vanadium_drumming_order",
        "drumming orders sealed 11 vanadium drums against 10 consigned",
    ),
    (
        "slate-crated-crates-exceed-consignment",
        "slate_consignment",
        "split",
        "crate_count",
        "slate_crating_order",
        "crating orders strapped 11 slate crates against 10 consigned",
    ),
    (
        "limestone-loaded-wagons-exceed-consignment",
        "limestone_consignment",
        "crushed",
        "wagon_count",
        "limestone_loading_order",
        "loading orders weighed 11 limestone wagons against 10 consigned",
    ),
    (
        "silica-bagged-bulk-bags-exceed-consignment",
        "silica_sand_consignment",
        "washed",
        "bulk_bag_count",
        "silica_sand_bagging_order",
        "bagging orders palletised 11 silica sand bulk bags against 10 consigned",
    ),
    (
        "feldspar-bagged-bulk-bags-exceed-consignment",
        "feldspar_consignment",
        "milled",
        "bulk_bag_count",
        "feldspar_bagging_order",
        "bagging orders palletised 11 feldspar bulk bags against 10 consigned",
    ),
    (
        "kaolin-palletised-pallets-exceed-consignment",
        "kaolin_consignment",
        "refined",
        "pallet_count",
        "kaolin_bagging_order",
        "bagging orders palletised 11 kaolin pallets against 10 consigned",
    ),
    (
        "bentonite-bagged-bulk-bags-exceed-consignment",
        "bentonite_consignment",
        "activated",
        "bulk_bag_count",
        "bentonite_bagging_order",
        "bagging orders palletised 11 bentonite bulk bags against 10 consigned",
    ),
    (
        "perlite-bagged-bulk-bags-exceed-consignment",
        "perlite_consignment",
        "expanded",
        "bulk_bag_count",
        "perlite_bagging_order",
        "bagging orders palletised 11 perlite bulk bags against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_commodities2.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_commodities2.REGISTRY) == sorted(case[0] for case in CASES)
    assert len(CASES) == 14


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_packed_child_exceeds_declared(engine: Engine, seed, case) -> None:
    name, parent_entity, parent_state, field, child_entity, detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="COM-1", **{field: 10}
    )
    walk = child_walker(engine, seed, parent_entity, parent["id"])
    walk(child_entity, "despatched", **{field: 11})
    walk(child_entity, "requested", **{field: 99})
    assert _findings(engine, name) == [
        {"check": name, "entity": parent_entity, "id": parent["id"], "detail": detail}
    ]


@pytest.mark.parametrize("case", CASES[:3], ids=[case[0] for case in CASES[:3]])
def test_packed_child_within_declared_is_clean(engine: Engine, seed, case) -> None:
    name, parent_entity, parent_state, field, child_entity, _detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="COM-2", **{field: 10}
    )
    child_walker(engine, seed, parent_entity, parent["id"])(
        child_entity, "despatched", **{field: 10}
    )
    assert _findings(engine, name) == []


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert {name: _findings(engine, name) for name in checks_commodities2.REGISTRY} == {
        name: [] for name in checks_commodities2.REGISTRY
    }
