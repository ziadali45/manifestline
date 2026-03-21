"""Banana Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_banana_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "banana_consignment",
        reference="BAN-810",
        cultivar_kind="cavendish",
        pack_kind="carton",
        carton_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "banana_consignment", pid)
    walk("banana_ripeness_assay", "passed")
    walk("banana_ripeness_assay", "passed")
    walk("banana_ripeness_assay", "passed")
    walk("banana_ripeness_assay", "failed")
    walk("banana_plantation_lot", "accepted", carton_count=1080, fruit_cents=2916000)
    walk("banana_plantation_lot", "graded", carton_count=999, fruit_cents=999)
    walk("banana_cold_store_receipt", "chilled", carton_count=640)
    walk("banana_cold_store_receipt", "released", carton_count=320)
    walk("banana_cold_store_receipt", "expected", carton_count=999)
    walk(
        "banana_carton_packing_order", "despatched", carton_count=1200, packed_fruit_grams=21600000
    )
    walk("banana_carton_packing_order", "sealed", carton_count=999, packed_fruit_grams=999)
    assert svc.banana_consignment_position(engine, ACTOR, pid) == {
        "reference": "BAN-810",
        "cultivar_kind": "cavendish",
        "pack_kind": "carton",
        "carton_count": 1600,
        "accepted_cartons": 1080,
        "accepted_lot_cents": 2916000,
        "despatched_cartons": 1200,
        "despatched_packed_fruit_grams": 21600000,
        "despatched_cartons_bp": 7500,
        "chilled_cartons": 960,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
