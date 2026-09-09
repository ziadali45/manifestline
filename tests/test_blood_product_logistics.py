"""Blood Product Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_blood_product_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "blood_product_consignment",
        reference="BLD-512",
        component_kind="red_cells",
        pack_kind="validated_shipper",
        cooler_count=800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "blood_product_consignment", pid)
    walk("blood_product_compatibility_assay", "passed")
    walk("blood_product_compatibility_assay", "passed")
    walk("blood_product_compatibility_assay", "passed")
    walk("blood_product_compatibility_assay", "failed")
    walk(
        "blood_product_donation_lot",
        "cleared",
        cooler_count=540,
        collection_cents=1620000,
    )
    walk("blood_product_donation_lot", "screened", cooler_count=999, collection_cents=999)
    walk("blood_product_blood_bank_receipt", "stored", cooler_count=320)
    walk("blood_product_blood_bank_receipt", "released", cooler_count=160)
    walk("blood_product_blood_bank_receipt", "expected", cooler_count=999)
    walk(
        "blood_product_cooler_packing_order",
        "despatched",
        cooler_count=600,
        packed_grams=14400000,
    )
    walk(
        "blood_product_cooler_packing_order",
        "sealed",
        cooler_count=999,
        packed_grams=999,
    )
    assert svc.blood_product_consignment_position(engine, ACTOR, pid) == {
        "reference": "BLD-512",
        "component_kind": "red_cells",
        "pack_kind": "validated_shipper",
        "cooler_count": 800,
        "cleared_coolers": 540,
        "cleared_lot_cents": 1620000,
        "despatched_coolers": 600,
        "despatched_packed_grams": 14400000,
        "despatched_coolers_bp": 7500,
        "stored_coolers": 480,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
