"""Secure Cargo analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "vaccine_logistics_health": (
        "vaccine_consignment",
        "vaccine_kind",
        "shipper_count",
        "vaccine_potency_assay",
        ("vaccine_batch_lot", "vial_grams", "released", "facility_name"),
        ("vaccine_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "blood_product_logistics_health": (
        "blood_product_consignment",
        "component_kind",
        "cooler_count",
        "blood_product_compatibility_assay",
        ("blood_product_donation_lot", "unit_grams", "cleared", "centre_name"),
        ("blood_product_transfusion_certificate", "certificate_kind"),
        "consignments",
    ),
    "organ_transport_logistics_health": (
        "organ_transport_consignment",
        "organ_kind",
        "case_count",
        "organ_transport_viability_assay",
        ("organ_transport_donor_referral_lot", "organ_grams", "accepted", "hospital_name"),
        ("organ_transport_transplant_certificate", "certificate_kind"),
        "consignments",
    ),
    "currency_shipment_logistics_health": (
        "currency_shipment_consignment",
        "currency_kind",
        "cassette_count",
        "currency_shipment_authenticity_assay",
        ("currency_shipment_vault_lot", "note_grams", "verified", "vault_name"),
        ("currency_shipment_central_bank_certificate", "certificate_kind"),
        "consignments",
    ),
    "bullion_logistics_health": (
        "bullion_consignment",
        "metal_kind",
        "crate_count",
        "bullion_fineness_assay",
        ("bullion_refinery_lot", "bar_grams", "accepted", "refinery_name"),
        ("bullion_vault_certificate", "certificate_kind"),
        "consignments",
    ),
    "gemstone_logistics_health": (
        "gemstone_consignment",
        "stone_kind",
        "parcel_count",
        "gemstone_grading_assay",
        ("gemstone_mine_lot", "rough_grams", "accepted", "mine_name"),
        ("gemstone_export_certificate", "certificate_kind"),
        "consignments",
    ),
    "watch_jewellery_logistics_health": (
        "watch_jewellery_consignment",
        "piece_kind",
        "box_count",
        "watch_jewellery_authenticity_assay",
        ("watch_jewellery_atelier_lot", "piece_grams", "accepted", "atelier_name"),
        ("watch_jewellery_valuation_certificate", "certificate_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
