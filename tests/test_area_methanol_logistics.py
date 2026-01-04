"""Outcome tests for the methanol_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_methanol_logistics import (
    methanol_logistics_by_grade_kind,
    methanol_logistics_pipeline,
    methanol_logistics_shore_tank_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("methanol_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_methanol_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_methanol_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "methanol_consignment",
        {
            "reference": "MTH-481-R1",
            "grade_kind": "aa_grade",
            "carriage_kind": "chemical_tanker",
            "freight_cents": 4825000,
        },
        {
            "reference": "MTH-481-R2",
            "grade_kind": "fuel_grade",
            "carriage_kind": "chemical_tanker",
            "freight_cents": 3910000,
        },
    )
    child = seed(
        "methanol_shore_tank_lot",
        methanol_consignment=pid,
        code="MSTL-31-R1",
        terminal_name="North jetty tank farm",
        tank_count=4,
        lot_cents=612000,
    )
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "received")
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "stored")
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "loaded")
    seed(
        "methanol_purity_assay",
        methanol_consignment=pid,
        code="MPA-42-R1",
        assay_cents=84500,
    )
    assert methanol_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "shore_tank_lot_by_terminal_name": {"North jetty tank farm": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert methanol_logistics_by_grade_kind(engine, ACTOR) == {
        "freight_cents_by_grade_kind": {"aa_grade": 4825000},
        "freight_total_cents": 8735000,
        "freight_known": 2,
    }
    assert methanol_logistics_shore_tank_lot_costs(engine, ACTOR) == {
        "loaded_shore_tank_lot_totals": {
            "lot_cents": 612000,
            "tank_count": 4,
        },
        "assay_cents_by_state": {"sampled": 84500},
    }
