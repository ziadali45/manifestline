"""Exact position test for the lead_concentrate_logistics catalogue area."""

from conftest import ACTOR, child_walker
from manifestline.engine import Engine
from manifestline.service_lead_concentrate_logistics import lead_concentrate_consignment_position


def test_lead_concentrate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "lead_concentrate_consignment",
        reference="PBC-920",
        concentrate_kind="galena",
        destination_kind="primary_smelter",
        bag_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "lead_concentrate_consignment", pid)
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "passed")
    walk("lead_concentrate_assay_certificate", "failed")
    walk("lead_concentrate_stockpile_lot", "loaded", bag_count=1080, lot_cents=4320000)
    walk("lead_concentrate_stockpile_lot", "blended", bag_count=999, lot_cents=999)
    walk("lead_concentrate_bonded_receipt", "stored", bag_count=480)
    walk("lead_concentrate_bonded_receipt", "released", bag_count=240)
    walk("lead_concentrate_bonded_receipt", "expected", bag_count=999)
    walk(
        "lead_concentrate_sealed_bagging_order",
        "despatched",
        bag_count=1200,
        sealed_grams=1320000000,
    )
    walk("lead_concentrate_sealed_bagging_order", "sealed", bag_count=999, sealed_grams=999)
    assert lead_concentrate_consignment_position(engine, ACTOR, pid) == {
        "reference": "PBC-920",
        "concentrate_kind": "galena",
        "destination_kind": "primary_smelter",
        "bag_count": 1600,
        "loaded_bags": 1080,
        "loaded_lot_cents": 4320000,
        "despatched_bags": 1200,
        "despatched_sealed_grams": 1320000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 720,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
