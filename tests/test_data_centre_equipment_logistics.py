"""Data Centre Equipment Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_data_centre_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "data_centre_consignment",
        reference="DCE-860",
        equipment_kind="server_rack",
        pack_kind="shock_mounted",
        rack_count=128,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "data_centre_consignment", pid)
    walk("data_centre_burn_in_test", "passed")
    walk("data_centre_burn_in_test", "passed")
    walk("data_centre_burn_in_test", "passed")
    walk("data_centre_burn_in_test", "failed")
    walk("data_centre_factory_lot", "accepted", rack_count=86, equipment_cents=101480000)
    walk("data_centre_factory_lot", "inspected", rack_count=999, equipment_cents=999)
    walk("data_centre_white_space_receipt", "stored", rack_count=51)
    walk("data_centre_white_space_receipt", "released", rack_count=25)
    walk("data_centre_white_space_receipt", "expected", rack_count=999)
    walk("data_centre_shock_packing_order", "despatched", rack_count=96, packed_grams=139200000000)
    walk("data_centre_shock_packing_order", "crated", rack_count=999, packed_grams=999)
    assert svc.data_centre_consignment_position(engine, ACTOR, pid) == {
        "reference": "DCE-860",
        "equipment_kind": "server_rack",
        "pack_kind": "shock_mounted",
        "rack_count": 128,
        "accepted_racks": 86,
        "accepted_lot_cents": 101480000,
        "despatched_racks": 96,
        "despatched_packed_grams": 139200000000,
        "despatched_racks_bp": 7500,
        "stored_racks": 76,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
