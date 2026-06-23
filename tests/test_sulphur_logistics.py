"""Sulphur Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_sulphur_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "sulphur_consignment",
        reference="SUL-704",
        form_kind="prilled",
        pack_kind="hopper_wagon",
        hopper_count=240,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "sulphur_consignment", pid)
    walk("sulphur_purity_assay", "passed")
    walk("sulphur_purity_assay", "passed")
    walk("sulphur_purity_assay", "passed")
    walk("sulphur_purity_assay", "failed")
    walk("sulphur_recovery_lot", "accepted", hopper_count=168, lot_cents=4032000)
    walk("sulphur_recovery_lot", "graded", hopper_count=999, lot_cents=999)
    walk("sulphur_yard_receipt", "stored", hopper_count=96)
    walk("sulphur_yard_receipt", "released", hopper_count=48)
    walk("sulphur_yard_receipt", "expected", hopper_count=999)
    walk(
        "sulphur_hopper_loading_order",
        "despatched",
        hopper_count=180,
        loaded_sulphur_grams=10800000000,
    )
    walk("sulphur_hopper_loading_order", "sealed", hopper_count=999, loaded_sulphur_grams=999)
    assert svc.sulphur_consignment_position(engine, ACTOR, pid) == {
        "reference": "SUL-704",
        "form_kind": "prilled",
        "pack_kind": "hopper_wagon",
        "hopper_count": 240,
        "accepted_hoppers": 168,
        "accepted_lot_cents": 4032000,
        "despatched_hoppers": 180,
        "despatched_loaded_sulphur_grams": 10800000000,
        "despatched_hoppers_bp": 7500,
        "stored_hoppers": 144,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
