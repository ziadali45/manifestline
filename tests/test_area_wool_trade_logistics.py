"""Outcome tests for the wool_trade_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wool_trade_logistics import (
    wool_trade_logistics_bale_lot_costs,
    wool_trade_logistics_by_wool_kind,
    wool_trade_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("wool_trade_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_wool_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wool_trade_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wool_consignment",
        {
            "reference": "WOL-173-R1",
            "wool_kind": "merino",
            "micron_class": "superfine",
            "freight_cents": 1320000,
        },
        {
            "reference": "WOL-173-R2",
            "wool_kind": "crossbred",
            "micron_class": "superfine",
            "freight_cents": 940000,
        },
    )
    child = seed(
        "wool_bale_lot",
        wool_consignment=pid,
        code="WBL-14-R1",
        brand_name="High country merino",
        bale_count=105,
        lot_cents=244000,
    )
    engine.transition(ACTOR, "wool_bale_lot", child["id"], "pressed")
    engine.transition(ACTOR, "wool_bale_lot", child["id"], "baled")
    engine.transition(ACTOR, "wool_bale_lot", child["id"], "shipped")
    seed(
        "wool_core_test_certificate",
        wool_consignment=pid,
        code="WCTC-23-R1",
        test_cents=67000,
    )
    assert wool_trade_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "wool_bale_lot_by_brand_name": {"High country merino": 1},
        "wool_core_test_certificate_by_state": {"cored": 1},
    }
    assert wool_trade_logistics_by_wool_kind(engine, ACTOR) == {
        "freight_cents_by_wool_kind": {"merino": 1320000},
        "freight_total_cents": 2260000,
        "freight_known": 2,
    }
    assert wool_trade_logistics_bale_lot_costs(engine, ACTOR) == {
        "shipped_wool_bale_lot_totals": {
            "lot_cents": 244000,
            "bale_count": 105,
        },
        "test_cents_by_state": {"cored": 67000},
    }
