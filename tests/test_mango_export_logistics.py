"""Mango Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_mango_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "mango_consignment",
        reference="MAN-846",
        variety_kind="kent",
        pack_kind="carton",
        carton_count=1800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "mango_consignment", pid)
    walk("mango_brix_assay", "passed")
    walk("mango_brix_assay", "passed")
    walk("mango_brix_assay", "passed")
    walk("mango_brix_assay", "failed")
    walk("mango_orchard_lot", "accepted", carton_count=1215, fruit_cents=3645000)
    walk("mango_orchard_lot", "graded", carton_count=999, fruit_cents=999)
    walk("mango_cold_store_receipt", "chilled", carton_count=720)
    walk("mango_cold_store_receipt", "released", carton_count=360)
    walk("mango_cold_store_receipt", "expected", carton_count=999)
    walk("mango_carton_packing_order", "despatched", carton_count=1350, packed_fruit_grams=24300000)
    walk("mango_carton_packing_order", "sealed", carton_count=999, packed_fruit_grams=999)
    assert svc.mango_consignment_position(engine, ACTOR, pid) == {
        "reference": "MAN-846",
        "variety_kind": "kent",
        "pack_kind": "carton",
        "carton_count": 1800,
        "accepted_cartons": 1215,
        "accepted_lot_cents": 3645000,
        "despatched_cartons": 1350,
        "despatched_packed_fruit_grams": 24300000,
        "despatched_cartons_bp": 7500,
        "chilled_cartons": 1080,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
