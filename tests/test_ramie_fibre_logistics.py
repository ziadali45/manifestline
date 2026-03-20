"""Ramie Fibre Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_ramie_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "ramie_consignment",
        reference="RAM-870",
        cultivar_kind="zhongzhu",
        output_kind="spinning_fibre",
        bale_count=600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "ramie_consignment", pid)
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "passed")
    walk("ramie_gum_assay", "failed")
    walk("ramie_ribbon_lot", "degummed", bale_count=420, ribbon_cents=1890000)
    walk("ramie_ribbon_lot", "scraped", bale_count=999, ribbon_cents=999)
    walk("ramie_warehouse_receipt", "stored", bale_count=300)
    walk("ramie_warehouse_receipt", "released", bale_count=150)
    walk("ramie_warehouse_receipt", "expected", bale_count=999)
    walk("ramie_bale_packing_order", "despatched", bale_count=480, packed_ramie_grams=38400000)
    walk("ramie_bale_packing_order", "stitched", bale_count=999, packed_ramie_grams=999)
    assert svc.ramie_consignment_position(engine, ACTOR, pid) == {
        "reference": "RAM-870",
        "cultivar_kind": "zhongzhu",
        "output_kind": "spinning_fibre",
        "bale_count": 600,
        "degummed_bales": 420,
        "degummed_lot_cents": 1890000,
        "despatched_bales": 480,
        "despatched_packed_ramie_grams": 38400000,
        "despatched_bales_bp": 8000,
        "stored_bales": 450,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
