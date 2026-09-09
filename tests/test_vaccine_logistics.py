"""Vaccine Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_vaccine_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "vaccine_consignment",
        reference="VAC-704",
        vaccine_kind="mrna",
        pack_kind="vial_tray",
        shipper_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "vaccine_consignment", pid)
    walk("vaccine_potency_assay", "passed")
    walk("vaccine_potency_assay", "passed")
    walk("vaccine_potency_assay", "passed")
    walk("vaccine_potency_assay", "failed")
    walk("vaccine_batch_lot", "released", shipper_count=1080, batch_cents=3240000)
    walk("vaccine_batch_lot", "quarantined", shipper_count=999, batch_cents=999)
    walk("vaccine_depot_receipt", "stored", shipper_count=640)
    walk("vaccine_depot_receipt", "released", shipper_count=320)
    walk("vaccine_depot_receipt", "expected", shipper_count=999)
    walk(
        "vaccine_shipper_packing_order",
        "despatched",
        shipper_count=1200,
        packed_grams=57600000,
    )
    walk("vaccine_shipper_packing_order", "sealed", shipper_count=999, packed_grams=999)
    assert svc.vaccine_consignment_position(engine, ACTOR, pid) == {
        "reference": "VAC-704",
        "vaccine_kind": "mrna",
        "pack_kind": "vial_tray",
        "shipper_count": 1600,
        "released_shippers": 1080,
        "released_lot_cents": 3240000,
        "despatched_shippers": 1200,
        "despatched_packed_grams": 57600000,
        "despatched_shippers_bp": 7500,
        "stored_shippers": 960,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
