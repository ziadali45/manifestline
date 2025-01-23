"""Outcome tests for the modular_housing catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_modular_housing import (
    modular_housing_by_home_type,
    modular_housing_pipeline,
    modular_housing_set_costs,
)

BEHAVIOUR_CASES = (
    (
        "modular_home_shipment",
        "delivered>fabricated",
        {
            "reference": "MH-118",
            "home_type": "detached",
            "module_count": 4,
            "module_length_mm": 12800,
            "freight_cents": 1960000,
            "dispatch_on": "2028-01-17",
        },
    ),
    (
        "modular_module_manifest",
        "sealed>itemised",
        {
            "code": "MMM-25",
            "room_type": "kitchen",
            "fixture_count": 18,
            "module_weight_grams": 14200000,
            "manifest_cents": 46000,
            "sealed_on": "2028-01-14",
        },
    ),
    (
        "modular_foundation_readiness",
        "ready>surveyed",
        {
            "code": "MFR-39",
            "foundation_type": "screw_pile",
            "level_tolerance_mm": 3,
            "anchor_count": 28,
            "readiness_cents": 132000,
            "surveyed_on": "2028-01-10",
        },
    ),
    (
        "modular_set_day_plan",
        "set>briefed",
        {
            "code": "MSD-12",
            "lift_sequence": "modules 1-4, west to east",
            "crane_hours": 9,
            "crew_count": 11,
            "set_cents": 845000,
            "set_on": "2028-01-19",
        },
    ),
    (
        "modular_escort_permit",
        "completed>approved",
        {
            "code": "MEP-47",
            "route_class": "wide_load",
            "escort_vehicles": 2,
            "route_kilometres": 164,
            "permit_cents": 78000,
            "valid_on": "2028-01-17",
        },
    ),
    (
        "modular_utility_hookup",
        "certified>booked",
        {
            "code": "MUH-63",
            "utility": "electricity",
            "meter_reading_count": 12480,
            "trench_length_mm": 18500,
            "hookup_cents": 214000,
            "connected_on": "2028-01-24",
        },
    ),
    (
        "modular_weatherproofing_check",
        "sealed>inspected",
        {
            "code": "MWC-29",
            "membrane_type": "epdm",
            "joint_count": 16,
            "moisture_bp": 980,
            "weatherproofing_cents": 96500,
            "checked_on": "2028-01-21",
        },
    ),
    (
        "modular_handover_pack",
        "acknowledged>reviewed",
        {
            "code": "MHP-54",
            "warranty_years": 10,
            "manual_count": 6,
            "key_count": 8,
            "handover_cents": 31500,
            "issued_on": "2028-01-28",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_modular_housing_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_modular_housing_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "modular_home_shipment",
        {"reference": "MH-R1", "home_type": "detached", "freight_cents": 1960000},
        {"reference": "MH-R2", "home_type": "annexe", "freight_cents": 640000},
    )
    child = seed(
        "modular_set_day_plan",
        modular_home_shipment=pid,
        code="MSD-R1",
        lift_sequence="modules 1-4, west to east",
        crew_count=11,
        set_cents=845000,
    )
    engine.transition(ACTOR, "modular_set_day_plan", child["id"], "briefed")
    engine.transition(ACTOR, "modular_set_day_plan", child["id"], "lifting")
    engine.transition(ACTOR, "modular_set_day_plan", child["id"], "set")
    seed(
        "modular_module_manifest",
        modular_home_shipment=pid,
        code="MMM-R1",
        room_type="kitchen",
        fixture_count=24,
        manifest_cents=18600,
    )
    seed(
        "modular_utility_hookup",
        modular_home_shipment=pid,
        code="MUH-R1",
        utility="electricity",
        hookup_cents=214000,
    )
    assert modular_housing_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "manifests_by_room": {"kitchen": 1},
        "hookups_by_state": {"requested": 1},
    }
    assert modular_housing_by_home_type(engine, ACTOR) == {
        "freight_cents_by_home_type": {"detached": 1960000},
        "freight_total_cents": 2600000,
        "freight_known": 2,
    }
    assert modular_housing_set_costs(engine, ACTOR) == {
        "set_day_totals": {"set_cents": 845000, "crew_count": 11},
        "hookup_cents_by_state": {"requested": 214000},
    }
