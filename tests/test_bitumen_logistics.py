"""Bitumen Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_bitumen_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "bitumen_consignment",
        reference="BIT-704",
        grade_kind="penetration_60_70",
        pack_kind="drum",
        drum_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "bitumen_consignment", pid)
    walk("bitumen_penetration_assay", "passed")
    walk("bitumen_penetration_assay", "passed")
    walk("bitumen_penetration_assay", "passed")
    walk("bitumen_penetration_assay", "passed")
    walk("bitumen_penetration_assay", "failed")
    walk("bitumen_refinery_lot", "accepted", drum_count=1400, lot_cents=8400000)
    walk("bitumen_refinery_lot", "graded", drum_count=999, lot_cents=999)
    walk("bitumen_tank_receipt", "stored", drum_count=800)
    walk("bitumen_tank_receipt", "released", drum_count=400)
    walk("bitumen_tank_receipt", "expected", drum_count=999)
    walk(
        "bitumen_drum_filling_order", "despatched", drum_count=1600, packed_bitumen_grams=320000000
    )
    walk("bitumen_drum_filling_order", "sealed", drum_count=999, packed_bitumen_grams=999)
    assert svc.bitumen_consignment_position(engine, ACTOR, pid) == {
        "reference": "BIT-704",
        "grade_kind": "penetration_60_70",
        "pack_kind": "drum",
        "drum_count": 2000,
        "accepted_drums": 1400,
        "accepted_lot_cents": 8400000,
        "despatched_drums": 1600,
        "despatched_packed_bitumen_grams": 320000000,
        "despatched_drums_bp": 8000,
        "stored_drums": 1200,
        "test_pass_bp": 8000,
        "failed_tests": 1,
    }
