"""Grape Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_grape_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "grape_consignment",
        reference="GRA-870",
        variety_kind="crimson",
        pack_kind="carton",
        carton_count=2200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "grape_consignment", pid)
    walk("grape_brix_assay", "passed")
    walk("grape_brix_assay", "passed")
    walk("grape_brix_assay", "passed")
    walk("grape_brix_assay", "failed")
    walk("grape_vineyard_lot", "accepted", carton_count=1485, fruit_cents=5197500)
    walk("grape_vineyard_lot", "graded", carton_count=999, fruit_cents=999)
    walk("grape_cold_store_receipt", "chilled", carton_count=880)
    walk("grape_cold_store_receipt", "released", carton_count=440)
    walk("grape_cold_store_receipt", "expected", carton_count=999)
    walk("grape_carton_packing_order", "despatched", carton_count=1650, packed_fruit_grams=14850000)
    walk("grape_carton_packing_order", "sealed", carton_count=999, packed_fruit_grams=999)
    assert svc.grape_consignment_position(engine, ACTOR, pid) == {
        "reference": "GRA-870",
        "variety_kind": "crimson",
        "pack_kind": "carton",
        "carton_count": 2200,
        "accepted_cartons": 1485,
        "accepted_lot_cents": 5197500,
        "despatched_cartons": 1650,
        "despatched_packed_fruit_grams": 14850000,
        "despatched_cartons_bp": 7500,
        "chilled_cartons": 1320,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
