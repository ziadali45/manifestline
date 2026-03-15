"""Flax Fibre Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_flax_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "flax_consignment",
        reference="FLX-830",
        retting_kind="dew_retted",
        output_kind="linen_yarn",
        bale_count=1200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "flax_consignment", pid)
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "passed")
    walk("flax_fineness_assay", "failed")
    walk("flax_straw_lot", "scotched", bale_count=780, straw_cents=2340000)
    walk("flax_straw_lot", "retted", bale_count=999, straw_cents=999)
    walk("flax_warehouse_receipt", "stored", bale_count=500)
    walk("flax_warehouse_receipt", "released", bale_count=250)
    walk("flax_warehouse_receipt", "expected", bale_count=999)
    walk("flax_bale_pressing_order", "despatched", bale_count=900, pressed_flax_grams=108000000)
    walk("flax_bale_pressing_order", "wrapped", bale_count=999, pressed_flax_grams=999)
    assert svc.flax_consignment_position(engine, ACTOR, pid) == {
        "reference": "FLX-830",
        "retting_kind": "dew_retted",
        "output_kind": "linen_yarn",
        "bale_count": 1200,
        "scotched_bales": 780,
        "scotched_lot_cents": 2340000,
        "despatched_bales": 900,
        "despatched_pressed_flax_grams": 108000000,
        "despatched_bales_bp": 7500,
        "stored_bales": 750,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
