"""Depth service outcomes: insurance, trade finance, emissions, pricing."""

from datetime import date

import pytest

from conftest import ACTOR, make, make_shipment
from manifestline import services_trade
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _active_policy(engine: Engine) -> dict:
    policy = make(engine, "insurance_policy", declared_cents=1_000_000, premium_cents=3_000)
    engine.transition(ACTOR, "insurance_policy", policy["id"], "active")
    return policy


def test_file_and_approve_claim(engine: Engine) -> None:
    policy = _active_policy(engine)
    claim = services_trade.file_claim(
        engine, ACTOR, policy["id"], 400_000, incident="Water damage", reported_on="2027-01-10"
    )
    assert claim["state"] == "reported"
    assert claim["reference"].startswith("CLM-")
    with pytest.raises(DomainError):
        services_trade.approve_claim(engine, ACTOR, claim["id"])
    engine.transition(ACTOR, "insurance_claim", claim["id"], "assessed")
    with pytest.raises(DomainError):
        services_trade.approve_claim(engine, ACTOR, claim["id"])
    engine.create(
        ACTOR, "claim_assessment", {"insurance_claim": claim["id"], "assessed_cents": 380_000}
    )
    approved = services_trade.approve_claim(engine, ACTOR, claim["id"])
    assert approved["state"] == "approved"


def test_claim_exceeds_declared_refused(engine: Engine) -> None:
    policy = _active_policy(engine)
    with pytest.raises(DomainError) as caught:
        services_trade.file_claim(
            engine, ACTOR, policy["id"], 2_000_000, incident="Loss", reported_on="2027-01-10"
        )
    assert caught.value.code == "state_conflict"
    with pytest.raises(DomainError):
        services_trade.file_claim(
            engine, ACTOR, policy["id"], 0, incident="Loss", reported_on="2027-01-10"
        )


def test_draw_letter_of_credit(engine: Engine) -> None:
    lc = make(engine, "letter_of_credit", expiry_on="2027-06-01")
    engine.transition(ACTOR, "letter_of_credit", lc["id"], "issued")
    drawn = services_trade.draw_letter_of_credit(engine, ACTOR, lc["id"], today=date(2027, 1, 15))
    assert drawn["state"] == "drawn"
    expired = make(engine, "letter_of_credit", expiry_on="2026-01-01")
    engine.transition(ACTOR, "letter_of_credit", expired["id"], "issued")
    with pytest.raises(DomainError):
        services_trade.draw_letter_of_credit(engine, ACTOR, expired["id"], today=date(2027, 1, 15))


def test_emissions_recording_and_totals(engine: Engine) -> None:
    shipment = make_shipment(engine)
    record = services_trade.record_emissions(
        engine, ACTOR, shipment["id"], 50_000_000, method="carrier", recorded_on="2027-01-20"
    )
    engine.transition(ACTOR, "emission_record", record["id"], "verified")
    services_trade.record_emissions(
        engine, ACTOR, shipment["id"], 10_000_000, method="default", recorded_on="2027-01-21"
    )
    totals = services_trade.shipment_emissions(engine, ACTOR, shipment["id"])
    assert totals == {
        "verified_co2_grams": 50_000_000,
        "recorded_co2_grams": 10_000_000,
        "total_co2_grams": 60_000_000,
    }
    with pytest.raises(DomainError):
        services_trade.record_emissions(
            engine, ACTOR, shipment["id"], -1, method="default", recorded_on="2027-01-21"
        )


def test_discount_and_surcharges(engine: Engine) -> None:
    account = make(engine, "client_account")
    assert (
        services_trade.apply_discount(
            engine, ACTOR, account["id"], 100_000, today=date(2027, 1, 15)
        )
        == 100_000
    )
    agreement = engine.create(
        ACTOR,
        "discount_agreement",
        {
            "client_account": account["id"],
            "discount_bp": 1000,
            "starts_on": "2027-01-01",
            "ends_on": "2027-12-31",
        },
    )
    engine.transition(ACTOR, "discount_agreement", agreement["id"], "active")
    assert (
        services_trade.apply_discount(
            engine, ACTOR, account["id"], 100_000, today=date(2027, 1, 15)
        )
        == 90_000
    )
    surcharge = make(
        engine, "surcharge", amount_cents=2_500, valid_from="2027-01-01", valid_until="2027-12-31"
    )
    engine.transition(ACTOR, "surcharge", surcharge["id"], "active")
    priced = services_trade.price_with_surcharges(engine, ACTOR, 100_000, today=date(2027, 1, 15))
    assert priced == {"base_cents": 100_000, "surcharge_cents": 2_500, "total_cents": 102_500}
