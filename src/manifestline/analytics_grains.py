"""Grains analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "quinoa_export_logistics_health": (
        "quinoa_consignment",
        "seed_kind",
        "bag_count",
        "quinoa_moisture_assay",
        ("quinoa_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("quinoa_export_declaration", "declaration_kind"),
    ),
    "lentil_trade_logistics_health": (
        "lentil_consignment",
        "lentil_kind",
        "bag_count",
        "lentil_moisture_assay",
        ("lentil_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("lentil_trade_declaration", "declaration_kind"),
    ),
    "chickpea_trade_logistics_health": (
        "chickpea_consignment",
        "chickpea_kind",
        "bag_count",
        "chickpea_moisture_assay",
        ("chickpea_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("chickpea_trade_declaration", "declaration_kind"),
    ),
    "soybean_trade_logistics_health": (
        "soybean_consignment",
        "soybean_kind",
        "bag_count",
        "soybean_protein_assay",
        ("soybean_harvest_lot", "harvest_grams", "graded", "supplier_name"),
        ("soybean_trade_declaration", "declaration_kind"),
    ),
    "maize_export_logistics_health": (
        "maize_export_shipment",
        "maize_kind",
        "wagon_count",
        "maize_quality_assay",
        ("maize_elevator_lot", "elevator_grams", "loaded", "elevator_name"),
        ("maize_export_declaration", "declaration_kind"),
        "shipments",
    ),
    "sorghum_trade_logistics_health": (
        "sorghum_consignment",
        "sorghum_kind",
        "bag_count",
        "sorghum_tannin_assay",
        ("sorghum_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("sorghum_trade_declaration", "declaration_kind"),
    ),
    "millet_trade_logistics_health": (
        "millet_consignment",
        "millet_kind",
        "bag_count",
        "millet_moisture_assay",
        ("millet_harvest_lot", "harvest_grams", "polished", "supplier_name"),
        ("millet_trade_declaration", "declaration_kind"),
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
