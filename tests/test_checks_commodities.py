"""Commodity reconciliation checks (tea through millet): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_commodities
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "tea-packed-chests-exceed-consignment",
        "tea_consignment",
        "blended",
        "chest_count",
        "tea_chest_packing_order",
        "chest packing orders sealed 11 chests against 10 consigned",
    ),
    (
        "sesame-bagged-bags-exceed-consignment",
        "sesame_consignment",
        "cleaned",
        "bag_count",
        "sesame_bagging_order",
        "bagging orders stitched 11 sesame bags against 10 consigned",
    ),
    (
        "flax-pressed-bales-exceed-consignment",
        "flax_consignment",
        "scotched",
        "bale_count",
        "flax_bale_pressing_order",
        "bale pressing orders wrapped 11 flax bales against 10 consigned",
    ),
    (
        "hemp-wrapped-bales-exceed-consignment",
        "hemp_consignment",
        "decorticated",
        "bale_count",
        "hemp_bale_wrapping_order",
        "bale wrapping orders strapped 11 hemp bales against 10 consigned",
    ),
    (
        "sisal-pressed-bales-exceed-consignment",
        "sisal_consignment",
        "graded",
        "bale_count",
        "sisal_bale_pressing_order",
        "bale pressing orders hooped 11 sisal bales against 10 consigned",
    ),
    (
        "coir-strapped-bales-exceed-consignment",
        "coir_consignment",
        "cured",
        "bale_count",
        "coir_bale_strapping_order",
        "bale strapping orders compressed 11 coir bales against 10 consigned",
    ),
    (
        "ramie-packed-bales-exceed-consignment",
        "ramie_consignment",
        "degummed",
        "bale_count",
        "ramie_bale_packing_order",
        "bale packing orders stitched 11 ramie bales against 10 consigned",
    ),
    (
        "quinoa-packed-bags-exceed-consignment",
        "quinoa_consignment",
        "packed",
        "bag_count",
        "quinoa_packing_order",
        "packing orders sealed 11 quinoa bags against 10 consigned",
    ),
    (
        "lentil-packed-bags-exceed-consignment",
        "lentil_consignment",
        "packed",
        "bag_count",
        "lentil_packing_order",
        "packing orders sealed 11 lentil bags against 10 consigned",
    ),
    (
        "chickpea-packed-bags-exceed-consignment",
        "chickpea_consignment",
        "packed",
        "bag_count",
        "chickpea_packing_order",
        "packing orders sealed 11 chickpea bags against 10 consigned",
    ),
    (
        "soybean-bagged-bags-exceed-consignment",
        "soybean_consignment",
        "bagged",
        "bag_count",
        "soybean_bagging_order",
        "bagging orders sealed 11 soybean bags against 10 consigned",
    ),
    (
        "maize-loaded-wagons-exceed-shipment",
        "maize_export_shipment",
        "loaded",
        "wagon_count",
        "maize_loading_order",
        "loading orders despatched 11 wagons against 10 contracted for shipment",
    ),
    (
        "sorghum-packed-bags-exceed-consignment",
        "sorghum_consignment",
        "packed",
        "bag_count",
        "sorghum_packing_order",
        "packing orders sealed 11 sorghum bags against 10 consigned",
    ),
    (
        "millet-packed-bags-exceed-consignment",
        "millet_consignment",
        "packed",
        "bag_count",
        "millet_packing_order",
        "packing orders sealed 11 millet bags against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_commodities.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_commodities.REGISTRY) == sorted(case[0] for case in CASES)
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
    assert {name: _findings(engine, name) for name in checks_commodities.REGISTRY} == {
        name: [] for name in checks_commodities.REGISTRY
    }
