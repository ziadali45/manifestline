"""Ethanol Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_ethanol_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "ethanol_consignment",
        reference="ETH-704",
        grade_kind="fuel_grade",
        pack_kind="iso_tank",
        tank_count=120,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "ethanol_consignment", pid)
    walk("ethanol_purity_assay", "passed")
    walk("ethanol_purity_assay", "passed")
    walk("ethanol_purity_assay", "passed")
    walk("ethanol_purity_assay", "failed")
    walk("ethanol_distillery_lot", "accepted", tank_count=84, lot_cents=5040000)
    walk("ethanol_distillery_lot", "graded", tank_count=999, lot_cents=999)
    walk("ethanol_tank_farm_receipt", "stored", tank_count=48)
    walk("ethanol_tank_farm_receipt", "released", tank_count=24)
    walk("ethanol_tank_farm_receipt", "expected", tank_count=999)
    walk("ethanol_tank_loading_order", "despatched", tank_count=90, loaded_ethanol_grams=1800000000)
    walk("ethanol_tank_loading_order", "sealed", tank_count=999, loaded_ethanol_grams=999)
    assert svc.ethanol_consignment_position(engine, ACTOR, pid) == {
        "reference": "ETH-704",
        "grade_kind": "fuel_grade",
        "pack_kind": "iso_tank",
        "tank_count": 120,
        "accepted_tanks": 84,
        "accepted_lot_cents": 5040000,
        "despatched_tanks": 90,
        "despatched_loaded_ethanol_grams": 1800000000,
        "despatched_tanks_bp": 7500,
        "stored_tanks": 72,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
