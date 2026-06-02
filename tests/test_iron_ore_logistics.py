"""Iron Ore Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_iron_ore_export_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "iron_ore_export_consignment",
        reference="FEO-704",
        ore_kind="hematite",
        load_kind="unit_train",
        wagon_count=1200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "iron_ore_export_consignment", pid)
    walk("iron_ore_export_grade_assay", "passed")
    walk("iron_ore_export_grade_assay", "passed")
    walk("iron_ore_export_grade_assay", "passed")
    walk("iron_ore_export_grade_assay", "failed")
    walk("iron_ore_export_mine_lot", "accepted", wagon_count=840, ore_cents=5040000)
    walk("iron_ore_export_mine_lot", "graded", wagon_count=999, ore_cents=999)
    walk("iron_ore_export_stockyard_receipt", "stored", wagon_count=480)
    walk("iron_ore_export_stockyard_receipt", "released", wagon_count=240)
    walk("iron_ore_export_stockyard_receipt", "expected", wagon_count=999)
    walk(
        "iron_ore_export_wagon_loading_order",
        "despatched",
        wagon_count=900,
        loaded_ore_grams=54000000,
    )
    walk("iron_ore_export_wagon_loading_order", "trimmed", wagon_count=999, loaded_ore_grams=999)
    assert svc.iron_ore_export_consignment_position(engine, ACTOR, pid) == {
        "reference": "FEO-704",
        "ore_kind": "hematite",
        "load_kind": "unit_train",
        "wagon_count": 1200,
        "accepted_wagons": 840,
        "accepted_ore_cents": 5040000,
        "despatched_wagons": 900,
        "despatched_loaded_ore_grams": 54000000,
        "despatched_wagons_bp": 7500,
        "stored_wagons": 720,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
