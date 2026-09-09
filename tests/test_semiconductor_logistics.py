"""Semiconductor Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_industrial as svc
from manifestline.engine import Engine


def test_chip_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "chip_consignment",
        reference="CHIP-810",
        device_kind="logic",
        pack_kind="cassette",
        cassette_count=160,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "chip_consignment", pid)
    walk("chip_probe_test", "passed")
    walk("chip_probe_test", "passed")
    walk("chip_probe_test", "passed")
    walk("chip_probe_test", "failed")
    walk("chip_wafer_lot", "accepted", cassette_count=108, wafer_cents=45360000)
    walk("chip_wafer_lot", "inspected", cassette_count=999, wafer_cents=999)
    walk("chip_dry_store_receipt", "stored", cassette_count=64)
    walk("chip_dry_store_receipt", "released", cassette_count=32)
    walk("chip_dry_store_receipt", "expected", cassette_count=999)
    walk("chip_moisture_packing_order", "despatched", cassette_count=120, packed_grams=222000000)
    walk("chip_moisture_packing_order", "barrier_sealed", cassette_count=999, packed_grams=999)
    assert svc.chip_consignment_position(engine, ACTOR, pid) == {
        "reference": "CHIP-810",
        "device_kind": "logic",
        "pack_kind": "cassette",
        "cassette_count": 160,
        "accepted_cassettes": 108,
        "accepted_lot_cents": 45360000,
        "despatched_cassettes": 120,
        "despatched_packed_grams": 222000000,
        "despatched_cassettes_bp": 7500,
        "stored_cassettes": 96,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
