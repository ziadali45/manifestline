"""Bulk Cargo analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "bauxite_logistics_health": (
        "bauxite_consignment",
        "ore_kind",
        "barge_count",
        "bauxite_alumina_assay",
        ("bauxite_mine_lot", "ore_grams", "accepted", "pit_name"),
        ("bauxite_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "alumina_logistics_health": (
        "alumina_consignment",
        "grade_kind",
        "bag_count",
        "alumina_purity_assay",
        ("alumina_refinery_lot", "alumina_grams", "accepted", "refinery_name"),
        ("alumina_quality_certificate", "certificate_kind"),
        "consignments",
    ),
    "urea_logistics_health": (
        "urea_consignment",
        "grade_kind",
        "pallet_count",
        "urea_nitrogen_assay",
        ("urea_plant_lot", "urea_grams", "accepted", "plant_name"),
        ("urea_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "sulphur_logistics_health": (
        "sulphur_consignment",
        "form_kind",
        "hopper_count",
        "sulphur_purity_assay",
        ("sulphur_recovery_lot", "sulphur_grams", "accepted", "recovery_unit_name"),
        ("sulphur_hazard_certificate", "certificate_kind"),
        "consignments",
    ),
    "bitumen_logistics_health": (
        "bitumen_consignment",
        "grade_kind",
        "drum_count",
        "bitumen_penetration_assay",
        ("bitumen_refinery_lot", "bitumen_grams", "accepted", "refinery_name"),
        ("bitumen_quality_certificate", "certificate_kind"),
        "consignments",
    ),
    "ethanol_logistics_health": (
        "ethanol_consignment",
        "grade_kind",
        "tank_count",
        "ethanol_purity_assay",
        ("ethanol_distillery_lot", "ethanol_grams", "accepted", "distillery_name"),
        ("ethanol_excise_certificate", "certificate_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
