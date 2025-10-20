"""Exact position test for the tin_concentrate_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_tin_concentrate_logistics import tin_concentrate_consignment_position


def test_tin_concentrate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "tin_concentrate_consignment",
        reference="SNC-920",
        concentrate_kind="cassiterite",
        destination_kind="smelter",
        drum_count=1200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "tin_concentrate_consignment", pid)
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "passed")
    walk("tin_concentrate_assay_certificate", "failed")
    walk("tin_concentrate_drum_lot", "loaded", drum_count=810, lot_cents=3645000)
    walk("tin_concentrate_drum_lot", "sorted", drum_count=999, lot_cents=999)
    walk("tin_concentrate_warehouse_receipt", "stored", drum_count=360)
    walk("tin_concentrate_warehouse_receipt", "released", drum_count=180)
    walk("tin_concentrate_warehouse_receipt", "expected", drum_count=999)
    walk("tin_concentrate_drumming_order", "despatched", drum_count=900, drummed_grams=225000000)
    walk("tin_concentrate_drumming_order", "sealed", drum_count=999, drummed_grams=999)
    assert tin_concentrate_consignment_position(engine, ACTOR, pid) == {
        "reference": "SNC-920",
        "concentrate_kind": "cassiterite",
        "destination_kind": "smelter",
        "drum_count": 1200,
        "loaded_drums": 810,
        "loaded_lot_cents": 3645000,
        "despatched_drums": 900,
        "despatched_drummed_grams": 225000000,
        "despatched_drums_bp": 7500,
        "stored_drums": 540,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
