"""Rail Rolling Stock Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_rolling_stock_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "rolling_stock_consignment",
        reference="RRS-830",
        vehicle_kind="freight_wagon",
        move_kind="own_wheels",
        vehicle_count=64,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "rolling_stock_consignment", pid)
    walk("rolling_stock_brake_test", "passed")
    walk("rolling_stock_brake_test", "passed")
    walk("rolling_stock_brake_test", "passed")
    walk("rolling_stock_brake_test", "failed")
    walk("rolling_stock_works_lot", "accepted", vehicle_count=43, vehicle_cents=70520000)
    walk("rolling_stock_works_lot", "inspected", vehicle_count=999, vehicle_cents=999)
    walk("rolling_stock_depot_receipt", "stored", vehicle_count=25)
    walk("rolling_stock_depot_receipt", "released", vehicle_count=12)
    walk("rolling_stock_depot_receipt", "expected", vehicle_count=999)
    walk(
        "rolling_stock_coupling_order",
        "despatched",
        vehicle_count=48,
        coupled_grams=2016000000000,
    )
    walk("rolling_stock_coupling_order", "brake_checked", vehicle_count=999, coupled_grams=999)
    assert svc.rolling_stock_consignment_position(engine, ACTOR, pid) == {
        "reference": "RRS-830",
        "vehicle_kind": "freight_wagon",
        "move_kind": "own_wheels",
        "vehicle_count": 64,
        "accepted_vehicles": 43,
        "accepted_lot_cents": 70520000,
        "despatched_vehicles": 48,
        "despatched_coupled_grams": 2016000000000,
        "despatched_vehicles_bp": 7500,
        "stored_vehicles": 37,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
