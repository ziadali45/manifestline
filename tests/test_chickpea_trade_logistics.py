"""Chickpea Trade Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_chickpea_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "chickpea_consignment",
        reference="CHK-930",
        chickpea_kind="desi",
        pack_kind="flour_bag",
        bag_count=4000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "chickpea_consignment", pid)
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "passed")
    walk("chickpea_moisture_assay", "failed")
    walk("chickpea_harvest_lot", "polished", bag_count=2700, lot_cents=5940000)
    walk("chickpea_harvest_lot", "graded", bag_count=999, lot_cents=999)
    walk("chickpea_warehouse_receipt", "stored", bag_count=1100)
    walk("chickpea_warehouse_receipt", "released", bag_count=550)
    walk("chickpea_warehouse_receipt", "expected", bag_count=999)
    walk("chickpea_packing_order", "despatched", bag_count=3000, packed_grams=75000000)
    walk("chickpea_packing_order", "sealed", bag_count=999, packed_grams=999)
    assert svc.chickpea_consignment_position(engine, ACTOR, pid) == {
        "reference": "CHK-930",
        "chickpea_kind": "desi",
        "pack_kind": "flour_bag",
        "bag_count": 4000,
        "polished_bags": 2700,
        "polished_lot_cents": 5940000,
        "despatched_bags": 3000,
        "despatched_packed_grams": 75000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 1650,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
