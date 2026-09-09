"""Wind Turbine Component Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_turbine_component_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "turbine_component_consignment",
        reference="WTC-820",
        component_kind="blade",
        transport_kind="blade_trailer",
        piece_count=48,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "turbine_component_consignment", pid)
    walk("turbine_component_load_test", "passed")
    walk("turbine_component_load_test", "passed")
    walk("turbine_component_load_test", "passed")
    walk("turbine_component_load_test", "failed")
    walk("turbine_component_factory_lot", "accepted", piece_count=32, component_cents=91200000)
    walk("turbine_component_factory_lot", "inspected", piece_count=999, component_cents=999)
    walk("turbine_component_port_receipt", "stored", piece_count=19)
    walk("turbine_component_port_receipt", "released", piece_count=9)
    walk("turbine_component_port_receipt", "expected", piece_count=999)
    walk(
        "turbine_component_securing_order",
        "despatched",
        piece_count=36,
        secured_grams=532800000000,
    )
    walk("turbine_component_securing_order", "lashed", piece_count=999, secured_grams=999)
    assert svc.turbine_component_consignment_position(engine, ACTOR, pid) == {
        "reference": "WTC-820",
        "component_kind": "blade",
        "transport_kind": "blade_trailer",
        "piece_count": 48,
        "accepted_pieces": 32,
        "accepted_lot_cents": 91200000,
        "despatched_pieces": 36,
        "despatched_secured_grams": 532800000000,
        "despatched_pieces_bp": 7500,
        "stored_pieces": 28,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
