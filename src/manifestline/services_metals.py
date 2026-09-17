"""Metals services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "zinc_concentrate_consignment_position": (
        "zinc_concentrate_consignment",
        ("concentrate_kind", "destination_kind", "bag_count"),
        "zinc_concentrate_assay_certificate",
        ("zinc_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",)),
        ("zinc_concentrate_warehouse_receipt", "bag_count", ("stored", "released")),
        ("zinc_concentrate_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
    ),
    "lead_concentrate_consignment_position": (
        "lead_concentrate_consignment",
        ("concentrate_kind", "destination_kind", "bag_count"),
        "lead_concentrate_assay_certificate",
        ("lead_concentrate_stockpile_lot", ("bag_count", "lot_cents"), ("loaded",)),
        ("lead_concentrate_bonded_receipt", "bag_count", ("stored", "released")),
        ("lead_concentrate_sealed_bagging_order", ("bag_count", "sealed_grams"), ("despatched",)),
    ),
    "tin_concentrate_consignment_position": (
        "tin_concentrate_consignment",
        ("concentrate_kind", "destination_kind", "drum_count"),
        "tin_concentrate_assay_certificate",
        ("tin_concentrate_drum_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("tin_concentrate_warehouse_receipt", "drum_count", ("stored", "released")),
        ("tin_concentrate_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
    ),
    "cobalt_consignment_position": (
        "cobalt_consignment",
        ("product_kind", "destination_kind", "drum_count"),
        "cobalt_assay_certificate",
        ("cobalt_feed_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("cobalt_bonded_warehouse_receipt", "drum_count", ("stored", "released")),
        ("cobalt_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
    ),
    "tungsten_consignment_position": (
        "tungsten_consignment",
        ("concentrate_kind", "destination_kind", "drum_count"),
        "tungsten_assay_certificate",
        ("tungsten_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("tungsten_warehouse_receipt", "drum_count", ("stored", "released")),
        ("tungsten_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
    ),
    "molybdenum_consignment_position": (
        "molybdenum_consignment",
        ("product_kind", "destination_kind", "drum_count"),
        "molybdenum_assay_certificate",
        ("molybdenite_concentrate_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("molybdenum_warehouse_receipt", "drum_count", ("stored", "released")),
        ("molybdenum_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
    ),
    "vanadium_consignment_position": (
        "vanadium_consignment",
        ("product_kind", "destination_kind", "drum_count"),
        "vanadium_assay_certificate",
        ("vanadium_slag_lot", ("drum_count", "lot_cents"), ("loaded",)),
        ("vanadium_bonded_warehouse_receipt", "drum_count", ("stored", "released")),
        ("vanadium_drumming_order", ("drum_count", "drummed_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
