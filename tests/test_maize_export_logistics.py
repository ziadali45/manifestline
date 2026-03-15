"""Maize Export Logistics position service: exact cross-record outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_grains as svc
from manifestline.engine import Engine


def test_maize_export_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "maize_export_shipment",
        reference="MAI-950",
        maize_kind="white",
        grade_class="grade_one",
        wagon_count=480,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "maize_export_shipment", pid)
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "passed")
    walk("maize_quality_assay", "failed")
    walk("maize_elevator_lot", "loaded", wagon_count=340, lot_cents=10200000)
    walk("maize_elevator_lot", "dried", wagon_count=999, lot_cents=999)
    walk("maize_silo_receipt", "stored", wagon_count=150)
    walk("maize_silo_receipt", "released", wagon_count=90)
    walk("maize_silo_receipt", "expected", wagon_count=999)
    walk("maize_loading_order", "despatched", wagon_count=360, loaded_grams=21600000000)
    walk("maize_loading_order", "loaded", wagon_count=999, loaded_grams=999)
    assert svc.maize_export_shipment_position(engine, ACTOR, pid) == {
        "reference": "MAI-950",
        "maize_kind": "white",
        "grade_class": "grade_one",
        "wagon_count": 480,
        "loaded_wagons": 340,
        "loaded_lot_cents": 10200000,
        "despatched_wagons": 360,
        "despatched_loaded_grams": 21600000000,
        "despatched_wagons_bp": 7500,
        "stored_wagons": 240,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
