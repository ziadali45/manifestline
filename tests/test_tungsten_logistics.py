"""Exact position test for the tungsten_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_tungsten_logistics import tungsten_consignment_position


def test_tungsten_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "tungsten_consignment",
        reference="WOL-920",
        concentrate_kind="wolframite",
        destination_kind="apt_plant",
        drum_count=1000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "tungsten_consignment", pid)
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "passed")
    walk("tungsten_assay_certificate", "failed")
    walk("tungsten_concentrate_lot", "loaded", drum_count=675, lot_cents=4050000)
    walk("tungsten_concentrate_lot", "upgraded", drum_count=999, lot_cents=999)
    walk("tungsten_warehouse_receipt", "stored", drum_count=300)
    walk("tungsten_warehouse_receipt", "released", drum_count=150)
    walk("tungsten_warehouse_receipt", "expected", drum_count=999)
    walk("tungsten_drumming_order", "despatched", drum_count=750, drummed_grams=187500000)
    walk("tungsten_drumming_order", "sealed", drum_count=999, drummed_grams=999)
    assert tungsten_consignment_position(engine, ACTOR, pid) == {
        "reference": "WOL-920",
        "concentrate_kind": "wolframite",
        "destination_kind": "apt_plant",
        "drum_count": 1000,
        "loaded_drums": 675,
        "loaded_lot_cents": 4050000,
        "despatched_drums": 750,
        "despatched_drummed_grams": 187500000,
        "despatched_drums_bp": 7500,
        "stored_drums": 450,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
