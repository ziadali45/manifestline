"""Gemstone Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_gemstone_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "gemstone_consignment",
        reference="GEM-607",
        stone_kind="diamond",
        pack_kind="sealed_parcel",
        parcel_count=960,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "gemstone_consignment", pid)
    walk("gemstone_grading_assay", "passed")
    walk("gemstone_grading_assay", "passed")
    walk("gemstone_grading_assay", "passed")
    walk("gemstone_grading_assay", "failed")
    walk("gemstone_mine_lot", "accepted", parcel_count=648, sorting_cents=1944000)
    walk("gemstone_mine_lot", "sorted", parcel_count=999, sorting_cents=999)
    walk("gemstone_gem_vault_receipt", "stored", parcel_count=480)
    walk("gemstone_gem_vault_receipt", "released", parcel_count=240)
    walk("gemstone_gem_vault_receipt", "expected", parcel_count=999)
    walk(
        "gemstone_parcel_packing_order",
        "despatched",
        parcel_count=720,
        packed_grams=288000,
    )
    walk("gemstone_parcel_packing_order", "sealed", parcel_count=999, packed_grams=999)
    assert svc.gemstone_consignment_position(engine, ACTOR, pid) == {
        "reference": "GEM-607",
        "stone_kind": "diamond",
        "pack_kind": "sealed_parcel",
        "parcel_count": 960,
        "accepted_parcels": 648,
        "accepted_lot_cents": 1944000,
        "despatched_parcels": 720,
        "despatched_packed_grams": 288000,
        "despatched_parcels_bp": 7500,
        "stored_parcels": 720,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
