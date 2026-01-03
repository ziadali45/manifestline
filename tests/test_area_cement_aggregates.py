"""Outcome tests for the cement_aggregates catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cement_aggregates import (
    cement_aggregates_by_material,
    cement_aggregates_pipeline,
    cement_aggregates_silo_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("cement_aggregates")


@area_cases(BEHAVIOUR_CASES)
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
