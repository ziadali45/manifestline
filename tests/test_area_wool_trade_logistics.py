"""Outcome tests for the wool_trade_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wool_trade_logistics import (
    wool_trade_logistics_bale_lot_costs,
    wool_trade_logistics_by_wool_kind,
    wool_trade_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "wool_consignment",
        "delivered>baled",
        {
            "reference": "WOL-173",
            "wool_kind": "merino",
            "micron_class": "superfine",
            "bale_count": 420,
            "freight_cents": 1320000,
            "ship_on": "2028-09-04",
        },
    ),
    (
        "wool_bale_lot",
        "shipped>pressed",
        {
            "code": "WBL-14",
            "brand_name": "High country merino",
            "bale_count": 105,
            "lot_weight_grams": 189000000,
            "lot_cents": 244000,
            "packed_on": "2028-09-01",
        },
    ),
    (
        "wool_core_test_certificate",
        "retested>tested",
        {
            "code": "WCTC-23",
            "yield_bp": 6840,
            "vegetable_matter_bp": 120,
            "sample_count": 16,
            "test_cents": 67000,
            "tested_on": "2028-08-31",
        },
    ),
    (
        "wool_auction_lot",
        "settled>bid",
        {
            "code": "WAL-32",
            "sale_centre": "Southern wool exchange",
            "bale_count": 84,
            "lot_weight_grams": 151200000,
            "hammer_cents": 398000,
            "auctioned_on": "2028-08-29",
        },
    ),
    (
        "wool_scouring_run",
        "failed>scouring",
        {
            "code": "WSR-41",
            "scour_name": "Riverbend wool scour",
            "greasy_grams": 756000000,
            "clean_grams": 517000000,
            "scouring_cents": 231000,
            "run_on": "2028-09-06",
        },
    ),
    (
        "wool_mulesing_declaration",
        "rejected>declared",
        {
            "code": "WMD-50",
            "status_kind": "non_mulesed",
            "farm_count": 38,
            "declaration_cents": 29000,
            "declared_on": "2028-08-30",
        },
    ),
    (
        "wool_warehouse_receipt",
        "damaged>received",
        {
            "code": "WWR-59",
            "warehouse_name": "Wool store warehouse",
            "bale_count": 420,
            "stored_weight_grams": 756000000,
            "storage_cents": 94000,
            "received_on": "2028-09-05",
        },
    ),
    (
        "wool_dumping_order",
        "despatched>dumped",
        {
            "code": "WDO-68",
            "bale_count": 420,
            "dumped_weight_grams": 529200000,
            "dumping_cents": 112000,
            "ordered_on": "2028-09-03",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
