"""Services Round8D: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def cashew_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cashew consignment."""
    return assayed_position(
        _bound(engine, actor, "cashew_consignment", parent_id),
        ("kernel_grade", "process_kind", "carton_count"),
        "cashew_kernel_grading",
        ("cashew_raw_nut_lot", ("bag_count", "lot_cents"), ("peeled",)),
        ("cashew_warehouse_receipt", "carton_count", ("stored", "released")),
        ("cashew_vacuum_packing_run", ("carton_count", "packed_grams"), ("cartoned",)),
        (
            "peeled_bags",
            "peeled_lot_cents",
            "cartoned_cartons",
            "cartoned_packed_grams",
            "cartoned_cartons_bp",
            "stored_cartons",
        ),
    )


def pistachio_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one pistachio consignment."""
    return assayed_position(
        _bound(engine, actor, "pistachio_consignment", parent_id),
        ("variety_kind", "format_kind", "pack_count"),
        "pistachio_aflatoxin_assay",
        ("pistachio_harvest_lot", ("bin_count", "lot_cents"), ("sorted",)),
        ("pistachio_cold_store_receipt", "pallet_count", ("chilled", "released")),
        ("pistachio_retail_packing_order", ("pack_count", "packed_grams"), ("despatched",)),
        (
            "sorted_bins",
            "sorted_lot_cents",
            "despatched_packs",
            "despatched_packed_grams",
            "despatched_packs_bp",
            "stored_pallets",
        ),
    )


def olive_oil_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one olive oil consignment."""
    return assayed_position(
        _bound(engine, actor, "olive_oil_consignment", parent_id),
        ("oil_grade", "harvest_kind", "bottle_count"),
        "olive_oil_acidity_assay",
        ("olive_pressing_batch", ("oil_grams", "pressing_cents"), ("settled",)),
        ("olive_oil_tank_storage", "tank_count", ("stored", "drawn")),
        ("olive_oil_bottling_run", ("bottle_count", "filled_grams"), ("labelled",)),
        (
            "settled_oil_grams",
            "settled_lot_cents",
            "labelled_bottles",
            "labelled_filled_grams",
            "labelled_bottles_bp",
            "stored_tanks",
        ),
    )


def honey_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one honey consignment."""
    return assayed_position(
        _bound(engine, actor, "honey_consignment", parent_id),
        ("honey_kind", "format_kind", "drum_count"),
        "honey_moisture_assay",
        ("honey_harvest_lot", ("frame_count", "lot_cents"), ("settled",)),
        ("honey_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("honey_drum_filling_run", ("drum_count", "filled_grams"), ("labelled",)),
        (
            "settled_frames",
            "settled_lot_cents",
            "labelled_drums",
            "labelled_filled_grams",
            "labelled_drums_bp",
            "stored_pallets",
        ),
    )


def cork_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one cork consignment."""
    return assayed_position(
        _bound(engine, actor, "cork_consignment", parent_id),
        ("cork_kind", "grade_kind", "bale_count"),
        "cork_tca_screening_certificate",
        ("cork_bark_harvest_lot", ("plank_count", "lot_cents"), ("graded",)),
        ("cork_warehouse_receipt", "bale_count", ("stored", "released")),
        ("cork_bale_pressing_order", ("bale_count", "pressed_grams"), ("despatched",)),
        (
            "graded_planks",
            "graded_lot_cents",
            "despatched_bales",
            "despatched_pressed_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )


def jute_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one jute consignment."""
    return assayed_position(
        _bound(engine, actor, "jute_consignment", parent_id),
        ("fibre_kind", "product_kind", "bale_count"),
        "jute_moisture_assay",
        ("jute_fibre_lot", ("bale_count", "lot_cents"), ("spun",)),
        ("jute_warehouse_receipt", "bale_count", ("stored", "released")),
        ("jute_baling_order", ("bale_count", "baled_grams"), ("despatched",)),
        (
            "spun_bales",
            "spun_lot_cents",
            "despatched_bales",
            "despatched_baled_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )
