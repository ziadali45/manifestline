"""Secure Cargo analytics: area health analytics."""

from __future__ import annotations


def vaccine_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Vaccine Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "vaccine_consignment",
        "vaccine_kind",
        "shipper_count",
        "vaccine_potency_assay",
        ("vaccine_batch_lot", "vial_grams", "released", "facility_name"),
        ("vaccine_export_certificate", "certificate_kind"),
        "consignments",
    )


def blood_product_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Blood Product Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "blood_product_consignment",
        "component_kind",
        "cooler_count",
        "blood_product_compatibility_assay",
        ("blood_product_donation_lot", "unit_grams", "cleared", "centre_name"),
        ("blood_product_transfusion_certificate", "certificate_kind"),
        "consignments",
    )
