"""Exact position outcome test for the feldspar_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import feldspar_consignment_position


def test_feldspar_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "feldspar_consignment",
        reference="FEL-920",
        feldspar_kind="potash",
        product_kind="ceramic_glaze",
        bulk_bag_count=1200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "feldspar_consignment", pid)
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "failed")
    walk("feldspar_ore_lot", "milled", bulk_bag_count=780, lot_cents=2340000)
    walk("feldspar_ore_lot", "beneficiated", bulk_bag_count=999, lot_cents=999)
    walk("feldspar_warehouse_receipt", "stored", bulk_bag_count=380)
    walk("feldspar_warehouse_receipt", "released", bulk_bag_count=220)
    walk("feldspar_warehouse_receipt", "expected", bulk_bag_count=999)
    walk("feldspar_bagging_order", "despatched", bulk_bag_count=900, bagged_grams=40500000)
    walk("feldspar_bagging_order", "palletised", bulk_bag_count=999, bagged_grams=999)
    assert feldspar_consignment_position(engine, ACTOR, pid) == {
        "reference": "FEL-920",
        "feldspar_kind": "potash",
        "product_kind": "ceramic_glaze",
        "bulk_bag_count": 1200,
        "milled_bulk_bags": 780,
        "milled_lot_cents": 2340000,
        "despatched_bulk_bags": 900,
        "despatched_bagged_grams": 40500000,
        "despatched_bulk_bags_bp": 7500,
        "stored_bulk_bags": 600,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
