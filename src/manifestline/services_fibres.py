"""Fibres services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "tea_consignment_position": (
        "tea_consignment",
        ("leaf_kind", "pack_kind", "chest_count"),
        "tea_tasting_assay",
        ("tea_garden_lot", ("chest_count", "leaf_cents"), ("accepted",)),
        ("tea_warehouse_receipt", "chest_count", ("stored", "released")),
        ("tea_chest_packing_order", ("chest_count", "packed_leaf_grams"), ("despatched",)),
    ),
    "sesame_consignment_position": (
        "sesame_consignment",
        ("seed_kind", "grade_kind", "bag_count"),
        "sesame_purity_assay",
        ("sesame_harvest_lot", ("bag_count", "seed_cents"), ("accepted",)),
        ("sesame_warehouse_receipt", "bag_count", ("stored", "released")),
        ("sesame_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
    ),
    "flax_consignment_position": (
        "flax_consignment",
        ("retting_kind", "output_kind", "bale_count"),
        "flax_fineness_assay",
        ("flax_straw_lot", ("bale_count", "straw_cents"), ("scotched",)),
        ("flax_warehouse_receipt", "bale_count", ("stored", "released")),
        ("flax_bale_pressing_order", ("bale_count", "pressed_flax_grams"), ("despatched",)),
    ),
    "hemp_consignment_position": (
        "hemp_consignment",
        ("cultivar_kind", "output_kind", "bale_count"),
        "hemp_thc_assay",
        ("hemp_stalk_lot", ("bale_count", "stalk_cents"), ("decorticated",)),
        ("hemp_warehouse_receipt", "bale_count", ("stored", "released")),
        ("hemp_bale_wrapping_order", ("bale_count", "wrapped_hemp_grams"), ("despatched",)),
    ),
    "sisal_consignment_position": (
        "sisal_consignment",
        ("grade_kind", "output_kind", "bale_count"),
        "sisal_tensile_assay",
        ("sisal_leaf_lot", ("bale_count", "leaf_cents"), ("brushed",)),
        ("sisal_warehouse_receipt", "bale_count", ("stored", "released")),
        ("sisal_bale_pressing_order", ("bale_count", "pressed_sisal_grams"), ("despatched",)),
    ),
    "coir_consignment_position": (
        "coir_consignment",
        ("coir_kind", "output_kind", "bale_count"),
        "coir_salt_assay",
        ("coir_husk_lot", ("bale_count", "husk_cents"), ("defibred",)),
        ("coir_warehouse_receipt", "bale_count", ("stored", "released")),
        ("coir_bale_strapping_order", ("bale_count", "strapped_coir_grams"), ("despatched",)),
    ),
    "ramie_consignment_position": (
        "ramie_consignment",
        ("cultivar_kind", "output_kind", "bale_count"),
        "ramie_gum_assay",
        ("ramie_ribbon_lot", ("bale_count", "ribbon_cents"), ("degummed",)),
        ("ramie_warehouse_receipt", "bale_count", ("stored", "released")),
        ("ramie_bale_packing_order", ("bale_count", "packed_ramie_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
