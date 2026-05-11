"""Transformer Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_power_transformer_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "power_transformer_consignment",
        reference="XFM-850",
        transformer_kind="step_down",
        move_kind="spmt",
        unit_count=48,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "power_transformer_consignment", pid)
    walk("power_transformer_dielectric_test", "passed")
    walk("power_transformer_dielectric_test", "passed")
    walk("power_transformer_dielectric_test", "passed")
    walk("power_transformer_dielectric_test", "failed")
    walk("power_transformer_factory_lot", "accepted", unit_count=32, unit_cents=71680000)
    walk("power_transformer_factory_lot", "inspected", unit_count=999, unit_cents=999)
    walk("power_transformer_substation_receipt", "stored", unit_count=19)
    walk("power_transformer_substation_receipt", "released", unit_count=9)
    walk("power_transformer_substation_receipt", "expected", unit_count=999)
    walk("power_transformer_bracing_order", "despatched", unit_count=36, braced_grams=2304000000000)
    walk("power_transformer_bracing_order", "sheeted", unit_count=999, braced_grams=999)
    assert svc.power_transformer_consignment_position(engine, ACTOR, pid) == {
        "reference": "XFM-850",
        "transformer_kind": "step_down",
        "move_kind": "spmt",
        "unit_count": 48,
        "accepted_units": 32,
        "accepted_lot_cents": 71680000,
        "despatched_units": 36,
        "despatched_braced_grams": 2304000000000,
        "despatched_units_bp": 7500,
        "stored_units": 28,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
