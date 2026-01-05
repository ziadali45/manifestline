"""Outcome tests for the cork_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cork_logistics import (
    cork_logistics_bark_harvest_lot_costs,
    cork_logistics_by_cork_kind,
    cork_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("cork_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_cork_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cork_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cork_consignment",
        {
            "reference": "CRK-608-R1",
            "cork_kind": "natural_stopper",
            "grade_kind": "premium",
            "freight_cents": 1190000,
        },
        {
            "reference": "CRK-608-R2",
            "cork_kind": "agglomerated",
            "grade_kind": "premium",
            "freight_cents": 760000,
        },
    )
    child = seed(
        "cork_bark_harvest_lot",
        cork_consignment=pid,
        code="CBH-15-R1",
        forest_name="Montado cork forest",
        plank_count=5200,
        bark_grams=156000000,
        lot_cents=338000,
    )
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "stacked")
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "dried")
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "graded")
    seed(
        "cork_tca_screening_certificate",
        cork_consignment=pid,
        code="CTC-33-R1",
        screening_cents=81000,
    )
    assert cork_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "cork_bark_harvest_lot_by_forest_name": {"Montado cork forest": 1},
        "cork_tca_screening_certificate_by_state": {"sampled": 1},
    }
    assert cork_logistics_by_cork_kind(engine, ACTOR) == {
        "freight_cents_by_cork_kind": {"natural_stopper": 1190000},
        "freight_total_cents": 1950000,
        "freight_known": 2,
    }
    assert cork_logistics_bark_harvest_lot_costs(engine, ACTOR) == {
        "graded_cork_bark_harvest_lot_totals": {
            "lot_cents": 338000,
            "plank_count": 5200,
        },
        "screening_cents_by_state": {"sampled": 81000},
    }
