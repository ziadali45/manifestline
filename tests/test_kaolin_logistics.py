"""Exact position outcome test for the kaolin_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.services_minerals import kaolin_consignment_position


def test_kaolin_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "kaolin_consignment",
        reference="KAO-920",
        kaolin_kind="china_clay",
        product_kind="paper_coating",
        pallet_count=1800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "kaolin_consignment", pid)
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "failed")
    walk("kaolin_pit_lot", "refined", pallet_count=1170, lot_cents=3510000)
    walk("kaolin_pit_lot", "blunged", pallet_count=999, lot_cents=999)
    walk("kaolin_warehouse_receipt", "stored", pallet_count=560)
    walk("kaolin_warehouse_receipt", "released", pallet_count=340)
    walk("kaolin_warehouse_receipt", "expected", pallet_count=999)
    walk("kaolin_bagging_order", "despatched", pallet_count=1350, bagged_grams=60750000)
    walk("kaolin_bagging_order", "palletised", pallet_count=999, bagged_grams=999)
    assert kaolin_consignment_position(engine, ACTOR, pid) == {
        "reference": "KAO-920",
        "kaolin_kind": "china_clay",
        "product_kind": "paper_coating",
        "pallet_count": 1800,
        "refined_pallets": 1170,
        "refined_lot_cents": 3510000,
        "despatched_pallets": 1350,
        "despatched_bagged_grams": 60750000,
        "despatched_pallets_bp": 7500,
        "stored_pallets": 900,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
