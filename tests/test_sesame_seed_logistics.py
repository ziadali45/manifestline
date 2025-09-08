"""Sesame Seed Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fibres as svc
from manifestline.engine import Engine


def test_sesame_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "sesame_consignment",
        reference="SES-820",
        seed_kind="hulled",
        grade_kind="bakery_grade",
        bag_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "sesame_consignment", pid)
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "passed")
    walk("sesame_purity_assay", "failed")
    walk("sesame_harvest_lot", "accepted", bag_count=1350, seed_cents=4725000)
    walk("sesame_harvest_lot", "cleaned", bag_count=999, seed_cents=999)
    walk("sesame_warehouse_receipt", "stored", bag_count=800)
    walk("sesame_warehouse_receipt", "released", bag_count=400)
    walk("sesame_warehouse_receipt", "expected", bag_count=999)
    walk("sesame_bagging_order", "despatched", bag_count=1500, bagged_grams=37500000)
    walk("sesame_bagging_order", "stitched", bag_count=999, bagged_grams=999)
    assert svc.sesame_consignment_position(engine, ACTOR, pid) == {
        "reference": "SES-820",
        "seed_kind": "hulled",
        "grade_kind": "bakery_grade",
        "bag_count": 2000,
        "accepted_bags": 1350,
        "accepted_lot_cents": 4725000,
        "despatched_bags": 1500,
        "despatched_bagged_grams": 37500000,
        "despatched_bags_bp": 7500,
        "stored_bags": 1200,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
