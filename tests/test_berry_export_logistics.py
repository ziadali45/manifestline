"""Berry Export Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_fruit as svc
from manifestline.engine import Engine


def test_berry_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "berry_consignment",
        reference="BER-882",
        berry_kind="blueberry",
        pack_kind="punnet",
        punnet_count=2400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "berry_consignment", pid)
    walk("berry_firmness_assay", "passed")
    walk("berry_firmness_assay", "passed")
    walk("berry_firmness_assay", "passed")
    walk("berry_firmness_assay", "failed")
    walk("berry_field_lot", "accepted", punnet_count=1620, fruit_cents=4860000)
    walk("berry_field_lot", "graded", punnet_count=999, fruit_cents=999)
    walk("berry_cold_store_receipt", "chilled", punnet_count=960)
    walk("berry_cold_store_receipt", "released", punnet_count=480)
    walk("berry_cold_store_receipt", "expected", punnet_count=999)
    walk("berry_punnet_packing_order", "despatched", punnet_count=1800, packed_berry_grams=9000000)
    walk("berry_punnet_packing_order", "sealed", punnet_count=999, packed_berry_grams=999)
    assert svc.berry_consignment_position(engine, ACTOR, pid) == {
        "reference": "BER-882",
        "berry_kind": "blueberry",
        "pack_kind": "punnet",
        "punnet_count": 2400,
        "accepted_punnets": 1620,
        "accepted_lot_cents": 4860000,
        "despatched_punnets": 1800,
        "despatched_packed_berry_grams": 9000000,
        "despatched_punnets_bp": 7500,
        "chilled_punnets": 1440,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
