"""Outcome tests for the rice_export_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_rice_export_logistics import (
    rice_export_logistics_by_rice_kind,
    rice_export_logistics_lot_costs,
    rice_export_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("rice_export_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_rice_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_rice_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rice_export_shipment",
        {
            "reference": "RCE-641-R1",
            "rice_kind": "basmati",
            "grade_class": "premium",
            "freight_cents": 1172500,
        },
        {
            "reference": "RCE-641-R2",
            "rice_kind": "jasmine",
            "grade_class": "premium",
            "freight_cents": 849000,
        },
    )
    child = seed(
        "rice_milling_lot",
        rice_export_shipment=pid,
        code="RCML-19-R1",
        mill_name="Punjab rice mill",
        bag_count=6250,
        milling_cents=342000,
    )
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "milled")
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "polished")
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "bagged")
    seed(
        "rice_quality_certificate",
        rice_export_shipment=pid,
        code="RCQC-28-R1",
        test_cents=58000,
    )
    assert rice_export_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_mill_name": {
            "Punjab rice mill": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert rice_export_logistics_by_rice_kind(engine, ACTOR) == {
        "by_rice_kind": {
            "basmati": 1172500,
        },
        "freight_total_cents": 2021500,
        "freight_known": 2,
    }
    assert rice_export_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "milling_cents": 342000,
            "bag_count": 6250,
        },
        "assay_cents_by_state": {
            "sampled": 58000,
        },
    }
