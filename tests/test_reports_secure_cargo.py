"""Exact report outcomes for the secure_cargo commodity areas."""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_blood_product_logistics import (
    blood_product_logistics_by_component_kind,
    blood_product_logistics_donation_lot_costs,
    blood_product_logistics_pipeline,
)
from manifestline.reports_bullion_logistics import (
    bullion_logistics_by_metal_kind,
    bullion_logistics_pipeline,
    bullion_logistics_refinery_lot_costs,
)
from manifestline.reports_currency_shipment_logistics import (
    currency_shipment_logistics_by_currency_kind,
    currency_shipment_logistics_pipeline,
    currency_shipment_logistics_vault_lot_costs,
)
from manifestline.reports_gemstone_logistics import (
    gemstone_logistics_by_stone_kind,
    gemstone_logistics_mine_lot_costs,
    gemstone_logistics_pipeline,
)
from manifestline.reports_organ_transport_logistics import (
    organ_transport_logistics_by_organ_kind,
    organ_transport_logistics_donor_referral_lot_costs,
    organ_transport_logistics_pipeline,
)
from manifestline.reports_vaccine_logistics import (
    vaccine_logistics_batch_lot_costs,
    vaccine_logistics_by_vaccine_kind,
    vaccine_logistics_pipeline,
)
from manifestline.reports_watch_jewellery_logistics import (
    watch_jewellery_logistics_atelier_lot_costs,
    watch_jewellery_logistics_by_piece_kind,
    watch_jewellery_logistics_pipeline,
)

CASES = [
    (
        (
            vaccine_logistics_pipeline,
            vaccine_logistics_by_vaccine_kind,
            vaccine_logistics_batch_lot_costs,
        ),
        "vaccine_consignment",
        "viral_vector",
        (
            "vaccine_batch_lot",
            {
                "code": "VBL-17-R1",
                "facility_name": "North ultracold facility",
                "shipper_count": 480,
                "vial_grams": 38400000,
                "batch_cents": 412000,
                "received_on": "2029-08-21",
            },
            ("quarantined", "released"),
        ),
        (
            "vaccine_potency_assay",
            {
                "code": "VPA-35-R1",
                "potency_bp": 9640,
                "purity_bp": 9910,
                "sample_count": 42,
                "assay_cents": 68500,
                "assayed_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            blood_product_logistics_pipeline,
            blood_product_logistics_by_component_kind,
            blood_product_logistics_donation_lot_costs,
        ),
        "blood_product_consignment",
        "plasma",
        (
            "blood_product_donation_lot",
            {
                "code": "BDL-17-R1",
                "centre_name": "Harbour blood centre",
                "cooler_count": 360,
                "unit_grams": 97200000,
                "collection_cents": 358000,
                "collected_on": "2029-09-18",
            },
            ("screened", "cleared"),
        ),
        (
            "blood_product_compatibility_assay",
            {
                "code": "BCA-35-R1",
                "match_bp": 9980,
                "antibody_bp": 120,
                "sample_count": 40,
                "assay_cents": 61200,
                "assayed_on": "2029-09-26",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            organ_transport_logistics_pipeline,
            organ_transport_logistics_by_organ_kind,
            organ_transport_logistics_donor_referral_lot_costs,
        ),
        "organ_transport_consignment",
        "liver",
        (
            "organ_transport_donor_referral_lot",
            {
                "code": "ORL-17-R1",
                "hospital_name": "St Aldhelm transplant hospital",
                "case_count": 24,
                "organ_grams": 8640,
                "referral_cents": 294000,
                "referred_on": "2029-10-23",
            },
            ("assessed", "accepted"),
        ),
        (
            "organ_transport_viability_assay",
            {
                "code": "OVA-35-R1",
                "viability_bp": 9320,
                "lactate_bp": 480,
                "sample_count": 18,
                "assay_cents": 54700,
                "assayed_on": "2029-10-30",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            currency_shipment_logistics_pipeline,
            currency_shipment_logistics_by_currency_kind,
            currency_shipment_logistics_vault_lot_costs,
        ),
        "currency_shipment_consignment",
        "coins",
        (
            "currency_shipment_vault_lot",
            {
                "code": "CVL-17-R1",
                "vault_name": "Central vault north",
                "cassette_count": 180,
                "note_grams": 21600000,
                "counting_cents": 276000,
                "received_on": "2029-11-20",
            },
            ("counted", "verified"),
        ),
        (
            "currency_shipment_authenticity_assay",
            {
                "code": "CAA-35-R1",
                "authenticity_bp": 9995,
                "soiling_bp": 85,
                "sample_count": 64,
                "assay_cents": 43800,
                "assayed_on": "2029-11-27",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            bullion_logistics_pipeline,
            bullion_logistics_by_metal_kind,
            bullion_logistics_refinery_lot_costs,
        ),
        "bullion_consignment",
        "silver",
        (
            "bullion_refinery_lot",
            {
                "code": "BRL-17-R1",
                "refinery_name": "Meridian refinery",
                "crate_count": 96,
                "bar_grams": 2500000,
                "refining_cents": 521000,
                "received_on": "2029-12-22",
            },
            ("weighed", "accepted"),
        ),
        (
            "bullion_fineness_assay",
            {
                "code": "BFA-35-R1",
                "fineness_bp": 9990,
                "impurity_bp": 10,
                "sample_count": 36,
                "assay_cents": 72900,
                "assayed_on": "2029-12-29",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            gemstone_logistics_pipeline,
            gemstone_logistics_by_stone_kind,
            gemstone_logistics_mine_lot_costs,
        ),
        "gemstone_consignment",
        "ruby",
        (
            "gemstone_mine_lot",
            {
                "code": "GML-17-R1",
                "mine_name": "Kestrel gem mine",
                "parcel_count": 140,
                "rough_grams": 184000,
                "sorting_cents": 309000,
                "received_on": "2030-01-19",
            },
            ("sorted", "accepted"),
        ),
        (
            "gemstone_grading_assay",
            {
                "code": "GGA-35-R1",
                "clarity_bp": 9180,
                "colour_bp": 9460,
                "sample_count": 48,
                "assay_cents": 66400,
                "assayed_on": "2030-01-26",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            watch_jewellery_logistics_pipeline,
            watch_jewellery_logistics_by_piece_kind,
            watch_jewellery_logistics_atelier_lot_costs,
        ),
        "watch_jewellery_consignment",
        "necklace",
        (
            "watch_jewellery_atelier_lot",
            {
                "code": "WAL-17-R1",
                "atelier_name": "Atelier Marchand",
                "box_count": 220,
                "piece_grams": 39600,
                "inspection_cents": 238000,
                "received_on": "2030-02-16",
            },
            ("inspected", "accepted"),
        ),
        (
            "watch_jewellery_authenticity_assay",
            {
                "code": "WAA-35-R1",
                "authenticity_bp": 9940,
                "hallmark_bp": 9780,
                "sample_count": 30,
                "assay_cents": 58100,
                "assayed_on": "2030-02-23",
            },
        ),
        "assay_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, SECURE_CARGO_ROWS, case)
