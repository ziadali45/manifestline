"""Sorghum Trade Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_sorghum_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "sorghum_consignment",
        reference="SOR-960",
        sorghum_kind="red",
        pack_kind="feed_bag",
        bag_count=3600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "sorghum_consignment", pid)
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "passed")
    walk("sorghum_tannin_assay", "failed")
    walk("sorghum_harvest_lot", "polished", bag_count=2400, lot_cents=4320000)
    walk("sorghum_harvest_lot", "graded", bag_count=999, lot_cents=999)
    walk("sorghum_warehouse_receipt", "stored", bag_count=1000)
    walk("sorghum_warehouse_receipt", "released", bag_count=500)
    walk("sorghum_warehouse_receipt", "expected", bag_count=999)
    walk("sorghum_packing_order", "despatched", bag_count=2700, packed_grams=67500000)
    walk("sorghum_packing_order", "sealed", bag_count=999, packed_grams=999)
    assert svc.sorghum_consignment_position(engine, ACTOR, pid) == {
        "reference": "SOR-960",
        "sorghum_kind": "red",
        "pack_kind": "feed_bag",
        "bag_count": 3600,
        "polished_bags": 2400,
        "polished_lot_cents": 4320000,
        "despatched_bags": 2700,
        "despatched_packed_grams": 67500000,
        "despatched_bags_bp": 7500,
        "stored_bags": 1500,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
