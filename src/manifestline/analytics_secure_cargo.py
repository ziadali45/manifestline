"""Secure Cargo analytics: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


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


def organ_transport_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Organ Transport Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "organ_transport_consignment",
        "organ_kind",
        "case_count",
        "organ_transport_viability_assay",
        ("organ_transport_donor_referral_lot", "organ_grams", "accepted", "hospital_name"),
        ("organ_transport_transplant_certificate", "certificate_kind"),
        "consignments",
    )


def currency_shipment_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Currency Shipment Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "currency_shipment_consignment",
        "currency_kind",
        "cassette_count",
        "currency_shipment_authenticity_assay",
        ("currency_shipment_vault_lot", "note_grams", "verified", "vault_name"),
        ("currency_shipment_central_bank_certificate", "certificate_kind"),
        "consignments",
    )


def bullion_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bullion Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "bullion_consignment",
        "metal_kind",
        "crate_count",
        "bullion_fineness_assay",
        ("bullion_refinery_lot", "bar_grams", "accepted", "refinery_name"),
        ("bullion_vault_certificate", "certificate_kind"),
        "consignments",
    )


def gemstone_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Gemstone Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "gemstone_consignment",
        "stone_kind",
        "parcel_count",
        "gemstone_grading_assay",
        ("gemstone_mine_lot", "rough_grams", "accepted", "mine_name"),
        ("gemstone_export_certificate", "certificate_kind"),
        "consignments",
    )


def watch_jewellery_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Watch Jewellery Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "watch_jewellery_consignment",
        "piece_kind",
        "box_count",
        "watch_jewellery_authenticity_assay",
        ("watch_jewellery_atelier_lot", "piece_grams", "accepted", "atelier_name"),
        ("watch_jewellery_valuation_certificate", "certificate_kind"),
        "consignments",
    )
