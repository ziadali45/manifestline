"""Exact position test for the vanadium_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_vanadium_logistics import vanadium_consignment_position


def test_vanadium_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "vanadium_consignment",
        reference="VAN-920",
        product_kind="vanadium_pentoxide",
        destination_kind="redox_battery_plant",
        drum_count=1800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "vanadium_consignment", pid)
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "passed")
    walk("vanadium_assay_certificate", "failed")
    walk("vanadium_slag_lot", "loaded", drum_count=1215, lot_cents=5467500)
    walk("vanadium_slag_lot", "crushed", drum_count=999, lot_cents=999)
    walk("vanadium_bonded_warehouse_receipt", "stored", drum_count=540)
    walk("vanadium_bonded_warehouse_receipt", "released", drum_count=270)
    walk("vanadium_bonded_warehouse_receipt", "expected", drum_count=999)
    walk("vanadium_drumming_order", "despatched", drum_count=1350, drummed_grams=337500000)
    walk("vanadium_drumming_order", "sealed", drum_count=999, drummed_grams=999)
    assert vanadium_consignment_position(engine, ACTOR, pid) == {
        "reference": "VAN-920",
        "product_kind": "vanadium_pentoxide",
        "destination_kind": "redox_battery_plant",
        "drum_count": 1800,
        "loaded_drums": 1215,
        "loaded_lot_cents": 5467500,
        "despatched_drums": 1350,
        "despatched_drummed_grams": 337500000,
        "despatched_drums_bp": 7500,
        "stored_drums": 810,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
