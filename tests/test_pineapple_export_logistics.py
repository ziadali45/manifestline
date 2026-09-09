"""Pineapple Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_pineapple_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "pineapple_consignment",
        reference="PIN-858",
        variety_kind="md2",
        pack_kind="carton",
        carton_count=1400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "pineapple_consignment", pid)
    walk("pineapple_brix_assay", "passed")
    walk("pineapple_brix_assay", "passed")
    walk("pineapple_brix_assay", "passed")
    walk("pineapple_brix_assay", "failed")
    walk("pineapple_field_lot", "accepted", carton_count=945, fruit_cents=2835000)
    walk("pineapple_field_lot", "graded", carton_count=999, fruit_cents=999)
    walk("pineapple_cold_store_receipt", "chilled", carton_count=560)
    walk("pineapple_cold_store_receipt", "released", carton_count=280)
    walk("pineapple_cold_store_receipt", "expected", carton_count=999)
    walk(
        "pineapple_carton_packing_order",
        "despatched",
        carton_count=1050,
        packed_fruit_grams=18900000,
    )
    walk("pineapple_carton_packing_order", "sealed", carton_count=999, packed_fruit_grams=999)
    assert svc.pineapple_consignment_position(engine, ACTOR, pid) == {
        "reference": "PIN-858",
        "variety_kind": "md2",
        "pack_kind": "carton",
        "carton_count": 1400,
        "accepted_cartons": 945,
        "accepted_lot_cents": 2835000,
        "despatched_cartons": 1050,
        "despatched_packed_fruit_grams": 18900000,
        "despatched_cartons_bp": 7500,
        "chilled_cartons": 840,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
