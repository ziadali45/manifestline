"""Bauxite Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_bulk_cargo as svc
from manifestline.engine import Engine


def test_bauxite_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "bauxite_consignment",
        reference="BAU-704",
        ore_kind="gibbsitic",
        load_kind="barge",
        barge_count=80,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "bauxite_consignment", pid)
    walk("bauxite_alumina_assay", "passed")
    walk("bauxite_alumina_assay", "passed")
    walk("bauxite_alumina_assay", "passed")
    walk("bauxite_alumina_assay", "passed")
    walk("bauxite_alumina_assay", "failed")
    walk("bauxite_mine_lot", "accepted", barge_count=56, ore_cents=3360000)
    walk("bauxite_mine_lot", "graded", barge_count=999, ore_cents=999)
    walk("bauxite_port_receipt", "stored", barge_count=32)
    walk("bauxite_port_receipt", "released", barge_count=16)
    walk("bauxite_port_receipt", "expected", barge_count=999)
    walk("bauxite_barge_loading_order", "despatched", barge_count=64, loaded_ore_grams=19200000000)
    walk("bauxite_barge_loading_order", "trimmed", barge_count=999, loaded_ore_grams=999)
    assert svc.bauxite_consignment_position(engine, ACTOR, pid) == {
        "reference": "BAU-704",
        "ore_kind": "gibbsitic",
        "load_kind": "barge",
        "barge_count": 80,
        "accepted_barges": 56,
        "accepted_ore_cents": 3360000,
        "despatched_barges": 64,
        "despatched_loaded_ore_grams": 19200000000,
        "despatched_barges_bp": 8000,
        "stored_barges": 48,
        "test_pass_bp": 8000,
        "failed_tests": 1,
    }
