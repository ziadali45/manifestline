"""Bullion Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_bullion_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "bullion_consignment",
        reference="BUL-441",
        metal_kind="gold",
        pack_kind="sealed_crate",
        crate_count=320,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "bullion_consignment", pid)
    walk("bullion_fineness_assay", "passed")
    walk("bullion_fineness_assay", "passed")
    walk("bullion_fineness_assay", "passed")
    walk("bullion_fineness_assay", "failed")
    walk("bullion_refinery_lot", "accepted", crate_count=216, refining_cents=6480000)
    walk("bullion_refinery_lot", "weighed", crate_count=999, refining_cents=999)
    walk("bullion_vault_receipt", "stored", crate_count=160)
    walk("bullion_vault_receipt", "released", crate_count=80)
    walk("bullion_vault_receipt", "expected", crate_count=999)
    walk(
        "bullion_crate_packing_order",
        "despatched",
        crate_count=240,
        packed_grams=9600000,
    )
    walk("bullion_crate_packing_order", "sealed", crate_count=999, packed_grams=999)
    assert svc.bullion_consignment_position(engine, ACTOR, pid) == {
        "reference": "BUL-441",
        "metal_kind": "gold",
        "pack_kind": "sealed_crate",
        "crate_count": 320,
        "accepted_crates": 216,
        "accepted_lot_cents": 6480000,
        "despatched_crates": 240,
        "despatched_packed_grams": 9600000,
        "despatched_crates_bp": 7500,
        "stored_crates": 240,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
