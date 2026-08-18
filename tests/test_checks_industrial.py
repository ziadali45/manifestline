"""Industrial reconciliation checks (semiconductors through medical
imaging): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_industrial
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "chip-packed-cassettes-exceed-consignment",
        "chip_consignment",
        "packed",
        "cassette_count",
        "chip_moisture_packing_order",
        "moisture packing orders sealed 11 cassettes against 10 consigned",
    ),
    (
        "turbine-component-secured-pieces-exceed-consignment",
        "turbine_component_consignment",
        "marshalled",
        "piece_count",
        "turbine_component_securing_order",
        "securing orders lashed 11 turbine components against 10 consigned",
    ),
    (
        "rolling-stock-coupled-vehicles-exceed-consignment",
        "rolling_stock_consignment",
        "formed",
        "vehicle_count",
        "rolling_stock_coupling_order",
        "coupling orders despatched 11 vehicles against 10 consigned",
    ),
    (
        "ship-engine-crated-engines-exceed-consignment",
        "ship_engine_consignment",
        "crated",
        "engine_count",
        "ship_engine_crating_order",
        "crating orders despatched 11 engines against 10 consigned",
    ),
    (
        "power-transformer-braced-units-exceed-consignment",
        "power_transformer_consignment",
        "preserved",
        "unit_count",
        "power_transformer_bracing_order",
        "bracing orders despatched 11 transformer units against 10 consigned",
    ),
    (
        "data-centre-packed-racks-exceed-consignment",
        "data_centre_consignment",
        "integrated",
        "rack_count",
        "data_centre_shock_packing_order",
        "shock packing orders despatched 11 racks against 10 consigned",
    ),
    (
        "medical-imaging-crated-scanners-exceed-consignment",
        "medical_imaging_consignment",
        "shielded",
        "scanner_count",
        "medical_imaging_crating_order",
        "crating orders despatched 11 scanners against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_industrial.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_industrial.REGISTRY) == sorted(case[0] for case in CASES)
    assert len(CASES) == 7


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_packed_child_exceeds_declared(engine: Engine, seed, case) -> None:
    name, parent_entity, parent_state, field, child_entity, detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="IND-1", **{field: 10}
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
        engine, seed, parent_entity, (parent_state,), reference="IND-2", **{field: 10}
    )
    child_walker(engine, seed, parent_entity, parent["id"])(
        child_entity, "despatched", **{field: 10}
    )
    assert _findings(engine, name) == []


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert {name: _findings(engine, name) for name in checks_industrial.REGISTRY} == {
        name: [] for name in checks_industrial.REGISTRY
    }
