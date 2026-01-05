"""Outcome tests for the wheat_export_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wheat_export_logistics import (
    wheat_export_logistics_by_wheat_kind,
    wheat_export_logistics_lot_costs,
    wheat_export_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("wheat_export_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_wheat_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wheat_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wheat_export_shipment",
        {
            "reference": "WHE-534-R1",
            "wheat_kind": "hard_red_winter",
            "grade_class": "grade_two",
            "freight_cents": 1495000,
        },
        {
            "reference": "WHE-534-R2",
            "wheat_kind": "soft_red_winter",
            "grade_class": "grade_two",
            "freight_cents": 1032500,
        },
    )
    child = seed(
        "wheat_elevator_lot",
        wheat_export_shipment=pid,
        code="WHEL-17-R1",
        elevator_name="Gulf coast elevator",
        wagon_count=160,
        handling_cents=298000,
    )
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "stored")
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "shipped")
    seed(
        "wheat_quality_certificate",
        wheat_export_shipment=pid,
        code="WHQC-26-R1",
        test_cents=71000,
    )
    assert wheat_export_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "lots_by_elevator_name": {
            "Gulf coast elevator": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert wheat_export_logistics_by_wheat_kind(engine, ACTOR) == {
        "by_wheat_kind": {
            "hard_red_winter": 1495000,
        },
        "freight_total_cents": 2527500,
        "freight_known": 2,
    }
    assert wheat_export_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "handling_cents": 298000,
            "wagon_count": 160,
        },
        "assay_cents_by_state": {
            "sampled": 71000,
        },
    }
