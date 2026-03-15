"""Outcome tests for the coking_coal_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_coking_coal_logistics import (
    coking_coal_logistics_by_coal_kind,
    coking_coal_logistics_lot_costs,
    coking_coal_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("coking_coal_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_coking_coal_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_coking_coal_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "coking_coal_shipment",
        {
            "reference": "CCO-318-R1",
            "coal_kind": "hard_coking",
            "rank_class": "prime",
            "freight_cents": 2215000,
        },
        {
            "reference": "CCO-318-R2",
            "coal_kind": "semi_hard",
            "rank_class": "prime",
            "freight_cents": 1580000,
        },
    )
    child = seed(
        "coking_coal_wash_lot",
        coking_coal_shipment=pid,
        code="CCWL-21-R1",
        plant_name="Bowen basin wash plant",
        wagon_count=180,
        washing_cents=447000,
    )
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "washed")
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "dried")
    engine.transition(ACTOR, "coking_coal_wash_lot", child["id"], "stockpiled")
    seed(
        "coking_coal_quality_certificate",
        coking_coal_shipment=pid,
        code="CCQC-30-R1",
        test_cents=108000,
    )
    assert coking_coal_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "lots_by_plant_name": {
            "Bowen basin wash plant": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert coking_coal_logistics_by_coal_kind(engine, ACTOR) == {
        "by_coal_kind": {
            "hard_coking": 2215000,
        },
        "freight_total_cents": 3795000,
        "freight_known": 2,
    }
    assert coking_coal_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "washing_cents": 447000,
            "wagon_count": 180,
        },
        "assay_cents_by_state": {
            "sampled": 108000,
        },
    }
