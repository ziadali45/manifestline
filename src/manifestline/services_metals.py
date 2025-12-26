"""Services Metals: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def zinc_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one zinc concentrate consignment."""
    return assayed_position(
        _bound(engine, actor, "zinc_concentrate_consignment", parent_id),
        ("concentrate_kind", "destination_kind", "bag_count"),
        "zinc_concentrate_assay_certificate",
        ("zinc_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",)),
        ("zinc_concentrate_warehouse_receipt", "bag_count", ("stored", "released")),
        ("zinc_concentrate_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
        (
            "loaded_bags",
            "loaded_lot_cents",
            "despatched_bags",
            "despatched_bagged_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def lead_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one lead concentrate consignment."""
    return assayed_position(
        _bound(engine, actor, "lead_concentrate_consignment", parent_id),
        ("concentrate_kind", "destination_kind", "bag_count"),
        "lead_concentrate_assay_certificate",
        ("lead_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",)),
        ("lead_concentrate_bonded_receipt", "bag_count", ("stored", "released")),
        ("lead_concentrate_sealed_bagging_order", ("bag_count", "sealed_grams"), ("despatched",)),
        (
            "loaded_bags",
            "loaded_lot_cents",
            "despatched_bags",
            "despatched_sealed_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def tin_concentrate_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one tin concentrate consignment."""
    return assayed_position(
        _bound(engine, actor, "tin_concentrate_consignment", parent_id),
        ("concentrate_kind", "destination_kind", "drum_count"),
        "tin_concentrate_assay_certificate",
        ("tin_concentrate_drum_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("tin_concentrate_warehouse_receipt", "drum_count", ("stored", "released")),
        ("tin_concentrate_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
        (
            "loaded_drums",
            "loaded_lot_cents",
            "despatched_drums",
            "despatched_drummed_grams",
            "despatched_drums_bp",
            "stored_drums",
        ),
    )


def cobalt_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cobalt consignment."""
    return assayed_position(
        _bound(engine, actor, "cobalt_consignment", parent_id),
        ("product_kind", "destination_kind", "drum_count"),
        "cobalt_assay_certificate",
        ("cobalt_feed_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("cobalt_bonded_warehouse_receipt", "drum_count", ("stored", "released")),
        ("cobalt_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
        (
            "loaded_drums",
            "loaded_lot_cents",
            "despatched_drums",
            "despatched_drummed_grams",
            "despatched_drums_bp",
            "stored_drums",
        ),
    )


def tungsten_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tungsten consignment."""
    return assayed_position(
        _bound(engine, actor, "tungsten_consignment", parent_id),
        ("concentrate_kind", "destination_kind", "drum_count"),
        "tungsten_assay_certificate",
        ("tungsten_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("tungsten_warehouse_receipt", "drum_count", ("stored", "released")),
        ("tungsten_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
        (
            "loaded_drums",
            "loaded_lot_cents",
            "despatched_drums",
            "despatched_drummed_grams",
            "despatched_drums_bp",
            "stored_drums",
        ),
    )


def molybdenum_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one molybdenum consignment."""
    return assayed_position(
        _bound(engine, actor, "molybdenum_consignment", parent_id),
        ("product_kind", "destination_kind", "drum_count"),
        "molybdenum_assay_certificate",
        ("molybdenite_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("molybdenum_warehouse_receipt", "drum_count", ("stored", "released")),
        ("molybdenum_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
        (
            "loaded_drums",
            "loaded_lot_cents",
            "despatched_drums",
            "despatched_drummed_grams",
            "despatched_drums_bp",
            "stored_drums",
        ),
    )


def vanadium_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one vanadium consignment."""
    return assayed_position(
        _bound(engine, actor, "vanadium_consignment", parent_id),
        ("product_kind", "destination_kind", "drum_count"),
        "vanadium_assay_certificate",
        ("vanadium_slag_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("vanadium_bonded_warehouse_receipt", "drum_count", ("stored", "released")),
        ("vanadium_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
        (
            "loaded_drums",
            "loaded_lot_cents",
            "despatched_drums",
            "despatched_drummed_grams",
            "despatched_drums_bp",
            "stored_drums",
        ),
    )
