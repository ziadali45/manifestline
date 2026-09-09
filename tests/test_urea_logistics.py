"""Urea Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_urea_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "urea_consignment",
        reference="URE-704",
        grade_kind="granular",
        pack_kind="palletised",
        pallet_count=1000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "urea_consignment", pid)
    walk("urea_nitrogen_assay", "passed")
    walk("urea_nitrogen_assay", "passed")
    walk("urea_nitrogen_assay", "passed")
    walk("urea_nitrogen_assay", "passed")
    walk("urea_nitrogen_assay", "failed")
    walk("urea_plant_lot", "accepted", pallet_count=700, lot_cents=4200000)
    walk("urea_plant_lot", "graded", pallet_count=999, lot_cents=999)
    walk("urea_warehouse_receipt", "stored", pallet_count=400)
    walk("urea_warehouse_receipt", "released", pallet_count=200)
    walk("urea_warehouse_receipt", "expected", pallet_count=999)
    walk("urea_palletising_order", "despatched", pallet_count=800, packed_urea_grams=800000000)
    walk("urea_palletising_order", "labelled", pallet_count=999, packed_urea_grams=999)
    assert svc.urea_consignment_position(engine, ACTOR, pid) == {
        "reference": "URE-704",
        "grade_kind": "granular",
        "pack_kind": "palletised",
        "pallet_count": 1000,
        "accepted_pallets": 700,
        "accepted_lot_cents": 4200000,
        "despatched_pallets": 800,
        "despatched_packed_urea_grams": 800000000,
        "despatched_pallets_bp": 8000,
        "stored_pallets": 600,
        "test_pass_bp": 8000,
        "failed_tests": 1,
    }
