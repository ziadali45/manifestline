"""Exact position outcome test for the perlite_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import perlite_consignment_position


def test_perlite_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "perlite_consignment",
        reference="PER-920",
        perlite_kind="expanded_coarse",
        product_kind="growing_medium",
        bulk_bag_count=1400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "perlite_consignment", pid)
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "failed")
    walk("perlite_ore_lot", "expanded", bulk_bag_count=910, lot_cents=1820000)
    walk("perlite_ore_lot", "crushed", bulk_bag_count=999, lot_cents=999)
    walk("perlite_warehouse_receipt", "stored", bulk_bag_count=440)
    walk("perlite_warehouse_receipt", "released", bulk_bag_count=260)
    walk("perlite_warehouse_receipt", "expected", bulk_bag_count=999)
    walk("perlite_bagging_order", "despatched", bulk_bag_count=1050, bagged_grams=47250000)
    walk("perlite_bagging_order", "palletised", bulk_bag_count=999, bagged_grams=999)
    assert perlite_consignment_position(engine, ACTOR, pid) == {
        "reference": "PER-920",
        "perlite_kind": "expanded_coarse",
        "product_kind": "growing_medium",
        "bulk_bag_count": 1400,
        "expanded_bulk_bags": 910,
        "expanded_lot_cents": 1820000,
        "despatched_bulk_bags": 1050,
        "despatched_bagged_grams": 47250000,
        "despatched_bulk_bags_bp": 7500,
        "stored_bulk_bags": 700,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
