"""Exact position test for the cobalt_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_cobalt_logistics import cobalt_consignment_position


def test_cobalt_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "cobalt_consignment",
        reference="COB-920",
        product_kind="cobalt_hydroxide",
        destination_kind="refinery",
        drum_count=800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "cobalt_consignment", pid)
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "passed")
    walk("cobalt_assay_certificate", "failed")
    walk("cobalt_feed_lot", "loaded", drum_count=540, lot_cents=3240000)
    walk("cobalt_feed_lot", "filtered", drum_count=999, lot_cents=999)
    walk("cobalt_bonded_warehouse_receipt", "stored", drum_count=240)
    walk("cobalt_bonded_warehouse_receipt", "released", drum_count=120)
    walk("cobalt_bonded_warehouse_receipt", "expected", drum_count=999)
    walk("cobalt_drumming_order", "despatched", drum_count=600, drummed_grams=150000000)
    walk("cobalt_drumming_order", "sealed", drum_count=999, drummed_grams=999)
    assert cobalt_consignment_position(engine, ACTOR, pid) == {
        "reference": "COB-920",
        "product_kind": "cobalt_hydroxide",
        "destination_kind": "refinery",
        "drum_count": 800,
        "loaded_drums": 540,
        "loaded_lot_cents": 3240000,
        "despatched_drums": 600,
        "despatched_drummed_grams": 150000000,
        "despatched_drums_bp": 7500,
        "stored_drums": 360,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
