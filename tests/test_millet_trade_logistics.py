"""Millet Trade Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_millet_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "millet_consignment",
        reference="MIL-970",
        millet_kind="finger",
        pack_kind="retail_pouch",
        bag_count=2800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "millet_consignment", pid)
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "passed")
    walk("millet_moisture_assay", "failed")
    walk("millet_harvest_lot", "polished", bag_count=1900, lot_cents=3800000)
    walk("millet_harvest_lot", "dehulled", bag_count=999, lot_cents=999)
    walk("millet_warehouse_receipt", "stored", bag_count=800)
    walk("millet_warehouse_receipt", "released", bag_count=400)
    walk("millet_warehouse_receipt", "expected", bag_count=999)
    walk("millet_packing_order", "despatched", bag_count=2100, packed_grams=52500000)
    walk("millet_packing_order", "sealed", bag_count=999, packed_grams=999)
    assert svc.millet_consignment_position(engine, ACTOR, pid) == {
        "reference": "MIL-970",
        "millet_kind": "finger",
        "pack_kind": "retail_pouch",
        "bag_count": 2800,
        "polished_bags": 1900,
        "polished_lot_cents": 3800000,
        "despatched_bags": 2100,
        "despatched_packed_grams": 52500000,
        "despatched_bags_bp": 7500,
        "stored_bags": 1200,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
