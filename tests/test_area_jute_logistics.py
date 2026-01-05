"""Outcome tests for the jute_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_jute_logistics import (
    jute_logistics_by_fibre_kind,
    jute_logistics_fibre_lot_costs,
    jute_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("jute_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_jute_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_jute_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "jute_consignment",
        {
            "reference": "JUT-704-R1",
            "fibre_kind": "tossa",
            "product_kind": "hessian",
            "freight_cents": 1025000,
        },
        {
            "reference": "JUT-704-R2",
            "fibre_kind": "white",
            "product_kind": "hessian",
            "freight_cents": 690000,
        },
    )
    child = seed(
        "jute_fibre_lot",
        jute_consignment=pid,
        code="JFL-17-R1",
        supplier_name="Delta jute supplier",
        bale_count=720,
        fibre_grams=129600000,
        lot_cents=219000,
    )
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "graded")
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "softened")
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "spun")
    seed(
        "jute_moisture_assay",
        jute_consignment=pid,
        code="JMA-35-R1",
        assay_cents=47000,
    )
    assert jute_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "jute_fibre_lot_by_supplier_name": {"Delta jute supplier": 1},
        "jute_moisture_assay_by_state": {"sampled": 1},
    }
    assert jute_logistics_by_fibre_kind(engine, ACTOR) == {
        "freight_cents_by_fibre_kind": {"tossa": 1025000},
        "freight_total_cents": 1715000,
        "freight_known": 2,
    }
    assert jute_logistics_fibre_lot_costs(engine, ACTOR) == {
        "spun_jute_fibre_lot_totals": {
            "lot_cents": 219000,
            "bale_count": 720,
        },
        "assay_cents_by_state": {"sampled": 47000},
    }
