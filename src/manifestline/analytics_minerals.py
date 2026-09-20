"""Minerals analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "slate_logistics_health": (
        "slate_consignment",
        "slate_kind",
        "crate_count",
        "slate_flexural_assay",
        ("slate_block_lot", "block_grams", "trimmed", "quarry_name"),
        ("slate_origin_declaration", "declaration_kind"),
        "consignments",
    ),
    "limestone_logistics_health": (
        "limestone_consignment",
        "limestone_kind",
        "wagon_count",
        "limestone_purity_assay",
        ("limestone_quarry_lot", "stone_grams", "screened", "quarry_name"),
        ("limestone_export_declaration", "declaration_kind"),
        "consignments",
    ),
    "silica_sand_logistics_health": (
        "silica_sand_consignment",
        "sand_kind",
        "bulk_bag_count",
        "silica_sand_purity_assay",
        ("silica_sand_pit_lot", "sand_grams", "dried", "pit_name"),
        ("silica_sand_export_declaration", "declaration_kind"),
        "consignments",
    ),
    "feldspar_logistics_health": (
        "feldspar_consignment",
        "feldspar_kind",
        "bulk_bag_count",
        "feldspar_alkali_assay",
        ("feldspar_ore_lot", "ore_grams", "milled", "mine_name"),
        ("feldspar_export_declaration", "declaration_kind"),
        "consignments",
    ),
    "kaolin_logistics_health": (
        "kaolin_consignment",
        "kaolin_kind",
        "pallet_count",
        "kaolin_brightness_assay",
        ("kaolin_pit_lot", "clay_grams", "refined", "pit_name"),
        ("kaolin_export_declaration", "declaration_kind"),
        "consignments",
    ),
    "bentonite_logistics_health": (
        "bentonite_consignment",
        "bentonite_kind",
        "bulk_bag_count",
        "bentonite_swelling_assay",
        ("bentonite_pit_lot", "clay_grams", "activated", "pit_name"),
        ("bentonite_export_declaration", "declaration_kind"),
        "consignments",
    ),
    "perlite_logistics_health": (
        "perlite_consignment",
        "perlite_kind",
        "bulk_bag_count",
        "perlite_density_assay",
        ("perlite_ore_lot", "ore_grams", "expanded", "mine_name"),
        ("perlite_export_declaration", "declaration_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
