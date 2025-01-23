"""Outcome tests for the motorsport_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_motorsport_logistics import (
    motorsport_logistics_by_series,
    motorsport_logistics_pipeline,
    motorsport_logistics_tyre_costs,
)

BEHAVIOUR_CASES = (
    (
        "motorsport_consignment",
        "returned>packed",
        {
            "reference": "MSP-410",
            "series": "endurance",
            "cargo_kind": "race_car",
            "crate_count": 26,
            "freight_cents": 9840000,
            "ship_on": "2027-06-14",
        },
    ),
    (
        "motorsport_carnet",
        "discharged>lodged",
        {
            "code": "MCA-18",
            "issuing_chamber": "motorsport federation office",
            "vehicle_count": 4,
            "border_crossings": 6,
            "guarantee_cents": 2500000,
            "valid_until": "2027-12-31",
        },
    ),
    (
        "motorsport_tyre_set",
        "scrapped>shipped",
        {
            "code": "MTY-72",
            "compound": "medium",
            "set_count": 14,
            "tread_depth_mm": 7,
            "tyre_cents": 1960000,
            "fitted_on": "2027-06-18",
        },
    ),
    (
        "motorsport_pit_kit",
        "repacked>sealed",
        {
            "code": "MPK-33",
            "kit_kind": "pit_wall",
            "case_count": 18,
            "case_weight_grams": 1240000,
            "kit_cents": 845000,
            "packed_on": "2027-06-13",
        },
    ),
    (
        "motorsport_fuel_rig",
        "emptied>filled",
        {
            "code": "MFR-09",
            "fuel_grade": "race_102",
            "drum_count": 12,
            "litres_count": 2400,
            "ullage_bp": 450,
            "rig_cents": 672000,
            "filled_on": "2027-06-15",
        },
    ),
    (
        "motorsport_spares_case",
        "restocked>checked",
        {
            "code": "MSC-54",
            "part_family": "gearbox",
            "part_count": 9,
            "case_weight_grams": 386000,
            "case_cents": 1125000,
            "dispatched_on": "2027-06-14",
        },
    ),
    (
        "motorsport_catering_load",
        "consumed>prepared",
        {
            "code": "MCL-21",
            "service_style": "hospitality",
            "covers_count": 180,
            "coolbox_count": 16,
            "catering_cents": 438000,
            "service_on": "2027-06-19",
        },
    ),
    (
        "motorsport_return_leg",
        "closed>booked",
        {
            "code": "MRL-47",
            "return_mode": "air",
            "pallet_count": 22,
            "damage_count": 0,
            "return_cents": 7210000,
            "departs_on": "2027-06-22",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_motorsport_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_motorsport_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "motorsport_consignment",
        {
            "reference": "MSP-410-R1",
            "series": "endurance",
            "cargo_kind": "race_car",
            "freight_cents": 9840000,
        },
        {
            "reference": "MSP-410-R2",
            "series": "rally",
            "cargo_kind": "race_car",
            "freight_cents": 2140000,
        },
    )
    child = seed(
        "motorsport_tyre_set",
        motorsport_consignment=pid,
        code="MTY-72-R1",
        compound="medium",
        set_count=14,
        tyre_cents=1960000,
    )
    engine.transition(ACTOR, "motorsport_tyre_set", child["id"], "shipped")
    engine.transition(ACTOR, "motorsport_tyre_set", child["id"], "fitted")
    seed(
        "motorsport_pit_kit",
        motorsport_consignment=pid,
        code="MPK-33-R1",
        kit_kind="pit_wall",
        kit_cents=845000,
    )
    assert motorsport_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "motorsport_tyre_set_by_compound": {"medium": 1},
        "motorsport_pit_kit_by_state": {"prepared": 1},
    }
    assert motorsport_logistics_by_series(engine, ACTOR) == {
        "freight_cents_by_series": {"endurance": 9840000},
        "freight_total_cents": 11980000,
        "freight_known": 2,
    }
    assert motorsport_logistics_tyre_costs(engine, ACTOR) == {
        "fitted_motorsport_tyre_set_totals": {"tyre_cents": 1960000, "set_count": 14},
        "kit_cents_by_state": {"prepared": 845000},
    }
