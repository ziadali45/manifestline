"""Fruit services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "banana_consignment_position": (
        "banana_consignment",
        ("cultivar_kind", "pack_kind", "carton_count"),
        "banana_ripeness_assay",
        ("banana_plantation_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("banana_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("banana_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "citrus_consignment_position": (
        "citrus_consignment",
        ("variety_kind", "pack_kind", "carton_count"),
        "citrus_brix_assay",
        ("citrus_grove_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("citrus_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("citrus_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "avocado_consignment_position": (
        "avocado_consignment",
        ("variety_kind", "pack_kind", "tray_count"),
        "avocado_dry_matter_assay",
        ("avocado_orchard_lot", ("tray_count", "fruit_cents"), ("accepted",)),
        ("avocado_cold_store_receipt", "tray_count", ("chilled", "released")),
        ("avocado_tray_packing_order", ("tray_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "mango_consignment_position": (
        "mango_consignment",
        ("variety_kind", "pack_kind", "carton_count"),
        "mango_brix_assay",
        ("mango_orchard_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("mango_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("mango_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "pineapple_consignment_position": (
        "pineapple_consignment",
        ("variety_kind", "pack_kind", "carton_count"),
        "pineapple_brix_assay",
        ("pineapple_field_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("pineapple_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("pineapple_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "grape_consignment_position": (
        "grape_consignment",
        ("variety_kind", "pack_kind", "carton_count"),
        "grape_brix_assay",
        ("grape_vineyard_lot", ("carton_count", "fruit_cents"), ("accepted",)),
        ("grape_cold_store_receipt", "carton_count", ("chilled", "released")),
        ("grape_carton_packing_order", ("carton_count", "packed_fruit_grams"), ("despatched",)),
    ),
    "berry_consignment_position": (
        "berry_consignment",
        ("berry_kind", "pack_kind", "punnet_count"),
        "berry_firmness_assay",
        ("berry_field_lot", ("punnet_count", "fruit_cents"), ("accepted",)),
        ("berry_cold_store_receipt", "punnet_count", ("chilled", "released")),
        ("berry_punnet_packing_order", ("punnet_count", "packed_berry_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
