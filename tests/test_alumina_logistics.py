"""Alumina Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_alumina_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "alumina_consignment",
        reference="ALU-704",
        grade_kind="smelter_grade",
        pack_kind="big_bag",
        bag_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "alumina_consignment", pid)
    walk("alumina_purity_assay", "passed")
    walk("alumina_purity_assay", "passed")
    walk("alumina_purity_assay", "passed")
    walk("alumina_purity_assay", "failed")
    walk("alumina_refinery_lot", "accepted", bag_count=1120, lot_cents=6720000)
    walk("alumina_refinery_lot", "graded", bag_count=999, lot_cents=999)
    walk("alumina_silo_receipt", "stored", bag_count=640)
    walk("alumina_silo_receipt", "released", bag_count=320)
    walk("alumina_silo_receipt", "expected", bag_count=999)
    walk("alumina_bagging_order", "despatched", bag_count=1200, packed_alumina_grams=1800000000)
    walk("alumina_bagging_order", "palletised", bag_count=999, packed_alumina_grams=999)
    assert svc.alumina_consignment_position(engine, ACTOR, pid) == {
        "reference": "ALU-704",
        "grade_kind": "smelter_grade",
        "pack_kind": "big_bag",
        "bag_count": 1600,
        "accepted_bags": 1120,
        "accepted_lot_cents": 6720000,
        "despatched_bags": 1200,
        "despatched_packed_alumina_grams": 1800000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 960,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
