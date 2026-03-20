"""Exact position outcome test for the slate_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import slate_consignment_position


def test_slate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "slate_consignment",
        reference="SLT-920",
        slate_kind="roofing",
        finish_kind="natural_cleft",
        crate_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "slate_consignment", pid)
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "failed")
    walk("slate_block_lot", "trimmed", crate_count=1040, lot_cents=3900000)
    walk("slate_block_lot", "split", crate_count=999, lot_cents=999)
    walk("slate_warehouse_receipt", "stored", crate_count=500)
    walk("slate_warehouse_receipt", "released", crate_count=300)
    walk("slate_warehouse_receipt", "expected", crate_count=999)
    walk("slate_crating_order", "despatched", crate_count=1200, crated_grams=54000000)
    walk("slate_crating_order", "strapped", crate_count=999, crated_grams=999)
    assert slate_consignment_position(engine, ACTOR, pid) == {
        "reference": "SLT-920",
        "slate_kind": "roofing",
        "finish_kind": "natural_cleft",
        "crate_count": 1600,
        "trimmed_crates": 1040,
        "trimmed_lot_cents": 3900000,
        "despatched_crates": 1200,
        "despatched_crated_grams": 54000000,
        "despatched_crates_bp": 7500,
        "stored_crates": 800,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
