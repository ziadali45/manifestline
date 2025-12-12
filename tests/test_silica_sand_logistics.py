"""Exact position outcome test for the silica_sand_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import silica_sand_consignment_position


def test_silica_sand_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "silica_sand_consignment",
        reference="SIL-920",
        sand_kind="glass",
        grade_kind="fine",
        bulk_bag_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "silica_sand_consignment", pid)
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "failed")
    walk("silica_sand_pit_lot", "dried", bulk_bag_count=1300, lot_cents=2600000)
    walk("silica_sand_pit_lot", "washed", bulk_bag_count=999, lot_cents=999)
    walk("silica_sand_silo_receipt", "stored", bulk_bag_count=620)
    walk("silica_sand_silo_receipt", "released", bulk_bag_count=380)
    walk("silica_sand_silo_receipt", "expected", bulk_bag_count=999)
    walk("silica_sand_bagging_order", "despatched", bulk_bag_count=1500, bagged_grams=67500000)
    walk("silica_sand_bagging_order", "palletised", bulk_bag_count=999, bagged_grams=999)
    assert silica_sand_consignment_position(engine, ACTOR, pid) == {
        "reference": "SIL-920",
        "sand_kind": "glass",
        "grade_kind": "fine",
        "bulk_bag_count": 2000,
        "dried_bulk_bags": 1300,
        "dried_lot_cents": 2600000,
        "despatched_bulk_bags": 1500,
        "despatched_bagged_grams": 67500000,
        "despatched_bulk_bags_bp": 7500,
        "stored_bulk_bags": 1000,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
