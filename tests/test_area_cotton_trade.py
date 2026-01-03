"""Outcome tests for the cotton_trade catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cotton_trade import (
    cotton_trade_by_staple_class,
    cotton_trade_lot_costs,
    cotton_trade_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("cotton_trade")


@area_cases(BEHAVIOUR_CASES)
def test_cotton_trade_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cotton_trade_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cotton_contract",
        {
            "reference": "COT-415-R1",
            "staple_class": "long",
            "origin_region": "west_africa",
            "freight_cents": 1325000,
        },
        {
            "reference": "COT-415-R2",
            "staple_class": "medium",
            "origin_region": "west_africa",
            "freight_cents": 684000,
        },
    )
    child = seed(
        "cotton_bale_lot",
        cotton_contract=pid,
        code="CBL-22-R1",
        grade="strict_middling",
        gin_name="Riverbend gin",
        bale_count=120,
        lot_cents=358000,
    )
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "classed")
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "compressed")
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "shipped")
    seed(
        "cotton_fibre_test",
        cotton_contract=pid,
        code="CFT-47-R1",
        instrument="hvi",
        test_cents=49000,
    )
    assert cotton_trade_pipeline(engine, ACTOR) == {
        "contracts_by_state": {"agreed": 1, "cancelled": 1},
        "cotton_bale_lot_by_grade": {"strict_middling": 1},
        "cotton_fibre_test_by_state": {"sampled": 1},
    }
    assert cotton_trade_by_staple_class(engine, ACTOR) == {
        "freight_cents_by_staple_class": {"long": 1325000},
        "freight_total_cents": 2009000,
        "freight_known": 2,
    }
    assert cotton_trade_lot_costs(engine, ACTOR) == {
        "shipped_cotton_bale_lot_totals": {"lot_cents": 358000, "bale_count": 120},
        "test_cents_by_state": {"sampled": 49000},
    }
