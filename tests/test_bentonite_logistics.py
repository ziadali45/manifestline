"""Exact position outcome test for the bentonite_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import bentonite_consignment_position


def test_bentonite_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "bentonite_consignment",
        reference="BEN-920",
        bentonite_kind="sodium",
        product_kind="drilling_mud",
        bulk_bag_count=2200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "bentonite_consignment", pid)
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "failed")
    walk("bentonite_pit_lot", "activated", bulk_bag_count=1430, lot_cents=2860000)
    walk("bentonite_pit_lot", "dried", bulk_bag_count=999, lot_cents=999)
    walk("bentonite_warehouse_receipt", "stored", bulk_bag_count=680)
    walk("bentonite_warehouse_receipt", "released", bulk_bag_count=420)
    walk("bentonite_warehouse_receipt", "expected", bulk_bag_count=999)
    walk("bentonite_bagging_order", "despatched", bulk_bag_count=1650, bagged_grams=74250000)
    walk("bentonite_bagging_order", "palletised", bulk_bag_count=999, bagged_grams=999)
    assert bentonite_consignment_position(engine, ACTOR, pid) == {
        "reference": "BEN-920",
        "bentonite_kind": "sodium",
        "product_kind": "drilling_mud",
        "bulk_bag_count": 2200,
        "activated_bulk_bags": 1430,
        "activated_lot_cents": 2860000,
        "despatched_bulk_bags": 1650,
        "despatched_bagged_grams": 74250000,
        "despatched_bulk_bags_bp": 7500,
        "stored_bulk_bags": 1100,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
