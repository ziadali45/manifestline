"""Fibres analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "tea_export_logistics_health": (
        "tea_consignment",
        "leaf_kind",
        "chest_count",
        "tea_tasting_assay",
        ("tea_garden_lot", "leaf_grams", "accepted", "garden_name"),
        ("tea_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "sesame_seed_logistics_health": (
        "sesame_consignment",
        "seed_kind",
        "bag_count",
        "sesame_purity_assay",
        ("sesame_harvest_lot", "seed_grams", "accepted", "farm_name"),
        ("sesame_export_declaration", "filing_kind"),
        "consignments",
    ),
    "flax_fibre_logistics_health": (
        "flax_consignment",
        "retting_kind",
        "bale_count",
        "flax_fineness_assay",
        ("flax_straw_lot", "straw_grams", "scotched", "grower_name"),
        ("flax_origin_declaration", "provenance_kind"),
        "consignments",
    ),
    "hemp_fibre_logistics_health": (
        "hemp_consignment",
        "cultivar_kind",
        "bale_count",
        "hemp_thc_assay",
        ("hemp_stalk_lot", "stalk_grams", "decorticated", "grower_name"),
        ("hemp_licence_declaration", "licence_kind"),
        "consignments",
    ),
    "sisal_fibre_logistics_health": (
        "sisal_consignment",
        "grade_kind",
        "bale_count",
        "sisal_tensile_assay",
        ("sisal_leaf_lot", "leaf_grams", "brushed", "estate_name"),
        ("sisal_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "coir_fibre_logistics_health": (
        "coir_consignment",
        "coir_kind",
        "bale_count",
        "coir_salt_assay",
        ("coir_husk_lot", "husk_grams", "defibred", "grove_name"),
        ("coir_export_declaration", "filing_kind"),
        "consignments",
    ),
    "ramie_fibre_logistics_health": (
        "ramie_consignment",
        "cultivar_kind",
        "bale_count",
        "ramie_gum_assay",
        ("ramie_ribbon_lot", "ribbon_grams", "degummed", "grower_name"),
        ("ramie_origin_certificate", "certificate_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
