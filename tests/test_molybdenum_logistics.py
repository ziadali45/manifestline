"""Exact position test for the molybdenum_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_molybdenum_logistics import molybdenum_consignment_position


def test_molybdenum_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "molybdenum_consignment",
        reference="MOL-920",
        product_kind="molybdenum_oxide",
        destination_kind="steel_mill",
        drum_count=1400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "molybdenum_consignment", pid)
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "passed")
    walk("molybdenum_assay_certificate", "failed")
    walk("molybdenite_concentrate_lot", "loaded", drum_count=945, lot_cents=4725000)
    walk("molybdenite_concentrate_lot", "floated", drum_count=999, lot_cents=999)
    walk("molybdenum_warehouse_receipt", "stored", drum_count=420)
    walk("molybdenum_warehouse_receipt", "released", drum_count=210)
    walk("molybdenum_warehouse_receipt", "expected", drum_count=999)
    walk("molybdenum_drumming_order", "despatched", drum_count=1050, drummed_grams=262500000)
    walk("molybdenum_drumming_order", "sealed", drum_count=999, drummed_grams=999)
    assert molybdenum_consignment_position(engine, ACTOR, pid) == {
        "reference": "MOL-920",
        "product_kind": "molybdenum_oxide",
        "destination_kind": "steel_mill",
        "drum_count": 1400,
        "loaded_drums": 945,
        "loaded_lot_cents": 4725000,
        "despatched_drums": 1050,
        "despatched_drummed_grams": 262500000,
        "despatched_drums_bp": 7500,
        "stored_drums": 630,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
