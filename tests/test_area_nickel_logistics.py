"""Outcome tests for the nickel_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_nickel_logistics import (
    nickel_logistics_bundle_costs,
    nickel_logistics_by_product_form,
    nickel_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "nickel_consignment",
        "delivered>loaded",
        {
            "reference": "NIC-310",
            "product_form": "cathode",
            "purity_grade": "class_one",
            "drum_count": 96,
            "freight_cents": 1875000,
            "ship_on": "2027-10-04",
        },
    ),
    (
        "nickel_cathode_bundle",
        "shipped>weighed",
        {
            "code": "NCB-18",
            "bundle_form": "full_plate",
            "plate_count": 42,
            "bundle_weight_grams": 151200000,
            "bundle_cents": 394000,
            "packed_on": "2027-10-02",
        },
    ),
    (
        "nickel_assay_certificate",
        "retested>analysed",
        {
            "code": "NAC-27",
            "laboratory_name": "Harbour assay office",
            "nickel_content_bp": 9972,
            "cobalt_content_bp": 41,
            "sample_count": 6,
            "assay_cents": 72000,
            "sampled_on": "2027-10-01",
        },
    ),
    (
        "nickel_drum_pack",
        "delivered>packed",
        {
            "code": "NDP-33",
            "drum_kind": "steel_open_head",
            "drum_count": 96,
            "pack_weight_grams": 24000000,
            "moisture_barrier": True,
            "packing_cents": 141000,
            "packed_on": "2027-10-03",
        },
    ),
    (
        "nickel_ferronickel_lot",
        "rejected>cooled",
        {
            "code": "NFL-44",
            "furnace_name": "Kestrel smelter line two",
            "lot_weight_grams": 880000000,
            "nickel_grade_bp": 2840,
            "ingot_count": 220,
            "lot_cents": 512000,
            "cast_on": "2027-09-28",
        },
    ),
    (
        "nickel_bonded_warehouse_receipt",
        "damaged>received",
        {
            "code": "NBW-52",
            "warehouse_name": "Exchange metals shed",
            "pallet_count": 30,
            "stored_weight_grams": 151200000,
            "warrant_issued": True,
            "storage_cents": 98000,
            "received_on": "2027-10-05",
        },
    ),
    (
        "nickel_price_fixation",
        "confirmed>fixed",
        {
            "code": "NPF-61",
            "exchange": "lme",
            "quotational_period": "monthly_average",
            "contract_count": 18,
            "fixation_cents": 84000,
            "fixed_on": "2027-09-30",
        },
    ),
    (
        "nickel_security_escort",
        "handed_over>escorted",
        {
            "code": "NSE-70",
            "escort_firm": "Meridian secure transit",
            "guard_count": 4,
            "route_km": 612,
            "sealed_load": True,
            "escort_cents": 265000,
            "escorted_on": "2027-10-04",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_nickel_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_nickel_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "nickel_consignment",
        {
            "reference": "NIC-310-R1",
            "product_form": "cathode",
            "purity_grade": "class_one",
            "freight_cents": 1875000,
        },
        {
            "reference": "NIC-310-R2",
            "product_form": "briquette",
            "purity_grade": "class_one",
            "freight_cents": 920000,
        },
    )
    child = seed(
        "nickel_cathode_bundle",
        nickel_consignment=pid,
        code="NCB-18-R1",
        bundle_form="full_plate",
        plate_count=42,
        bundle_cents=394000,
    )
    engine.transition(ACTOR, "nickel_cathode_bundle", child["id"], "weighed")
    engine.transition(ACTOR, "nickel_cathode_bundle", child["id"], "shipped")
    seed(
        "nickel_assay_certificate",
        nickel_consignment=pid,
        code="NAC-27-R1",
        assay_cents=72000,
    )
    assert nickel_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "nickel_cathode_bundle_by_bundle_form": {"full_plate": 1},
        "nickel_assay_certificate_by_state": {"sampled": 1},
    }
    assert nickel_logistics_by_product_form(engine, ACTOR) == {
        "freight_cents_by_product_form": {"cathode": 1875000},
        "freight_total_cents": 2795000,
        "freight_known": 2,
    }
    assert nickel_logistics_bundle_costs(engine, ACTOR) == {
        "shipped_nickel_cathode_bundle_totals": {
            "bundle_cents": 394000,
            "plate_count": 42,
        },
        "assay_cents_by_state": {"sampled": 72000},
    }
