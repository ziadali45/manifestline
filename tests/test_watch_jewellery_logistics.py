"""Watch Jewellery Logistics position service: exact outcome."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_secure_cargo as svc
from manifestline.engine import Engine


def test_watch_jewellery_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "watch_jewellery_consignment",
        reference="WJ-283",
        piece_kind="wristwatch",
        pack_kind="presentation_box",
        box_count=640,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "watch_jewellery_consignment", pid)
    walk("watch_jewellery_authenticity_assay", "passed")
    walk("watch_jewellery_authenticity_assay", "passed")
    walk("watch_jewellery_authenticity_assay", "passed")
    walk("watch_jewellery_authenticity_assay", "failed")
    walk(
        "watch_jewellery_atelier_lot",
        "accepted",
        box_count=432,
        inspection_cents=1296000,
    )
    walk("watch_jewellery_atelier_lot", "inspected", box_count=999, inspection_cents=999)
    walk("watch_jewellery_boutique_receipt", "stored", box_count=320)
    walk("watch_jewellery_boutique_receipt", "released", box_count=160)
    walk("watch_jewellery_boutique_receipt", "expected", box_count=999)
    walk(
        "watch_jewellery_box_packing_order",
        "despatched",
        box_count=480,
        packed_grams=192000,
    )
    walk("watch_jewellery_box_packing_order", "sealed", box_count=999, packed_grams=999)
    assert svc.watch_jewellery_consignment_position(engine, ACTOR, pid) == {
        "reference": "WJ-283",
        "piece_kind": "wristwatch",
        "pack_kind": "presentation_box",
        "box_count": 640,
        "accepted_boxes": 432,
        "accepted_lot_cents": 1296000,
        "despatched_boxes": 480,
        "despatched_packed_grams": 192000,
        "despatched_boxes_bp": 7500,
        "stored_boxes": 480,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }
