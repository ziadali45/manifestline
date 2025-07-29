"""Lentil Trade Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_lentil_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "lentil_consignment",
        reference="LEN-920",
        lentil_kind="red",
        pack_kind="split_bag",
        bag_count=4800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "lentil_consignment", pid)
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "passed")
    walk("lentil_moisture_assay", "failed")
    walk("lentil_harvest_lot", "polished", bag_count=3300, lot_cents=8250000)
    walk("lentil_harvest_lot", "split", bag_count=999, lot_cents=999)
    walk("lentil_warehouse_receipt", "stored", bag_count=1400)
    walk("lentil_warehouse_receipt", "released", bag_count=700)
    walk("lentil_warehouse_receipt", "expected", bag_count=999)
    walk("lentil_packing_order", "despatched", bag_count=3600, packed_grams=90000000)
    walk("lentil_packing_order", "sealed", bag_count=999, packed_grams=999)
    assert svc.lentil_consignment_position(engine, ACTOR, pid) == {
        "reference": "LEN-920",
        "lentil_kind": "red",
        "pack_kind": "split_bag",
        "bag_count": 4800,
        "polished_bags": 3300,
        "polished_lot_cents": 8250000,
        "despatched_bags": 3600,
        "despatched_packed_grams": 90000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 2100,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
