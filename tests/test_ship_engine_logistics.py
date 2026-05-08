"""Ship Engine Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_ship_engine_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "ship_engine_consignment",
        reference="SEN-840",
        engine_kind="dual_fuel",
        pack_kind="crated",
        engine_count=32,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "ship_engine_consignment", pid)
    walk("ship_engine_test_bed_run", "passed")
    walk("ship_engine_test_bed_run", "passed")
    walk("ship_engine_test_bed_run", "passed")
    walk("ship_engine_test_bed_run", "failed")
    walk("ship_engine_works_lot", "accepted", engine_count=21, engine_cents=83580000)
    walk("ship_engine_works_lot", "inspected", engine_count=999, engine_cents=999)
    walk("ship_engine_quay_receipt", "stored", engine_count=12)
    walk("ship_engine_quay_receipt", "released", engine_count=6)
    walk("ship_engine_quay_receipt", "expected", engine_count=999)
    walk("ship_engine_crating_order", "despatched", engine_count=24, crated_grams=6864000000000)
    walk("ship_engine_crating_order", "crated", engine_count=999, crated_grams=999)
    assert svc.ship_engine_consignment_position(engine, ACTOR, pid) == {
        "reference": "SEN-840",
        "engine_kind": "dual_fuel",
        "pack_kind": "crated",
        "engine_count": 32,
        "accepted_engines": 21,
        "accepted_lot_cents": 83580000,
        "despatched_engines": 24,
        "despatched_crated_grams": 6864000000000,
        "despatched_engines_bp": 7500,
        "stored_engines": 18,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
