"""Outcome tests for the chassis_pooling catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_chassis_pooling import (
    chassis_pooling_by_pool_model,
    chassis_pooling_pipeline,
    chassis_pooling_unit_costs,
)

BEHAVIOUR_CASES = (
    (
        "chassis_pool_agreement",
        "closed>active",
        {
            "reference": "CHP-410",
            "pool_model": "cooperative",
            "region": "central",
            "chassis_count": 240,
            "freight_cents": 1240000,
            "start_on": "2027-08-03",
        },
    ),
    (
        "chassis_pool_unit",
        "available>inspected",
        {
            "code": "CPU-71",
            "size_kind": "forty",
            "axle_count": 2,
            "tare_grams": 3200000,
            "daily_rate_cents": 4500,
            "registered_on": "2027-08-04",
        },
    ),
    (
        "chassis_pool_inspection",
        "passed>inspected",
        {
            "code": "CPI-19",
            "tyre_count": 8,
            "tread_depth_mm": 9,
            "defect_count": 1,
            "inspection_cents": 18500,
            "inspected_on": "2027-08-05",
        },
    ),
    (
        "chassis_pool_dispatch",
        "billed>released",
        {
            "code": "CPD-63",
            "driver_name": "Marta Ellison",
            "trip_count": 3,
            "loaded_grams": 18400000,
            "dispatch_cents": 39200,
            "released_on": "2027-08-06",
        },
    ),
    (
        "chassis_pool_repair",
        "completed>assessed",
        {
            "code": "CPR-27",
            "repair_kind": "brake",
            "part_count": 6,
            "downtime_bp": 1250,
            "repair_cents": 86400,
            "reported_on": "2027-08-07",
        },
    ),
    (
        "chassis_pool_billing",
        "paid>issued",
        {
            "code": "CPB-88",
            "rental_day_count": 21,
            "utilisation_bp": 7640,
            "billing_cents": 94500,
            "issued_on": "2027-08-08",
        },
    ),
    (
        "chassis_pool_reposition",
        "verified>moved",
        {
            "code": "CPM-34",
            "origin_name": "Northgate interchange",
            "unit_count": 14,
            "empty_bp": 4300,
            "reposition_cents": 57800,
            "moved_on": "2027-08-09",
        },
    ),
    (
        "chassis_pool_utilisation_snapshot",
        "archived>reviewed",
        {
            "code": "CPS-52",
            "available_count": 96,
            "dispatched_count": 118,
            "utilisation_bp": 7910,
            "reporting_cents": 7200,
            "captured_on": "2027-08-10",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_chassis_pooling_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_chassis_pooling_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "chassis_pool_agreement",
        {
            "reference": "CHP-410-R1",
            "pool_model": "cooperative",
            "region": "central",
            "freight_cents": 1240000,
        },
        {
            "reference": "CHP-410-R2",
            "pool_model": "private",
            "region": "central",
            "freight_cents": 610000,
        },
    )
    child = seed(
        "chassis_pool_unit",
        chassis_pool_agreement=pid,
        code="CPU-71-R1",
        size_kind="forty",
        axle_count=2,
        daily_rate_cents=4500,
    )
    engine.transition(ACTOR, "chassis_pool_unit", child["id"], "inspected")
    engine.transition(ACTOR, "chassis_pool_unit", child["id"], "available")
    seed(
        "chassis_pool_inspection",
        chassis_pool_agreement=pid,
        code="CPI-19-R1",
        inspection_cents=18500,
    )
    assert chassis_pooling_pipeline(engine, ACTOR) == {
        "agreements_by_state": {"booked": 1, "cancelled": 1},
        "chassis_pool_unit_by_size_kind": {"forty": 1},
        "chassis_pool_inspection_by_state": {"scheduled": 1},
    }
    assert chassis_pooling_by_pool_model(engine, ACTOR) == {
        "freight_cents_by_pool_model": {"cooperative": 1240000},
        "freight_total_cents": 1850000,
        "freight_known": 2,
    }
    assert chassis_pooling_unit_costs(engine, ACTOR) == {
        "available_chassis_pool_unit_totals": {"daily_rate_cents": 4500, "axle_count": 2},
        "inspection_cents_by_state": {"scheduled": 18500},
    }
