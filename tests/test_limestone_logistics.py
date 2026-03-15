"""Exact position outcome test for the limestone_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import limestone_consignment_position


def test_limestone_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "limestone_consignment",
        reference="LIM-920",
        limestone_kind="high_calcium",
        product_kind="cement_feed",
        wagon_count=2400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "limestone_consignment", pid)
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "failed")
    walk("limestone_quarry_lot", "screened", wagon_count=1560, lot_cents=4680000)
    walk("limestone_quarry_lot", "crushed", wagon_count=999, lot_cents=999)
    walk("limestone_silo_receipt", "stored", wagon_count=750)
    walk("limestone_silo_receipt", "released", wagon_count=450)
    walk("limestone_silo_receipt", "expected", wagon_count=999)
    walk("limestone_loading_order", "despatched", wagon_count=1800, loaded_grams=113400000)
    walk("limestone_loading_order", "weighed", wagon_count=999, loaded_grams=999)
    assert limestone_consignment_position(engine, ACTOR, pid) == {
        "reference": "LIM-920",
        "limestone_kind": "high_calcium",
        "product_kind": "cement_feed",
        "wagon_count": 2400,
        "screened_wagons": 1560,
        "screened_lot_cents": 4680000,
        "despatched_wagons": 1800,
        "despatched_loaded_grams": 113400000,
        "despatched_wagons_bp": 7500,
        "stored_wagons": 1200,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
