"""Outcome tests for the air_cargo catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_air_cargo import (
    air_freight_revenue,
    air_screening_posture,
    air_waybill_pipeline,
)


def test_air_waybill_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "air_waybill",
        number="157-12345675",
        origin_airport="CAI",
        destination_airport="FRA",
        pieces=40,
        chargeable_grams=850000,
        freight_cents=255000,
        issued_on="2027-03-01",
    )
    assert row["state"] == "issued"
    assert row["number"] == "157-12345675"
    assert row["origin_airport"] == "CAI"
    assert row["destination_airport"] == "FRA"
    assert row["pieces"] == 40
    assert row["chargeable_grams"] == 850000
    assert row["freight_cents"] == 255000
    assert row["issued_on"] == "2027-03-01"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "air_waybill", row["id"], "delivered")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "air_waybill",
            number="157-12345675",
            origin_airport="CAI",
            destination_airport="FRA",
            pieces=40,
            chargeable_grams=850000,
            freight_cents=255000,
            issued_on="2027-03-01",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "air_waybill", row["id"], "in_transit")
    assert moved["state"] == "in_transit"
    assert engine.get(ACTOR, "air_waybill", row["id"])["id"] == row["id"]


def test_flight_booking_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "flight_booking",
        reference="FB-21",
        flight_number="MS785",
        departs_on="2027-03-02",
        allocated_grams=900000,
        allotment_pieces=40,
        rate_cents=310,
    )
    assert row["state"] == "requested"
    assert row["reference"] == "FB-21"
    assert row["flight_number"] == "MS785"
    assert row["departs_on"] == "2027-03-02"
    assert row["allocated_grams"] == 900000
    assert row["allotment_pieces"] == 40
    assert row["rate_cents"] == 310
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "flight_booking", row["id"], "flown")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "flight_booking",
            reference="FB-21",
            flight_number="MS785",
            departs_on="2027-03-02",
            allocated_grams=900000,
            allotment_pieces=40,
            rate_cents=310,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "flight_booking", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "flight_booking", row["id"])["id"] == row["id"]


def test_uld_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "uld",
        code="AKE12345MS",
        uld_type="ake",
        station="CAI",
        tare_grams=100000,
        max_gross_grams=1588000,
        lease_cents=18000,
    )
    assert row["state"] == "available"
    assert row["code"] == "AKE12345MS"
    assert row["uld_type"] == "ake"
    assert row["station"] == "CAI"
    assert row["tare_grams"] == 100000
    assert row["max_gross_grams"] == 1588000
    assert row["lease_cents"] == 18000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "uld", row["id"], "returned")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "uld",
            code="AKE12345MS",
            uld_type="ake",
            station="CAI",
            tare_grams=100000,
            max_gross_grams=1588000,
            lease_cents=18000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "uld", row["id"], "built_up")
    assert moved["state"] == "built_up"
    assert engine.get(ACTOR, "uld", row["id"])["id"] == row["id"]


def test_air_screening_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "air_screening",
        reference="SCR-8",
        method="xray",
        screener="S. Nasser",
        screened_on="2027-03-01",
        pieces_screened=40,
        fee_cents=12000,
    )
    assert row["state"] == "pending"
    assert row["reference"] == "SCR-8"
    assert row["method"] == "xray"
    assert row["screener"] == "S. Nasser"
    assert row["screened_on"] == "2027-03-01"
    assert row["pieces_screened"] == 40
    assert row["fee_cents"] == 12000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "air_screening", row["id"], "held")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "air_screening",
            reference="SCR-8",
            method="xray",
            screener="S. Nasser",
            screened_on="2027-03-01",
            pieces_screened=40,
            fee_cents=12000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "air_screening", row["id"], "screened")
    assert moved["state"] == "screened"
    assert engine.get(ACTOR, "air_screening", row["id"])["id"] == row["id"]


def test_known_shipper_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "known_shipper",
        code="KS-EG-441",
        legal_name="Acme Exports Ltd",
        validated_on="2027-01-10",
        expires_on="2028-01-09",
        sites_count=2,
        audit_fee_cents=75000,
    )
    assert row["state"] == "applied"
    assert row["code"] == "KS-EG-441"
    assert row["legal_name"] == "Acme Exports Ltd"
    assert row["validated_on"] == "2027-01-10"
    assert row["expires_on"] == "2028-01-09"
    assert row["sites_count"] == 2
    assert row["audit_fee_cents"] == 75000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "known_shipper", row["id"], "expired")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "known_shipper",
            code="KS-EG-441",
            legal_name="Acme Exports Ltd",
            validated_on="2027-01-10",
            expires_on="2028-01-09",
            sites_count=2,
            audit_fee_cents=75000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "known_shipper", row["id"], "validated")
    assert moved["state"] == "validated"
    assert engine.get(ACTOR, "known_shipper", row["id"])["id"] == row["id"]


def test_air_capacity_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "air_capacity",
        reference="CAP-03",
        origin_airport="CAI",
        destination_airport="FRA",
        flight_on="2027-03-02",
        capacity_grams=12000000,
        booked_grams=850000,
        price_cents=295,
    )
    assert row["state"] == "open"
    assert row["reference"] == "CAP-03"
    assert row["origin_airport"] == "CAI"
    assert row["destination_airport"] == "FRA"
    assert row["flight_on"] == "2027-03-02"
    assert row["capacity_grams"] == 12000000
    assert row["booked_grams"] == 850000
    assert row["price_cents"] == 295
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "air_capacity", row["id"], "closed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "air_capacity",
            reference="CAP-03",
            origin_airport="CAI",
            destination_airport="FRA",
            flight_on="2027-03-02",
            capacity_grams=12000000,
            booked_grams=850000,
            price_cents=295,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "air_capacity", row["id"], "part_sold")
    assert moved["state"] == "part_sold"
    assert engine.get(ACTOR, "air_capacity", row["id"])["id"] == row["id"]


def test_dim_weight_check_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "dim_weight_check",
        reference="DIM-6",
        length_mm=1200,
        width_mm=1000,
        height_mm=800,
        volumetric_grams=160000,
        actual_grams=140000,
        adjustment_cents=6200,
    )
    assert row["state"] == "measured"
    assert row["reference"] == "DIM-6"
    assert row["length_mm"] == 1200
    assert row["width_mm"] == 1000
    assert row["height_mm"] == 800
    assert row["volumetric_grams"] == 160000
    assert row["actual_grams"] == 140000
    assert row["adjustment_cents"] == 6200
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "dim_weight_check", row["id"], "adjusted")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "dim_weight_check",
            reference="DIM-6",
            length_mm=1200,
            width_mm=1000,
            height_mm=800,
            volumetric_grams=160000,
            actual_grams=140000,
            adjustment_cents=6200,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "dim_weight_check", row["id"], "accepted")
    assert moved["state"] == "accepted"
    assert engine.get(ACTOR, "dim_weight_check", row["id"])["id"] == row["id"]


def test_airline_claim_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "airline_claim",
        reference="ACL-17",
        claim_type="damage",
        claimed_cents=48000,
        pieces_affected=3,
        filed_on="2027-03-09",
    )
    assert row["state"] == "filed"
    assert row["reference"] == "ACL-17"
    assert row["claim_type"] == "damage"
    assert row["claimed_cents"] == 48000
    assert row["pieces_affected"] == 3
    assert row["filed_on"] == "2027-03-09"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "airline_claim", row["id"], "rejected")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "airline_claim",
            reference="ACL-17",
            claim_type="damage",
            claimed_cents=48000,
            pieces_affected=3,
            filed_on="2027-03-09",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "airline_claim", row["id"], "under_review")
    assert moved["state"] == "under_review"
    assert engine.get(ACTOR, "airline_claim", row["id"])["id"] == row["id"]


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
