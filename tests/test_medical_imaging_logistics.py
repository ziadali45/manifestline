"""Medical Imaging Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_medical_imaging_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "medical_imaging_consignment",
        reference="MED-870",
        modality_kind="mri",
        pack_kind="air_ride",
        scanner_count=32,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "medical_imaging_consignment", pid)
    walk("medical_imaging_phantom_test", "passed")
    walk("medical_imaging_phantom_test", "passed")
    walk("medical_imaging_phantom_test", "passed")
    walk("medical_imaging_phantom_test", "failed")
    walk("medical_imaging_factory_lot", "accepted", scanner_count=21, scanner_cents=107520000)
    walk("medical_imaging_factory_lot", "inspected", scanner_count=999, scanner_cents=999)
    walk("medical_imaging_hospital_receipt", "stored", scanner_count=12)
    walk("medical_imaging_hospital_receipt", "released", scanner_count=6)
    walk("medical_imaging_hospital_receipt", "expected", scanner_count=999)
    walk("medical_imaging_crating_order", "despatched", scanner_count=24, crated_grams=235200000000)
    walk("medical_imaging_crating_order", "crated", scanner_count=999, crated_grams=999)
    assert svc.medical_imaging_consignment_position(engine, ACTOR, pid) == {
        "reference": "MED-870",
        "modality_kind": "mri",
        "pack_kind": "air_ride",
        "scanner_count": 32,
        "accepted_scanners": 21,
        "accepted_lot_cents": 107520000,
        "despatched_scanners": 24,
        "despatched_crated_grams": 235200000000,
        "despatched_scanners_bp": 7500,
        "stored_scanners": 18,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
