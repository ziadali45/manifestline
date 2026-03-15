"""Soybean Trade Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_soybean_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "soybean_consignment",
        reference="SOY-940",
        soybean_kind="yellow",
        format_kind="bulk_bag",
        bag_count=6400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "soybean_consignment", pid)
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "passed")
    walk("soybean_protein_assay", "failed")
    walk("soybean_harvest_lot", "graded", bag_count=4500, lot_cents=11250000)
    walk("soybean_harvest_lot", "dried", bag_count=999, lot_cents=999)
    walk("soybean_warehouse_receipt", "stored", bag_count=1800)
    walk("soybean_warehouse_receipt", "released", bag_count=900)
    walk("soybean_warehouse_receipt", "expected", bag_count=999)
    walk("soybean_bagging_order", "despatched", bag_count=4800, bagged_grams=120000000)
    walk("soybean_bagging_order", "sealed", bag_count=999, bagged_grams=999)
    assert svc.soybean_consignment_position(engine, ACTOR, pid) == {
        "reference": "SOY-940",
        "soybean_kind": "yellow",
        "format_kind": "bulk_bag",
        "bag_count": 6400,
        "graded_bags": 4500,
        "graded_lot_cents": 11250000,
        "despatched_bags": 4800,
        "despatched_bagged_grams": 120000000,
        "despatched_bags_bp": 7500,
        "stored_bags": 2700,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
