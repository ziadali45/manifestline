"""Nut Oil services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "cashew_consignment_position": (
        "cashew_consignment",
        ("kernel_grade", "process_kind", "carton_count"),
        "cashew_kernel_grading",
        ("cashew_raw_nut_lot", ("bag_count", "lot_cents"), ("peeled",)),
        ("cashew_warehouse_receipt", "carton_count", ("stored", "released")),
        ("cashew_vacuum_packing_run", ("carton_count", "packed_grams"), ("cartoned",)),
    ),
    "pistachio_consignment_position": (
        "pistachio_consignment",
        ("variety_kind", "format_kind", "pack_count"),
        "pistachio_aflatoxin_assay",
        ("pistachio_harvest_lot", ("bin_count", "lot_cents"), ("sorted",)),
        ("pistachio_cold_store_receipt", "pallet_count", ("chilled", "released")),
        ("pistachio_retail_packing_order", ("pack_count", "packed_grams"), ("despatched",)),
    ),
    "olive_oil_consignment_position": (
        "olive_oil_consignment",
        ("oil_grade", "harvest_kind", "bottle_count"),
        "olive_oil_acidity_assay",
        ("olive_pressing_batch", ("oil_grams", "pressing_cents"), ("settled",)),
        ("olive_oil_tank_storage", "tank_count", ("stored", "drawn")),
        ("olive_oil_bottling_run", ("bottle_count", "filled_grams"), ("labelled",)),
    ),
    "honey_consignment_position": (
        "honey_consignment",
        ("honey_kind", "format_kind", "drum_count"),
        "honey_moisture_assay",
        ("honey_harvest_lot", ("frame_count", "lot_cents"), ("settled",)),
        ("honey_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("honey_drum_filling_run", ("drum_count", "filled_grams"), ("labelled",)),
    ),
    "cork_consignment_position": (
        "cork_consignment",
        ("cork_kind", "grade_kind", "bale_count"),
        "cork_tca_screening_certificate",
        ("cork_bark_harvest_lot", ("plank_count", "lot_cents"), ("graded",)),
        ("cork_warehouse_receipt", "bale_count", ("stored", "released")),
        ("cork_bale_pressing_order", ("bale_count", "pressed_grams"), ("despatched",)),
    ),
    "jute_consignment_position": (
        "jute_consignment",
        ("fibre_kind", "product_kind", "bale_count"),
        "jute_moisture_assay",
        ("jute_fibre_lot", ("bale_count", "lot_cents"), ("spun",)),
        ("jute_warehouse_receipt", "bale_count", ("stored", "released")),
        ("jute_baling_order", ("bale_count", "baled_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
