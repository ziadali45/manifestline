"""Quinoa Export Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_quinoa_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "quinoa_consignment",
        reference="QNO-910",
        seed_kind="white",
        pack_kind="bulk_bag",
        bag_count=3200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "quinoa_consignment", pid)
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "passed")
    walk("quinoa_moisture_assay", "failed")
    walk("quinoa_harvest_lot", "polished", bag_count=2100, lot_cents=6930000)
    walk("quinoa_harvest_lot", "desaponified", bag_count=999, lot_cents=999)
    walk("quinoa_warehouse_receipt", "stored", bag_count=900)
    walk("quinoa_warehouse_receipt", "released", bag_count=450)
    walk("quinoa_warehouse_receipt", "expected", bag_count=999)
    walk("quinoa_packing_order", "despatched", bag_count=2400, packed_grams=60000000)
    walk("quinoa_packing_order", "sealed", bag_count=999, packed_grams=999)
    assert svc.quinoa_consignment_position(engine, ACTOR, pid) == {
        "reference": "QNO-910",
        "seed_kind": "white",
        "pack_kind": "bulk_bag",
        "bag_count": 3200,
        "polished_bags": 2100,
        "polished_lot_cents": 6930000,
        "despatched_bags": 2400,
        "despatched_packed_grams": 60000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 1350,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
