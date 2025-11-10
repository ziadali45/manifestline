"""Services Metals: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.services_common import position_head
from manifestline.validation import ratio_bp


def zinc_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one zinc concentrate consignment."""
    q = _bound(engine, actor, "zinc_concentrate_consignment", parent_id)
    test = q.states("zinc_concentrate_assay_certificate")
    lot = q.totals("zinc_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "zinc_concentrate_warehouse_receipt", ("bag_count",), ("stored", "released")
    )
    packed = q.totals(
        "zinc_concentrate_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "bag_count") | {
        "loaded_bags": lot["bag_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_bagged_grams": packed["bagged_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"]),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def lead_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one lead concentrate consignment."""
    q = _bound(engine, actor, "lead_concentrate_consignment", parent_id)
    test = q.states("lead_concentrate_assay_certificate")
    lot = q.totals("lead_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("lead_concentrate_bonded_receipt", ("bag_count",), ("stored", "released"))
    packed = q.totals(
        "lead_concentrate_sealed_bagging_order", ("bag_count", "sealed_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "bag_count") | {
        "loaded_bags": lot["bag_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_bags": packed["bag_count"],
        "despatched_sealed_grams": packed["sealed_grams"],
        "despatched_bags_bp": ratio_bp(packed["bag_count"], q.row["bag_count"]),
        "stored_bags": warehouse["bag_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def tin_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one tin concentrate consignment."""
    q = _bound(engine, actor, "tin_concentrate_consignment", parent_id)
    test = q.states("tin_concentrate_assay_certificate")
    lot = q.totals("tin_concentrate_drum_lot", ("drum_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "tin_concentrate_warehouse_receipt", ("drum_count",), ("stored", "released")
    )
    packed = q.totals(
        "tin_concentrate_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "drum_count") | {
        "loaded_drums": lot["drum_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_drums": packed["drum_count"],
        "despatched_drummed_grams": packed["drummed_grams"],
        "despatched_drums_bp": ratio_bp(packed["drum_count"], q.row["drum_count"]),
        "stored_drums": warehouse["drum_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def cobalt_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cobalt consignment."""
    q = _bound(engine, actor, "cobalt_consignment", parent_id)
    test = q.states("cobalt_assay_certificate")
    lot = q.totals("cobalt_feed_lot", ("drum_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("cobalt_bonded_warehouse_receipt", ("drum_count",), ("stored", "released"))
    packed = q.totals("cobalt_drumming_order", ("drum_count", "drummed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "product_kind", "destination_kind", "drum_count") | {
        "loaded_drums": lot["drum_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_drums": packed["drum_count"],
        "despatched_drummed_grams": packed["drummed_grams"],
        "despatched_drums_bp": ratio_bp(packed["drum_count"], q.row["drum_count"]),
        "stored_drums": warehouse["drum_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def tungsten_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tungsten consignment."""
    q = _bound(engine, actor, "tungsten_consignment", parent_id)
    test = q.states("tungsten_assay_certificate")
    lot = q.totals("tungsten_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("tungsten_warehouse_receipt", ("drum_count",), ("stored", "released"))
    packed = q.totals("tungsten_drumming_order", ("drum_count", "drummed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "concentrate_kind", "destination_kind", "drum_count") | {
        "loaded_drums": lot["drum_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_drums": packed["drum_count"],
        "despatched_drummed_grams": packed["drummed_grams"],
        "despatched_drums_bp": ratio_bp(packed["drum_count"], q.row["drum_count"]),
        "stored_drums": warehouse["drum_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def molybdenum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one molybdenum consignment."""
    q = _bound(engine, actor, "molybdenum_consignment", parent_id)
    test = q.states("molybdenum_assay_certificate")
    lot = q.totals("molybdenite_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",))
    warehouse = q.totals("molybdenum_warehouse_receipt", ("drum_count",), ("stored", "released"))
    packed = q.totals("molybdenum_drumming_order", ("drum_count", "drummed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "product_kind", "destination_kind", "drum_count") | {
        "loaded_drums": lot["drum_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_drums": packed["drum_count"],
        "despatched_drummed_grams": packed["drummed_grams"],
        "despatched_drums_bp": ratio_bp(packed["drum_count"], q.row["drum_count"]),
        "stored_drums": warehouse["drum_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }


def vanadium_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one vanadium consignment."""
    q = _bound(engine, actor, "vanadium_consignment", parent_id)
    test = q.states("vanadium_assay_certificate")
    lot = q.totals("vanadium_slag_lot", ("drum_count", "lot_cents"), ("loaded",))
    warehouse = q.totals(
        "vanadium_bonded_warehouse_receipt", ("drum_count",), ("stored", "released")
    )
    packed = q.totals("vanadium_drumming_order", ("drum_count", "drummed_grams"), ("despatched",))
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "product_kind", "destination_kind", "drum_count") | {
        "loaded_drums": lot["drum_count"],
        "loaded_lot_cents": lot["lot_cents"],
        "despatched_drums": packed["drum_count"],
        "despatched_drummed_grams": packed["drummed_grams"],
        "despatched_drums_bp": ratio_bp(packed["drum_count"], q.row["drum_count"]),
        "stored_drums": warehouse["drum_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
