"""Exact position test for the zinc_concentrate_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_zinc_concentrate_logistics import zinc_concentrate_consignment_position


def test_zinc_concentrate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "zinc_concentrate_consignment",
        reference="ZNC-920",
        concentrate_kind="sphalerite",
        destination_kind="smelter",
        bag_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "zinc_concentrate_consignment", pid)
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "passed")
    walk("zinc_concentrate_assay_certificate", "failed")
    walk("zinc_concentrate_stockpile_lot", "loaded", bag_count=1350, lot_cents=4860000)
    walk("zinc_concentrate_stockpile_lot", "blended", bag_count=999, lot_cents=999)
    walk("zinc_concentrate_warehouse_receipt", "stored", bag_count=600)
    walk("zinc_concentrate_warehouse_receipt", "released", bag_count=300)
    walk("zinc_concentrate_warehouse_receipt", "expected", bag_count=999)
    walk("zinc_concentrate_bagging_order", "despatched", bag_count=1500, bagged_grams=1500000000)
    walk("zinc_concentrate_bagging_order", "sealed", bag_count=999, bagged_grams=999)
    assert zinc_concentrate_consignment_position(engine, ACTOR, pid) == {
        "reference": "ZNC-920",
        "concentrate_kind": "sphalerite",
        "destination_kind": "smelter",
        "bag_count": 2000,
        "loaded_bags": 1350,
        "loaded_lot_cents": 4860000,
        "despatched_bags": 1500,
        "despatched_bagged_grams": 1500000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 900,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
