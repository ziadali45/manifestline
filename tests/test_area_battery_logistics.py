"""Outcome tests for the battery_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_battery_logistics import (
    battery_logistics_by_chemistry,
    battery_logistics_pipeline,
    battery_logistics_second_life_costs,
)

BEHAVIOUR_CASES = (
    (
        "traction_battery_consignment",
        "delivered>inspected",
        {
            "reference": "BAT-530",
            "chemistry": "lfp",
            "form_factor": "pack",
            "unit_count": 48,
            "freight_cents": 1240000,
            "ship_on": "2027-08-09",
        },
    ),
    (
        "traction_battery_soc_check",
        "certified>measured",
        {
            "code": "BSC-14",
            "pack_count": 48,
            "target_soc_bp": 3000,
            "measured_soc_bp": 2840,
            "check_cents": 96000,
            "measured_on": "2027-08-07",
        },
    ),
    (
        "traction_battery_thermal_case",
        "opened>lined",
        {
            "code": "BTC-29",
            "case_kind": "steel",
            "insulation_mm": 40,
            "vent_count": 4,
            "case_cents": 315000,
            "packed_on": "2027-08-08",
        },
    ),
    (
        "traction_battery_quarantine",
        "disposed>isolated",
        {
            "code": "BTQ-08",
            "damage_kind": "swelling",
            "quarantined_units": 3,
            "sensor_count": 6,
            "quarantine_cents": 142000,
            "isolated_on": "2027-08-06",
        },
    ),
    (
        "traction_battery_recycling_batch",
        "refined>sorted",
        {
            "code": "BRC-41",
            "recycler_name": "North Loop Recycling",
            "batch_weight_grams": 2850000,
            "recovery_bp": 9200,
            "recycling_cents": 428000,
            "collected_on": "2027-08-16",
        },
    ),
    (
        "traction_battery_second_life",
        "redeployed>tested",
        {
            "code": "BSL-66",
            "grade": "b",
            "module_count": 36,
            "capacity_bp": 7800,
            "assessment_cents": 216000,
            "tested_on": "2027-08-12",
        },
    ),
    (
        "traction_battery_fire_kit",
        "refilled>inspected",
        {
            "code": "BFK-19",
            "agent": "vermiculite",
            "canister_count": 8,
            "blanket_length_mm": 3000,
            "kit_cents": 88000,
            "inspected_on": "2027-08-05",
        },
    ),
    (
        "traction_battery_return_shipment",
        "credited>collected",
        {
            "code": "BRS-73",
            "return_reason": "warranty",
            "pallet_count": 6,
            "refund_bp": 6500,
            "return_cents": 264000,
            "collected_on": "2027-08-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_battery_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_battery_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "traction_battery_consignment",
        {
            "reference": "BAT-530-R1",
            "chemistry": "lfp",
            "form_factor": "pack",
            "freight_cents": 1240000,
        },
        {
            "reference": "BAT-530-R2",
            "chemistry": "nmc",
            "form_factor": "pack",
            "freight_cents": 486000,
        },
    )
    child = seed(
        "traction_battery_second_life",
        traction_battery_consignment=pid,
        code="BSL-66-R1",
        grade="b",
        module_count=36,
        assessment_cents=216000,
    )
    engine.transition(ACTOR, "traction_battery_second_life", child["id"], "tested")
    engine.transition(ACTOR, "traction_battery_second_life", child["id"], "graded")
    seed(
        "traction_battery_thermal_case",
        traction_battery_consignment=pid,
        code="BTC-29-R1",
        case_kind="steel",
        case_cents=315000,
    )
    assert battery_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "traction_battery_second_life_by_grade": {"b": 1},
        "traction_battery_thermal_case_by_state": {"prepared": 1},
    }
    assert battery_logistics_by_chemistry(engine, ACTOR) == {
        "freight_cents_by_chemistry": {"lfp": 1240000},
        "freight_total_cents": 1726000,
        "freight_known": 2,
    }
    assert battery_logistics_second_life_costs(engine, ACTOR) == {
        "graded_traction_battery_second_life_totals": {
            "assessment_cents": 216000,
            "module_count": 36,
        },
        "case_cents_by_state": {"prepared": 315000},
    }
