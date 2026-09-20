"""Fruit analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "banana_export_logistics_health": (
        "banana_consignment",
        "cultivar_kind",
        "carton_count",
        "banana_ripeness_assay",
        ("banana_plantation_lot", "bunch_grams", "accepted", "plantation_name"),
        ("banana_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "citrus_export_logistics_health": (
        "citrus_consignment",
        "variety_kind",
        "carton_count",
        "citrus_brix_assay",
        ("citrus_grove_lot", "fruit_grams", "accepted", "grove_name"),
        ("citrus_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "avocado_export_logistics_health": (
        "avocado_consignment",
        "variety_kind",
        "tray_count",
        "avocado_dry_matter_assay",
        ("avocado_orchard_lot", "fruit_grams", "accepted", "orchard_name"),
        ("avocado_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "mango_export_logistics_health": (
        "mango_consignment",
        "variety_kind",
        "carton_count",
        "mango_brix_assay",
        ("mango_orchard_lot", "fruit_grams", "accepted", "orchard_name"),
        ("mango_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "pineapple_export_logistics_health": (
        "pineapple_consignment",
        "variety_kind",
        "carton_count",
        "pineapple_brix_assay",
        ("pineapple_field_lot", "fruit_grams", "accepted", "field_name"),
        ("pineapple_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "grape_export_logistics_health": (
        "grape_consignment",
        "variety_kind",
        "carton_count",
        "grape_brix_assay",
        ("grape_vineyard_lot", "bunch_grams", "accepted", "vineyard_name"),
        ("grape_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "berry_export_logistics_health": (
        "berry_consignment",
        "berry_kind",
        "punnet_count",
        "berry_firmness_assay",
        ("berry_field_lot", "berry_grams", "accepted", "field_name"),
        ("berry_export_certificate", "certificate_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
