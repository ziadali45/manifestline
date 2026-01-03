"""Outcome tests for the olive_oil_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_olive_oil_logistics import (
    olive_oil_logistics_by_oil_grade,
    olive_oil_logistics_pipeline,
    olive_oil_logistics_pressing_batch_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("olive_oil_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_olive_oil_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_olive_oil_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "olive_oil_consignment",
        {
            "reference": "OLV-426-R1",
            "oil_grade": "extra_virgin",
            "harvest_kind": "early",
            "freight_cents": 1560000,
        },
        {
            "reference": "OLV-426-R2",
            "oil_grade": "virgin",
            "harvest_kind": "late",
            "freight_cents": 980000,
        },
    )
    child = seed(
        "olive_pressing_batch",
        olive_oil_consignment=pid,
        code="OPB-16-R1",
        mill_name="Hillside olive mill",
        oil_grams=36000000,
        pressing_cents=286000,
    )
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "crushed")
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "pressed")
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "settled")
    seed(
        "olive_oil_acidity_assay",
        olive_oil_consignment=pid,
        code="OAA-25-R1",
        assay_cents=64000,
    )
    assert olive_oil_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "olive_pressing_batch_by_mill_name": {"Hillside olive mill": 1},
        "olive_oil_acidity_assay_by_state": {"sampled": 1},
    }
    assert olive_oil_logistics_by_oil_grade(engine, ACTOR) == {
        "freight_cents_by_oil_grade": {"extra_virgin": 1560000},
        "freight_total_cents": 2540000,
        "freight_known": 2,
    }
    assert olive_oil_logistics_pressing_batch_costs(engine, ACTOR) == {
        "settled_olive_pressing_batch_totals": {
            "pressing_cents": 286000,
            "oil_grams": 36000000,
        },
        "assay_cents_by_state": {"sampled": 64000},
    }
