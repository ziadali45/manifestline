"""Avocado Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_avocado_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "avocado_consignment",
        reference="AVO-834",
        variety_kind="hass",
        pack_kind="tray_pack",
        tray_count=1200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "avocado_consignment", pid)
    walk("avocado_dry_matter_assay", "passed")
    walk("avocado_dry_matter_assay", "passed")
    walk("avocado_dry_matter_assay", "passed")
    walk("avocado_dry_matter_assay", "failed")
    walk("avocado_orchard_lot", "accepted", tray_count=810, fruit_cents=3645000)
    walk("avocado_orchard_lot", "graded", tray_count=999, fruit_cents=999)
    walk("avocado_cold_store_receipt", "chilled", tray_count=480)
    walk("avocado_cold_store_receipt", "released", tray_count=240)
    walk("avocado_cold_store_receipt", "expected", tray_count=999)
    walk("avocado_tray_packing_order", "despatched", tray_count=900, packed_fruit_grams=10800000)
    walk("avocado_tray_packing_order", "sealed", tray_count=999, packed_fruit_grams=999)
    assert svc.avocado_consignment_position(engine, ACTOR, pid) == {
        "reference": "AVO-834",
        "variety_kind": "hass",
        "pack_kind": "tray_pack",
        "tray_count": 1200,
        "accepted_trays": 810,
        "accepted_lot_cents": 3645000,
        "despatched_trays": 900,
        "despatched_packed_fruit_grams": 10800000,
        "despatched_trays_bp": 7500,
        "chilled_trays": 720,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
