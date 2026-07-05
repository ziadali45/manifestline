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
