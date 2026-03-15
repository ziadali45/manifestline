"""Sisal Fibre Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_sisal_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "sisal_consignment",
        reference="SIS-850",
        grade_kind="ug",
        output_kind="baler_twine",
        bale_count=1000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "sisal_consignment", pid)
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "passed")
    walk("sisal_tensile_assay", "failed")
    walk("sisal_leaf_lot", "brushed", bale_count=680, leaf_cents=2040000)
    walk("sisal_leaf_lot", "decorticated", bale_count=999, leaf_cents=999)
    walk("sisal_warehouse_receipt", "stored", bale_count=450)
    walk("sisal_warehouse_receipt", "released", bale_count=300)
    walk("sisal_warehouse_receipt", "expected", bale_count=999)
    walk("sisal_bale_pressing_order", "despatched", bale_count=750, pressed_sisal_grams=93750000)
    walk("sisal_bale_pressing_order", "hooped", bale_count=999, pressed_sisal_grams=999)
    assert svc.sisal_consignment_position(engine, ACTOR, pid) == {
        "reference": "SIS-850",
        "grade_kind": "ug",
        "output_kind": "baler_twine",
        "bale_count": 1000,
        "brushed_bales": 680,
        "brushed_lot_cents": 2040000,
        "despatched_bales": 750,
        "despatched_pressed_sisal_grams": 93750000,
        "despatched_bales_bp": 7500,
        "stored_bales": 750,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
