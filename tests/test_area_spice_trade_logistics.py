"""Outcome tests for the spice_trade_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_spice_trade_logistics import (
    spice_trade_logistics_bag_lot_costs,
    spice_trade_logistics_by_spice_kind,
    spice_trade_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("spice_trade_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_spice_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_spice_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "spice_consignment",
        {
            "reference": "SPC-356-R1",
            "spice_kind": "black_pepper",
            "pack_form": "jute_bag",
            "freight_cents": 1240000,
        },
        {
            "reference": "SPC-356-R2",
            "spice_kind": "turmeric",
            "pack_form": "jute_bag",
            "freight_cents": 760000,
        },
    )
    child = seed(
        "spice_bag_lot",
        spice_consignment=pid,
        code="SBL-12-R1",
        grade_name="Bold grade five fifty",
        bag_count=220,
        lot_cents=276000,
    )
    engine.transition(ACTOR, "spice_bag_lot", child["id"], "graded")
    engine.transition(ACTOR, "spice_bag_lot", child["id"], "bagged")
    engine.transition(ACTOR, "spice_bag_lot", child["id"], "shipped")
    seed(
        "spice_residue_test",
        spice_consignment=pid,
        code="SRT-30-R1",
        test_cents=94000,
    )
    assert spice_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "spice_bag_lot_by_grade_name": {"Bold grade five fifty": 1},
        "spice_residue_test_by_state": {"sampled": 1},
    }
    assert spice_trade_logistics_by_spice_kind(engine, ACTOR) == {
        "freight_cents_by_spice_kind": {"black_pepper": 1240000},
        "freight_total_cents": 2000000,
        "freight_known": 2,
    }
    assert spice_trade_logistics_bag_lot_costs(engine, ACTOR) == {
        "shipped_spice_bag_lot_totals": {
            "lot_cents": 276000,
            "bag_count": 220,
        },
        "test_cents_by_state": {"sampled": 94000},
    }
