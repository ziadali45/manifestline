"""Tea Export Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_tea_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "tea_consignment",
        reference="TEA-810",
        leaf_kind="assam",
        pack_kind="chest",
        chest_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "tea_consignment", pid)
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "passed")
    walk("tea_tasting_assay", "failed")
    walk("tea_garden_lot", "accepted", chest_count=1080, leaf_cents=3240000)
    walk("tea_garden_lot", "graded", chest_count=999, leaf_cents=999)
    walk("tea_warehouse_receipt", "stored", chest_count=640)
    walk("tea_warehouse_receipt", "released", chest_count=320)
    walk("tea_warehouse_receipt", "expected", chest_count=999)
    walk("tea_chest_packing_order", "despatched", chest_count=1200, packed_leaf_grams=57600000)
    walk("tea_chest_packing_order", "sealed", chest_count=999, packed_leaf_grams=999)
    assert svc.tea_consignment_position(engine, ACTOR, pid) == {
        "reference": "TEA-810",
        "leaf_kind": "assam",
        "pack_kind": "chest",
        "chest_count": 1600,
        "accepted_chests": 1080,
        "accepted_lot_cents": 3240000,
        "despatched_chests": 1200,
        "despatched_packed_leaf_grams": 57600000,
        "despatched_chests_bp": 7500,
        "stored_chests": 960,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
