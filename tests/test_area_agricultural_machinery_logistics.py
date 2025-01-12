"""Outcome tests for the agricultural_machinery_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_agricultural_machinery_logistics import (
    agricultural_machinery_logistics_by_machine_kind,
    agricultural_machinery_logistics_pipeline,
    agricultural_machinery_logistics_spare_parts_kit_costs,
)

BEHAVIOUR_CASES = (
    (
        "farm_machinery_consignment",
        "delivered>loaded",
        {
            "reference": "AGM-341",
            "machine_kind": "tractor",
            "unit_count": 22,
            "freight_cents": 2640000,
            "ship_on": "2028-07-03",
        },
    ),
    (
        "farm_machinery_unit_preparation",
        "loaded>washed",
        {
            "code": "FMUP-15",
            "depot_name": "Export machinery depot",
            "unit_count": 22,
            "preparation_cents": 186000,
            "prepared_on": "2028-06-30",
        },
    ),
    (
        "farm_machinery_wheel_set",
        "delivered>crated",
        {
            "code": "FMWS-24",
            "tyre_size": "650/65R38",
            "set_count": 22,
            "set_weight_grams": 96800000,
            "crating_cents": 134000,
            "crated_on": "2028-07-01",
        },
    ),
    (
        "farm_machinery_header_trailer_load",
        "delivered>loaded",
        {
            "code": "FMHT-33",
            "header_width_mm": 9200,
            "load_weight_grams": 184000000,
            "transport_cents": 247000,
            "loaded_on": "2028-07-02",
        },
    ),
    (
        "farm_machinery_plant_health_inspection",
        "cleaned>inspected",
        {
            "code": "FMPH-42",
            "soil_residue_bp": 4,
            "seed_count": 0,
            "inspection_cents": 62000,
            "inspected_on": "2028-06-29",
        },
    ),
    (
        "farm_machinery_battery_isolation",
        "reconnected>isolated",
        {
            "code": "FMBI-51",
            "battery_count": 44,
            "terminal_covers": True,
            "isolation_cents": 28000,
            "isolated_on": "2028-07-01",
        },
    ),
    (
        "farm_machinery_dealer_delivery",
        "refused>despatched",
        {
            "code": "FMDD-60",
            "dealer_name": "Valley farm equipment",
            "unit_count": 6,
            "delivery_cents": 158000,
            "delivered_on": "2028-07-09",
        },
    ),
    (
        "farm_machinery_spare_parts_kit",
        "delivered>packed",
        {
            "code": "FMSP-69",
            "kit_kind": "filters",
            "kit_count": 22,
            "kit_weight_grams": 13200000,
            "kit_cents": 84000,
            "packed_on": "2028-07-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_agricultural_machinery_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_agricultural_machinery_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "farm_machinery_consignment",
        {
            "reference": "AGM-341-R1",
            "machine_kind": "tractor",
            "freight_cents": 2640000,
        },
        {
            "reference": "AGM-341-R2",
            "machine_kind": "combine_harvester",
            "freight_cents": 3180000,
        },
    )
    child = seed(
        "farm_machinery_spare_parts_kit",
        farm_machinery_consignment=pid,
        code="FMSP-69-R1",
        kit_kind="filters",
        kit_count=22,
        kit_cents=84000,
    )
    engine.transition(ACTOR, "farm_machinery_spare_parts_kit", child["id"], "packed")
    engine.transition(ACTOR, "farm_machinery_spare_parts_kit", child["id"], "despatched")
    engine.transition(ACTOR, "farm_machinery_spare_parts_kit", child["id"], "delivered")
    seed(
        "farm_machinery_plant_health_inspection",
        farm_machinery_consignment=pid,
        code="FMPH-42-R1",
        inspection_cents=62000,
    )
    assert agricultural_machinery_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "farm_machinery_spare_parts_kit_by_kit_kind": {"filters": 1},
        "farm_machinery_plant_health_inspection_by_state": {"scheduled": 1},
    }
    assert agricultural_machinery_logistics_by_machine_kind(engine, ACTOR) == {
        "freight_cents_by_machine_kind": {"tractor": 2640000},
        "freight_total_cents": 5820000,
        "freight_known": 2,
    }
    assert agricultural_machinery_logistics_spare_parts_kit_costs(engine, ACTOR) == {
        "delivered_farm_machinery_spare_parts_kit_totals": {
            "kit_cents": 84000,
            "kit_count": 22,
        },
        "inspection_cents_by_state": {"scheduled": 62000},
    }
