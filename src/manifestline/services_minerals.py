"""Minerals services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "slate_consignment_position": (
        "slate_consignment",
        ("slate_kind", "finish_kind", "crate_count"),
        "slate_flexural_assay",
        ("slate_block_lot", ("crate_count", "lot_cents"), ("trimmed",)),
        ("slate_warehouse_receipt", "crate_count", ("stored", "released")),
        ("slate_crating_order", ("crate_count", "crated_grams"), ("despatched",)),
    ),
    "limestone_consignment_position": (
        "limestone_consignment",
        ("limestone_kind", "product_kind", "wagon_count"),
        "limestone_purity_assay",
        ("limestone_quarry_lot", ("wagon_count", "lot_cents"), ("screened",)),
        ("limestone_silo_receipt", "wagon_count", ("stored", "released")),
        ("limestone_loading_order", ("wagon_count", "loaded_grams"), ("despatched",)),
    ),
    "silica_sand_consignment_position": (
        "silica_sand_consignment",
        ("sand_kind", "grade_kind", "bulk_bag_count"),
        "silica_sand_purity_assay",
        ("silica_sand_pit_lot", ("bulk_bag_count", "lot_cents"), ("dried",)),
        ("silica_sand_silo_receipt", "bulk_bag_count", ("stored", "released")),
        ("silica_sand_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
    ),
    "feldspar_consignment_position": (
        "feldspar_consignment",
        ("feldspar_kind", "product_kind", "bulk_bag_count"),
        "feldspar_alkali_assay",
        ("feldspar_ore_lot", ("bulk_bag_count", "lot_cents"), ("milled",)),
        ("feldspar_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("feldspar_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
    ),
    "kaolin_consignment_position": (
        "kaolin_consignment",
        ("kaolin_kind", "product_kind", "pallet_count"),
        "kaolin_brightness_assay",
        ("kaolin_pit_lot", ("pallet_count", "lot_cents"), ("refined",)),
        ("kaolin_warehouse_receipt", "pallet_count", ("stored", "released")),
        ("kaolin_bagging_order", ("pallet_count", "bagged_grams"), ("despatched",)),
    ),
    "bentonite_consignment_position": (
        "bentonite_consignment",
        ("bentonite_kind", "product_kind", "bulk_bag_count"),
        "bentonite_swelling_assay",
        ("bentonite_pit_lot", ("bulk_bag_count", "lot_cents"), ("activated",)),
        ("bentonite_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("bentonite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
    ),
    "perlite_consignment_position": (
        "perlite_consignment",
        ("perlite_kind", "product_kind", "bulk_bag_count"),
        "perlite_density_assay",
        ("perlite_ore_lot", ("bulk_bag_count", "lot_cents"), ("expanded",)),
        ("perlite_warehouse_receipt", "bulk_bag_count", ("stored", "released")),
        ("perlite_bagging_order", ("bulk_bag_count", "bagged_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
