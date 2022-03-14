"""Outcome tests for the air_cargo catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_air_cargo import (
    air_freight_revenue,
    air_screening_posture,
    air_waybill_pipeline,
)


def test_air_waybill_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "air_waybill",
        {
            "number": "157-12345675",
            "origin_airport": "CAI",
            "destination_airport": "FRA",
            "pieces": 40,
            "chargeable_grams": 850000,
            "freight_cents": 255000,
            "issued_on": "2027-03-01",
        },
        invalid="delivered",
        valid="in_transit",
        duplicate=True,
    )


def test_flight_booking_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "flight_booking",
        {
            "reference": "FB-21",
            "flight_number": "MS785",
            "departs_on": "2027-03-02",
            "allocated_grams": 900000,
            "allotment_pieces": 40,
            "rate_cents": 310,
        },
        invalid="flown",
        valid="confirmed",
        duplicate=True,
    )


def test_uld_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "uld",
        {
            "code": "AKE12345MS",
            "uld_type": "ake",
            "station": "CAI",
            "tare_grams": 100000,
            "max_gross_grams": 1588000,
            "lease_cents": 18000,
        },
        invalid="returned",
        valid="built_up",
        duplicate=True,
    )


def test_air_screening_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "air_screening",
        {
            "reference": "SCR-8",
            "method": "xray",
            "screener": "S. Nasser",
            "screened_on": "2027-03-01",
            "pieces_screened": 40,
            "fee_cents": 12000,
        },
        invalid="held",
        valid="screened",
        duplicate=True,
    )


def test_known_shipper_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "known_shipper",
        {
            "code": "KS-EG-441",
            "legal_name": "Acme Exports Ltd",
            "validated_on": "2027-01-10",
            "expires_on": "2028-01-09",
            "sites_count": 2,
            "audit_fee_cents": 75000,
        },
        invalid="expired",
        valid="validated",
        duplicate=True,
    )


def test_air_capacity_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "air_capacity",
        {
            "reference": "CAP-03",
            "origin_airport": "CAI",
            "destination_airport": "FRA",
            "flight_on": "2027-03-02",
            "capacity_grams": 12000000,
            "booked_grams": 850000,
            "price_cents": 295,
        },
        invalid="closed",
        valid="part_sold",
        duplicate=True,
    )


def test_dim_weight_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dim_weight_check",
        {
            "reference": "DIM-6",
            "length_mm": 1200,
            "width_mm": 1000,
            "height_mm": 800,
            "volumetric_grams": 160000,
            "actual_grams": 140000,
            "adjustment_cents": 6200,
        },
        invalid="adjusted",
        valid="accepted",
        duplicate=True,
    )


def test_airline_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "airline_claim",
        {
            "reference": "ACL-17",
            "claim_type": "damage",
            "claimed_cents": 48000,
            "pieces_affected": 3,
            "filed_on": "2027-03-09",
        },
        invalid="rejected",
        valid="under_review",
        duplicate=True,
    )


def test_air_cargo_reports_exact(engine: Engine) -> None:
    waybill = make(
        engine,
        "air_waybill",
        number="157-99999995",
        origin_airport="CAI",
        destination_airport="FRA",
        pieces=40,
        freight_cents=255000,
    )
    cancelled = make(
        engine,
        "air_waybill",
        number="157-88888886",
        origin_airport="ALY",
        destination_airport="LHR",
        pieces=5,
        freight_cents=30000,
    )
    engine.transition(ACTOR, "air_waybill", cancelled["id"], "cancelled")
    screening = make(
        engine,
        "air_screening",
        air_waybill=waybill["id"],
        reference="SCR-R1",
        method="xray",
        pieces_screened=40,
        fee_cents=12000,
    )
    engine.transition(ACTOR, "air_screening", screening["id"], "screened")
    engine.transition(ACTOR, "air_screening", screening["id"], "cleared")
    make(
        engine,
        "airline_claim",
        air_waybill=waybill["id"],
        reference="ACL-R1",
        claim_type="damage",
        claimed_cents=48000,
    )
    assert air_waybill_pipeline(engine, ACTOR) == {
        "by_state": {"issued": 1, "cancelled": 1},
        "by_origin": {"CAI": 1, "ALY": 1},
        "screening_by_state": {"cleared": 1},
    }
    assert air_freight_revenue(engine, ACTOR) == {
        "freight_cents_by_origin": {"CAI": 255000},
        "freight_total_cents": 285000,
        "freight_known": 2,
    }
    assert air_screening_posture(engine, ACTOR) == {
        "by_method": {"xray": 1},
        "cleared_totals": {"fee_cents": 12000, "pieces_screened": 40},
        "claims_cents_by_type": {"damage": 48000},
    }
