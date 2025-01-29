"""Outcome tests for the cement_aggregates catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cement_aggregates import (
    cement_aggregates_by_material,
    cement_aggregates_pipeline,
    cement_aggregates_silo_costs,
)

BEHAVIOUR_CASES = (
    (
        "cement_consignment",
        "delivered>batched",
        {
            "reference": "CCA-710",
            "material": "ready_mix",
            "grade": "c30",
            "load_grams": 28400000,
            "freight_cents": 965000,
            "pour_on": "2027-10-06",
        },
    ),
    (
        "cement_silo_allocation",
        "depleted>filled",
        {
            "code": "CSA-18",
            "silo_name": "silo four",
            "capacity_grams": 90000000,
            "allocated_grams": 42000000,
            "handling_cents": 187500,
            "allocated_on": "2027-10-04",
        },
    ),
    (
        "aggregate_quarry_dispatch",
        "dispatched>crushed",
        {
            "code": "AQD-42",
            "quarry_name": "north quarry",
            "stone_size_mm": 20,
            "truck_count": 14,
            "dispatch_cents": 642000,
            "dispatch_on": "2027-10-05",
        },
    ),
    (
        "cement_mixer_rotation",
        "returned>assigned",
        {
            "code": "CMR-09",
            "mix_type": "high_strength",
            "mixer_count": 6,
            "rotation_minutes": 95,
            "hire_cents": 348000,
            "rotation_on": "2027-10-06",
        },
    ),
    (
        "aggregate_quality_test",
        "passed>tested",
        {
            "code": "AQT-77",
            "test_type": "compressive",
            "sample_grams": 15000,
            "result_bp": 9650,
            "test_cents": 52400,
            "tested_on": "2027-10-07",
        },
    ),
    (
        "cement_bagging_run",
        "shipped>bagging",
        {
            "code": "CBR-31",
            "bag_count": 2400,
            "bag_weight_grams": 25000,
            "pallet_count": 48,
            "bagging_cents": 276000,
            "bagged_on": "2027-10-08",
        },
    ),
    (
        "aggregate_weighbridge_ticket",
        "closed>weighed",
        {
            "code": "AWT-55",
            "vehicle_plate": "TRK-4821",
            "gross_grams": 44000000,
            "tare_grams": 13800000,
            "weighing_cents": 9600,
            "weighed_on": "2027-10-05",
        },
    ),
    (
        "cement_pour_schedule",
        "completed>confirmed",
        {
            "code": "CPS-26",
            "site_name": "riverside tower",
            "pump_count": 2,
            "pour_cubic_metres": 186,
            "pour_cents": 1295000,
            "pour_starts_on": "2027-10-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cement_aggregates_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cement_aggregates_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cement_consignment",
        {"reference": "CCA-R1", "material": "ready_mix", "grade": "c30", "freight_cents": 965000},
        {"reference": "CCA-R2", "material": "aggregate", "grade": "c30", "freight_cents": 355000},
    )
    child = seed(
        "cement_silo_allocation",
        cement_consignment=pid,
        code="CSA-R1",
        silo_name="silo four",
        capacity_grams=90000000,
        allocated_grams=42000000,
        handling_cents=187500,
        allocated_on="2027-10-04",
    )
    engine.transition(ACTOR, "cement_silo_allocation", child["id"], "filled")
    seed(
        "aggregate_quarry_dispatch",
        cement_consignment=pid,
        code="AQD-R1",
        quarry_name="north quarry",
        stone_size_mm=20,
        truck_count=14,
        dispatch_cents=642000,
        dispatch_on="2027-10-05",
    )
    assert cement_aggregates_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "silo_allocations_by_state": {"filled": 1},
        "quarry_dispatches_by_state": {"scheduled": 1},
    }
    assert cement_aggregates_by_material(engine, ACTOR) == {
        "freight_by_material": {"ready_mix": 965000},
        "freight_total_cents": 1320000,
        "freight_known": 2,
    }
    assert cement_aggregates_silo_costs(engine, ACTOR) == {
        "filled_silo_totals": {"handling_cents": 187500, "allocated_grams": 42000000},
        "dispatch_cents_by_state": {"scheduled": 642000},
    }
