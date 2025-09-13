"""Hemp Fibre Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_hemp_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "hemp_consignment",
        reference="HMP-840",
        cultivar_kind="futura_75",
        output_kind="bast_fibre",
        bale_count=800,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "hemp_consignment", pid)
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "passed")
    walk("hemp_thc_assay", "failed")
    walk("hemp_stalk_lot", "decorticated", bale_count=560, stalk_cents=1680000)
    walk("hemp_stalk_lot", "dried", bale_count=999, stalk_cents=999)
    walk("hemp_warehouse_receipt", "stored", bale_count=360)
    walk("hemp_warehouse_receipt", "released", bale_count=180)
    walk("hemp_warehouse_receipt", "expected", bale_count=999)
    walk("hemp_bale_wrapping_order", "despatched", bale_count=640, wrapped_hemp_grams=76800000)
    walk("hemp_bale_wrapping_order", "strapped", bale_count=999, wrapped_hemp_grams=999)
    assert svc.hemp_consignment_position(engine, ACTOR, pid) == {
        "reference": "HMP-840",
        "cultivar_kind": "futura_75",
        "output_kind": "bast_fibre",
        "bale_count": 800,
        "decorticated_bales": 560,
        "decorticated_lot_cents": 1680000,
        "despatched_bales": 640,
        "despatched_wrapped_hemp_grams": 76800000,
        "despatched_bales_bp": 8000,
        "stored_bales": 540,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
