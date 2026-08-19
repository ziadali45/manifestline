"""Exact health analytics for the secure_cargo commodity areas."""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import assayed_health_case
from manifestline import analytics_secure_cargo as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.vaccine_logistics_health,
        "vaccine_consignment",
        "viral_vector",
        "vaccine_potency_assay",
        (
            "vaccine_batch_lot",
            "released",
            "vial_grams",
            38400000,
            "facility_name",
            "North ultracold facility",
        ),
        ("vaccine_export_certificate", "VEC-53-H1", "certificate_kind", "batch_release"),
    ),
    (
        ana.blood_product_logistics_health,
        "blood_product_consignment",
        "plasma",
        "blood_product_compatibility_assay",
        (
            "blood_product_donation_lot",
            "cleared",
            "unit_grams",
            97200000,
            "centre_name",
            "Harbour blood centre",
        ),
        (
            "blood_product_transfusion_certificate",
            "BTC-53-H1",
            "certificate_kind",
            "donor_screening",
        ),
    ),
    (
        ana.organ_transport_logistics_health,
        "organ_transport_consignment",
        "liver",
        "organ_transport_viability_assay",
        (
            "organ_transport_donor_referral_lot",
            "accepted",
            "organ_grams",
            8640,
            "hospital_name",
            "St Aldhelm transplant hospital",
        ),
        ("organ_transport_transplant_certificate", "OTC-53-H1", "certificate_kind", "allocation"),
    ),
    (
        ana.currency_shipment_logistics_health,
        "currency_shipment_consignment",
        "coins",
        "currency_shipment_authenticity_assay",
        (
            "currency_shipment_vault_lot",
            "verified",
            "note_grams",
            21600000,
            "vault_name",
            "Central vault north",
        ),
        ("currency_shipment_central_bank_certificate", "CBC-53-H1", "certificate_kind", "issuance"),
    ),
    (
        ana.bullion_logistics_health,
        "bullion_consignment",
        "silver",
        "bullion_fineness_assay",
        (
            "bullion_refinery_lot",
            "accepted",
            "bar_grams",
            2500000,
            "refinery_name",
            "Meridian refinery",
        ),
        ("bullion_vault_certificate", "BVC-53-H1", "certificate_kind", "assay"),
    ),
    (
        ana.gemstone_logistics_health,
        "gemstone_consignment",
        "ruby",
        "gemstone_grading_assay",
        ("gemstone_mine_lot", "accepted", "rough_grams", 184000, "mine_name", "Kestrel gem mine"),
        ("gemstone_export_certificate", "GEC-53-H1", "certificate_kind", "kimberley"),
    ),
    (
        ana.watch_jewellery_logistics_health,
        "watch_jewellery_consignment",
        "necklace",
        "watch_jewellery_authenticity_assay",
        (
            "watch_jewellery_atelier_lot",
            "accepted",
            "piece_grams",
            39600,
            "atelier_name",
            "Atelier Marchand",
        ),
        ("watch_jewellery_valuation_certificate", "WVC-53-H1", "certificate_kind", "valuation"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, SECURE_CARGO_ROWS, case)
