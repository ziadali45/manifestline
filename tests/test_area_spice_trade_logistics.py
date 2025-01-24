"""Outcome tests for the spice_trade_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_spice_trade_logistics import (
    spice_trade_logistics_bag_lot_costs,
    spice_trade_logistics_by_spice_kind,
    spice_trade_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "spice_consignment",
        "delivered>packed",
        {
            "reference": "SPC-356",
            "spice_kind": "black_pepper",
            "pack_form": "jute_bag",
            "bag_count": 880,
            "freight_cents": 1240000,
            "ship_on": "2028-03-06",
        },
    ),
    (
        "spice_bag_lot",
        "shipped>graded",
        {
            "code": "SBL-12",
            "grade_name": "Bold grade five fifty",
            "bag_count": 220,
            "lot_weight_grams": 550000000,
            "lot_cents": 276000,
            "packed_on": "2028-03-03",
        },
    ),
    (
        "spice_steam_sterilisation_run",
        "failed>sterilising",
        {
            "code": "SSS-21",
            "plant_name": "Highlands sterilisation plant",
            "batch_grams": 440000000,
            "run_hours": 14,
            "sterilisation_cents": 158000,
            "run_on": "2028-03-01",
        },
    ),
    (
        "spice_residue_test",
        "retested>analysed",
        {
            "code": "SRT-30",
            "analyte_count": 420,
            "detection_bp": 3,
            "sample_count": 8,
            "test_cents": 94000,
            "tested_on": "2028-03-02",
        },
    ),
    (
        "spice_grinding_batch",
        "failed>grinding",
        {
            "code": "SGB-39",
            "mesh_size_mm": 1,
            "batch_grams": 180000000,
            "volatile_oil_bp": 310,
            "grinding_cents": 121000,
            "ground_on": "2028-03-04",
        },
    ),
    (
        "spice_auction_lot",
        "settled>bid",
        {
            "code": "SAL-48",
            "auction_centre": "Hill district spice exchange",
            "bag_count": 140,
            "lot_weight_grams": 98000000,
            "hammer_cents": 365000,
            "auctioned_on": "2028-02-27",
        },
    ),
    (
        "spice_warehouse_receipt",
        "infested>received",
        {
            "code": "SWR-57",
            "warehouse_name": "Aroma bonded warehouse",
            "pallet_count": 56,
            "stored_weight_grams": 2200000000,
            "storage_cents": 89000,
            "received_on": "2028-03-07",
        },
    ),
    (
        "spice_origin_certificate",
        "rejected>verified",
        {
            "code": "SOC-66",
            "origin_region": "Western highlands",
            "farm_count": 214,
            "certificate_cents": 34000,
            "issued_on": "2028-03-02",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
