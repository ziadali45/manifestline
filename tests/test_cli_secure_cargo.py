"""End-to-end CLI scenarios for the secure cargo areas: vaccine, blood
product, organ transport, currency shipment, bullion, gemstone, and
watch and jewellery logistics.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "secure-cargo.db")


def test_vaccine_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "vaccine_consignment",
        "reference=VAC-704|vaccine_kind=mrna|pack_kind=ultracold_box|"
        "shipper_count=480|freight_cents=21840.00|ship_on=2029-09-19",
    )
    assert parent["id"] == "vaccine_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_184_000)
    ref = "vaccine_consignment=vaccine_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "vaccine_batch_lot",
        ref + "code=VBL-17|facility_name=North ultracold facility|shipper_count=480|"
        "vial_grams=38400000|batch_cents=4120.00|received_on=2029-08-21",
    )
    assay = _seed(
        db,
        capsys,
        "vaccine_potency_assay",
        ref + "code=VPA-35|potency_bp=9640|purity_bp=9910|"
        "sample_count=42|assay_cents=685.00|assayed_on=2029-08-28",
    )
    _move(db, capsys, "vaccine_consignment", parent["id"], "packed")
    _move(db, capsys, "vaccine_batch_lot", lot["id"], "quarantined", "released")
    _move(db, capsys, "vaccine_potency_assay", assay["id"], "incubated", "passed")
    assert _get(db, capsys, "vaccine_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "vaccine-logistics-batch-lot-costs": {
                "released_vaccine_batch_lot_totals": {"batch_cents": 412000, "shipper_count": 480},
                "assay_cents_by_state": {"passed": 68500},
            },
        },
    )
    assert _analytics(db, capsys, "vaccine-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_vaccine_kind": {"mrna": 1},
        "shipper_count": 480,
        "freight_cents": 2184000,
        "vaccine_potency_assay_by_state": {"passed": 1},
        "vaccine_potency_assay_pass_bp": 10000,
        "released_vial_grams": 38400000,
        "released_vial_grams_by_facility_name": {"North ultracold facility": 38400000},
        "vaccine_export_certificate_by_certificate_kind": {},
    }


def test_blood_product_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "blood_product_consignment",
        "reference=BLD-714|component_kind=red_cells|pack_kind=validated_shipper|"
        "cooler_count=360|freight_cents=14760.00|ship_on=2029-10-21",
    )
    assert parent["id"] == "blood_product_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_476_000)
    ref = "blood_product_consignment=blood_product_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "blood_product_donation_lot",
        ref + "code=BDL-17|centre_name=Harbour blood centre|cooler_count=360|"
        "unit_grams=97200000|collection_cents=3580.00|collected_on=2029-09-18",
    )
    assay = _seed(
        db,
        capsys,
        "blood_product_compatibility_assay",
        ref + "code=BCA-35|match_bp=9980|antibody_bp=120|"
        "sample_count=40|assay_cents=612.00|assayed_on=2029-09-26",
    )
    _move(db, capsys, "blood_product_consignment", parent["id"], "packed")
    _move(db, capsys, "blood_product_donation_lot", lot["id"], "screened", "cleared")
    _move(db, capsys, "blood_product_compatibility_assay", assay["id"], "crossmatched", "passed")
    assert _get(db, capsys, "blood_product_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "blood-product-logistics-donation-lot-costs": {
                "cleared_blood_product_donation_lot_totals": {
                    "collection_cents": 358000,
                    "cooler_count": 360,
                },
                "assay_cents_by_state": {"passed": 61200},
            },
        },
    )
    assert _analytics(db, capsys, "blood-product-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_component_kind": {"red_cells": 1},
        "cooler_count": 360,
        "freight_cents": 1476000,
        "blood_product_compatibility_assay_by_state": {"passed": 1},
        "blood_product_compatibility_assay_pass_bp": 10000,
        "cleared_unit_grams": 97200000,
        "cleared_unit_grams_by_centre_name": {"Harbour blood centre": 97200000},
        "blood_product_transfusion_certificate_by_certificate_kind": {},
    }


def test_organ_transport_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "organ_transport_consignment",
        "reference=ORG-724|organ_kind=kidney|pack_kind=perfusion_device|"
        "case_count=24|freight_cents=9860.00|ship_on=2029-11-18",
    )
    assert parent["id"] == "organ_transport_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("allocated", 986_000)
    ref = "organ_transport_consignment=organ_transport_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "organ_transport_donor_referral_lot",
        ref + "code=ORL-17|hospital_name=St Aldhelm transplant hospital|case_count=24|"
        "organ_grams=8640|referral_cents=2940.00|referred_on=2029-10-23",
    )
    assay = _seed(
        db,
        capsys,
        "organ_transport_viability_assay",
        ref + "code=OVA-35|viability_bp=9320|lactate_bp=480|"
        "sample_count=18|assay_cents=547.00|assayed_on=2029-10-30",
    )
    _move(db, capsys, "organ_transport_consignment", parent["id"], "packed")
    _move(db, capsys, "organ_transport_donor_referral_lot", lot["id"], "assessed", "accepted")
    _move(db, capsys, "organ_transport_viability_assay", assay["id"], "analysed", "passed")
    assert _get(db, capsys, "organ_transport_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "organ-transport-logistics-donor-referral-lot-costs": {
                "accepted_organ_transport_donor_referral_lot_totals": {
                    "referral_cents": 294000,
                    "case_count": 24,
                },
                "assay_cents_by_state": {"passed": 54700},
            },
        },
    )
    assert _analytics(db, capsys, "organ-transport-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_organ_kind": {"kidney": 1},
        "case_count": 24,
        "freight_cents": 986000,
        "organ_transport_viability_assay_by_state": {"passed": 1},
        "organ_transport_viability_assay_pass_bp": 10000,
        "accepted_organ_grams": 8640,
        "accepted_organ_grams_by_hospital_name": {"St Aldhelm transplant hospital": 8640},
        "organ_transport_transplant_certificate_by_certificate_kind": {},
    }


def test_currency_shipment_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "currency_shipment_consignment",
        "reference=CUR-734|currency_kind=banknotes|pack_kind=sealed_cassette|"
        "cassette_count=180|freight_cents=16920.00|ship_on=2029-12-16",
    )
    assert parent["id"] == "currency_shipment_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_692_000)
    ref = "currency_shipment_consignment=currency_shipment_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "currency_shipment_vault_lot",
        ref + "code=CVL-17|vault_name=Central vault north|cassette_count=180|"
        "note_grams=21600000|counting_cents=2760.00|received_on=2029-11-20",
    )
    assay = _seed(
        db,
        capsys,
        "currency_shipment_authenticity_assay",
        ref + "code=CAA-35|authenticity_bp=9995|soiling_bp=85|"
        "sample_count=64|assay_cents=438.00|assayed_on=2029-11-27",
    )
    _move(db, capsys, "currency_shipment_consignment", parent["id"], "counted")
    _move(db, capsys, "currency_shipment_vault_lot", lot["id"], "counted", "verified")
    _move(db, capsys, "currency_shipment_authenticity_assay", assay["id"], "scanned", "passed")
    assert _get(db, capsys, "currency_shipment_consignment", parent["id"])["state"] == "counted"
    _reports(
        db,
        capsys,
        {
            "currency-shipment-logistics-vault-lot-costs": {
                "verified_currency_shipment_vault_lot_totals": {
                    "counting_cents": 276000,
                    "cassette_count": 180,
                },
                "assay_cents_by_state": {"passed": 43800},
            },
        },
    )
    assert _analytics(db, capsys, "currency-shipment-logistics-health") == {
        "consignments_by_state": {"counted": 1},
        "consignments_by_currency_kind": {"banknotes": 1},
        "cassette_count": 180,
        "freight_cents": 1692000,
        "currency_shipment_authenticity_assay_by_state": {"passed": 1},
        "currency_shipment_authenticity_assay_pass_bp": 10000,
        "verified_note_grams": 21600000,
        "verified_note_grams_by_vault_name": {"Central vault north": 21600000},
        "currency_shipment_central_bank_certificate_by_certificate_kind": {},
    }


def test_bullion_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "bullion_consignment",
        "reference=BUL-744|metal_kind=gold|pack_kind=sealed_crate|"
        "crate_count=96|freight_cents=28560.00|ship_on=2030-01-20",
    )
    assert parent["id"] == "bullion_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_856_000)
    ref = "bullion_consignment=bullion_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "bullion_refinery_lot",
        ref + "code=BRL-17|refinery_name=Meridian refinery|crate_count=96|"
        "bar_grams=2500000|refining_cents=5210.00|received_on=2029-12-22",
    )
    assay = _seed(
        db,
        capsys,
        "bullion_fineness_assay",
        ref + "code=BFA-35|fineness_bp=9990|impurity_bp=10|"
        "sample_count=36|assay_cents=729.00|assayed_on=2029-12-29",
    )
    _move(db, capsys, "bullion_consignment", parent["id"], "assayed")
    _move(db, capsys, "bullion_refinery_lot", lot["id"], "weighed", "accepted")
    _move(db, capsys, "bullion_fineness_assay", assay["id"], "drilled", "passed")
    assert _get(db, capsys, "bullion_consignment", parent["id"])["state"] == "assayed"
    _reports(
        db,
        capsys,
        {
            "bullion-logistics-refinery-lot-costs": {
                "accepted_bullion_refinery_lot_totals": {
                    "refining_cents": 521000,
                    "crate_count": 96,
                },
                "assay_cents_by_state": {"passed": 72900},
            },
        },
    )
    assert _analytics(db, capsys, "bullion-logistics-health") == {
        "consignments_by_state": {"assayed": 1},
        "consignments_by_metal_kind": {"gold": 1},
        "crate_count": 96,
        "freight_cents": 2856000,
        "bullion_fineness_assay_by_state": {"passed": 1},
        "bullion_fineness_assay_pass_bp": 10000,
        "accepted_bar_grams": 2500000,
        "accepted_bar_grams_by_refinery_name": {"Meridian refinery": 2500000},
        "bullion_vault_certificate_by_certificate_kind": {},
    }


def test_gemstone_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "gemstone_consignment",
        "reference=GEM-754|stone_kind=diamond|pack_kind=sealed_parcel|"
        "parcel_count=140|freight_cents=19380.00|ship_on=2030-02-17",
    )
    assert parent["id"] == "gemstone_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_938_000)
    ref = "gemstone_consignment=gemstone_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "gemstone_mine_lot",
        ref + "code=GML-17|mine_name=Kestrel gem mine|parcel_count=140|"
        "rough_grams=184000|sorting_cents=3090.00|received_on=2030-01-19",
    )
    assay = _seed(
        db,
        capsys,
        "gemstone_grading_assay",
        ref + "code=GGA-35|clarity_bp=9180|colour_bp=9460|"
        "sample_count=48|assay_cents=664.00|assayed_on=2030-01-26",
    )
    _move(db, capsys, "gemstone_consignment", parent["id"], "sorted")
    _move(db, capsys, "gemstone_mine_lot", lot["id"], "sorted", "accepted")
    _move(db, capsys, "gemstone_grading_assay", assay["id"], "examined", "passed")
    assert _get(db, capsys, "gemstone_consignment", parent["id"])["state"] == "sorted"
    _reports(
        db,
        capsys,
        {
            "gemstone-logistics-mine-lot-costs": {
                "accepted_gemstone_mine_lot_totals": {"sorting_cents": 309000, "parcel_count": 140},
                "assay_cents_by_state": {"passed": 66400},
            },
        },
    )
    assert _analytics(db, capsys, "gemstone-logistics-health") == {
        "consignments_by_state": {"sorted": 1},
        "consignments_by_stone_kind": {"diamond": 1},
        "parcel_count": 140,
        "freight_cents": 1938000,
        "gemstone_grading_assay_by_state": {"passed": 1},
        "gemstone_grading_assay_pass_bp": 10000,
        "accepted_rough_grams": 184000,
        "accepted_rough_grams_by_mine_name": {"Kestrel gem mine": 184000},
        "gemstone_export_certificate_by_certificate_kind": {},
    }


def test_watch_jewellery_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "watch_jewellery_consignment",
        "reference=WAT-764|piece_kind=wristwatch|pack_kind=presentation_box|"
        "box_count=220|freight_cents=12540.00|ship_on=2030-03-16",
    )
    assert parent["id"] == "watch_jewellery_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_254_000)
    ref = "watch_jewellery_consignment=watch_jewellery_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "watch_jewellery_atelier_lot",
        ref + "code=WAL-17|atelier_name=Atelier Marchand|box_count=220|"
        "piece_grams=39600|inspection_cents=2380.00|received_on=2030-02-16",
    )
    assay = _seed(
        db,
        capsys,
        "watch_jewellery_authenticity_assay",
        ref + "code=WAA-35|authenticity_bp=9940|hallmark_bp=9780|"
        "sample_count=30|assay_cents=581.00|assayed_on=2030-02-23",
    )
    _move(db, capsys, "watch_jewellery_consignment", parent["id"], "inspected")
    _move(db, capsys, "watch_jewellery_atelier_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "watch_jewellery_authenticity_assay", assay["id"], "examined", "passed")
    assert _get(db, capsys, "watch_jewellery_consignment", parent["id"])["state"] == "inspected"
    _reports(
        db,
        capsys,
        {
            "watch-jewellery-logistics-atelier-lot-costs": {
                "accepted_watch_jewellery_atelier_lot_totals": {
                    "inspection_cents": 238000,
                    "box_count": 220,
                },
                "assay_cents_by_state": {"passed": 58100},
            },
        },
    )
    assert _analytics(db, capsys, "watch-jewellery-logistics-health") == {
        "consignments_by_state": {"inspected": 1},
        "consignments_by_piece_kind": {"wristwatch": 1},
        "box_count": 220,
        "freight_cents": 1254000,
        "watch_jewellery_authenticity_assay_by_state": {"passed": 1},
        "watch_jewellery_authenticity_assay_pass_bp": 10000,
        "accepted_piece_grams": 39600,
        "accepted_piece_grams_by_atelier_name": {"Atelier Marchand": 39600},
        "watch_jewellery_valuation_certificate_by_certificate_kind": {},
    }
