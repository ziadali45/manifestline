"""Citrus Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_citrus_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "citrus_consignment",
        reference="CIT-822",
        variety_kind="navel_orange",
        pack_kind="carton",
        carton_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "citrus_consignment", pid)
    walk("citrus_brix_assay", "passed")
    walk("citrus_brix_assay", "passed")
    walk("citrus_brix_assay", "passed")
    walk("citrus_brix_assay", "failed")
    walk("citrus_grove_lot", "accepted", carton_count=1350, fruit_cents=4050000)
    walk("citrus_grove_lot", "graded", carton_count=999, fruit_cents=999)
    walk("citrus_cold_store_receipt", "chilled", carton_count=800)
    walk("citrus_cold_store_receipt", "released", carton_count=400)
    walk("citrus_cold_store_receipt", "expected", carton_count=999)
    walk(
        "citrus_carton_packing_order", "despatched", carton_count=1500, packed_fruit_grams=27000000
    )
    walk("citrus_carton_packing_order", "sealed", carton_count=999, packed_fruit_grams=999)
    assert svc.citrus_consignment_position(engine, ACTOR, pid) == {
        "reference": "CIT-822",
        "variety_kind": "navel_orange",
        "pack_kind": "carton",
        "carton_count": 2000,
        "accepted_cartons": 1350,
        "accepted_lot_cents": 4050000,
        "despatched_cartons": 1500,
        "despatched_packed_fruit_grams": 27000000,
        "despatched_cartons_bp": 7500,
        "chilled_cartons": 1200,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
