"""Nut Oil analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "cashew_logistics_health": (
        "cashew_consignment",
        "kernel_grade",
        "carton_count",
        "cashew_kernel_grading",
        ("cashew_raw_nut_lot", "raw_weight_grams", "peeled", "supplier_name"),
        ("cashew_phytosanitary_certificate", "certificate_kind"),
    ),
    "pistachio_logistics_health": (
        "pistachio_consignment",
        "variety_kind",
        "pack_count",
        "pistachio_aflatoxin_assay",
        ("pistachio_harvest_lot", "harvest_grams", "sorted", "orchard_name"),
        ("pistachio_export_declaration", "declaration_kind"),
    ),
    "olive_oil_logistics_health": (
        "olive_oil_consignment",
        "oil_grade",
        "bottle_count",
        "olive_oil_acidity_assay",
        ("olive_pressing_batch", "oil_grams", "settled", "mill_name"),
        ("olive_oil_origin_certificate", "certification_kind"),
    ),
    "honey_export_logistics_health": (
        "honey_consignment",
        "honey_kind",
        "drum_count",
        "honey_moisture_assay",
        ("honey_harvest_lot", "harvest_grams", "settled", "apiary_name"),
        ("honey_authenticity_certificate", "test_kind"),
    ),
    "cork_logistics_health": (
        "cork_consignment",
        "cork_kind",
        "bale_count",
        "cork_tca_screening_certificate",
        ("cork_bark_harvest_lot", "bark_grams", "graded", "forest_name"),
        ("cork_forest_certification_declaration", "scheme_kind"),
    ),
    "jute_logistics_health": (
        "jute_consignment",
        "fibre_kind",
        "bale_count",
        "jute_moisture_assay",
        ("jute_fibre_lot", "fibre_grams", "spun", "supplier_name"),
        ("jute_export_declaration", "declaration_kind"),
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
