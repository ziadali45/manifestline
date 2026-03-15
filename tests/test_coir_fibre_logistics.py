"""Coir Fibre Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_coir_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "coir_consignment",
        reference="COI-860",
        coir_kind="brown",
        output_kind="rope",
        bale_count=1400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "coir_consignment", pid)
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "passed")
    walk("coir_salt_assay", "failed")
    walk("coir_husk_lot", "defibred", bale_count=910, husk_cents=2730000)
    walk("coir_husk_lot", "soaked", bale_count=999, husk_cents=999)
    walk("coir_warehouse_receipt", "stored", bale_count=700)
    walk("coir_warehouse_receipt", "released", bale_count=350)
    walk("coir_warehouse_receipt", "expected", bale_count=999)
    walk("coir_bale_strapping_order", "despatched", bale_count=1050, strapped_coir_grams=126000000)
    walk("coir_bale_strapping_order", "strapped", bale_count=999, strapped_coir_grams=999)
    assert svc.coir_consignment_position(engine, ACTOR, pid) == {
        "reference": "COI-860",
        "coir_kind": "brown",
        "output_kind": "rope",
        "bale_count": 1400,
        "defibred_bales": 910,
        "defibred_lot_cents": 2730000,
        "despatched_bales": 1050,
        "despatched_strapped_coir_grams": 126000000,
        "despatched_bales_bp": 7500,
        "stored_bales": 1050,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
