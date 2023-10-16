"""Marine checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import checks_marine
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def _details(engine: Engine, name: str) -> list[str]:
    findings = checks_marine.REGISTRY[name](engine, ACTOR, TODAY)
    return [finding["detail"] for finding in findings]


def test_barge_survey_failed_and_lock_overdue(engine: Engine, seed) -> None:
    survey = seed("barge_hold_survey", code="BHS-9")
    _move(engine, "barge_hold_survey", survey, "failed")
    findings = checks_marine.REGISTRY["barge-hold-surveys-failed"](engine, ACTOR, TODAY)
    assert findings == [
        {
            "check": "barge-hold-surveys-failed",
            "entity": "barge_hold_survey",
            "id": survey["id"],
            "detail": "barge hold survey BHS-9 failed",
        }
    ]
    seed("lock_transit", code="LT-9", scheduled_on="2027-05-01")
    queued = seed("lock_transit", code="LT-10", scheduled_on="2027-05-20")
    _move(engine, "lock_transit", queued, "queued")
    future = seed("lock_transit", code="LT-11", scheduled_on="2027-07-01")
    assert future["state"] == "booked"
    assert _details(engine, "lock-transits-overdue") == [
        "lock transit LT-9 still booked since 2027-05-01",
        "lock transit LT-10 still queued since 2027-05-20",
    ]


def test_manifest_rejected_and_cabotage_expired(engine: Engine, seed) -> None:
    manifest = seed("short_sea_manifest", code="SM-9", manifest_type="transit")
    _move(engine, "short_sea_manifest", manifest, "filed", "rejected")
    assert _details(engine, "short-sea-manifests-rejected") == ["short sea manifest SM-9 rejected"]
    permit = seed(
        "cabotage_permit",
        code="CP-9",
        permit_type="coastal",
        valid_from="2027-01-01",
        valid_to="2027-03-31",
    )
    _move(engine, "cabotage_permit", permit, "under_review", "granted")
    current = seed(
        "cabotage_permit",
        code="CP-10",
        permit_type="feeder",
        valid_from="2027-05-01",
        valid_to="2027-12-31",
    )
    _move(engine, "cabotage_permit", current, "under_review", "granted")
    assert _details(engine, "cabotage-permits-expired") == [
        "cabotage permit CP-9 expired 2027-03-31"
    ]


def test_deck_no_show_and_trailer_stored(engine: Engine, seed) -> None:
    booking = seed("vehicle_deck_booking", code="VD-9", vehicle_type="bus")
    _move(engine, "vehicle_deck_booking", booking, "no_show")
    assert _details(engine, "ferry-deck-no-shows") == ["vehicle deck booking VD-9 no show"]
    trailer = seed("unaccompanied_trailer", code="UT-9", dropped_on="2027-04-10")
    _move(engine, "unaccompanied_trailer", trailer, "stored")
    loaded = seed("unaccompanied_trailer", code="UT-10", dropped_on="2027-04-12")
    _move(engine, "unaccompanied_trailer", loaded, "stored", "loaded")
    assert _details(engine, "unaccompanied-trailers-stored") == [
        "unaccompanied trailer UT-9 stored since 2027-04-10"
    ]


def test_unit_check_failed_and_capacity_held(engine: Engine, seed) -> None:
    check = seed("intermodal_unit_check", code="UC-9", check_type="weight")
    _move(engine, "intermodal_unit_check", check, "failed")
    assert _details(engine, "intermodal-unit-checks-failed") == [
        "intermodal unit check UC-9 failed"
    ]
    seed("intermodal_capacity_reservation", code="IC-9", reserved_on="2027-05-15")
    confirmed = seed("intermodal_capacity_reservation", code="IC-10", reserved_on="2027-05-16")
    _move(engine, "intermodal_capacity_reservation", confirmed, "confirmed")
    assert _details(engine, "intermodal-capacity-held") == [
        "intermodal capacity IC-9 held since 2027-05-15"
    ]


def test_disbursement_queried_and_appointment_expired(engine: Engine, seed) -> None:
    account = seed("disbursement_account", code="DA-9", currency_code="EUR")
    _move(engine, "disbursement_account", account, "submitted", "queried")
    assert _details(engine, "disbursement-accounts-queried") == [
        "disbursement account DA-9 queried"
    ]
    _move(engine, "disbursement_account", account, "submitted", "approved")
    assert _details(engine, "disbursement-accounts-queried") == []
    appointment = seed(
        "agency_appointment",
        code="AA-9",
        scope="protecting",
        appointed_on="2026-03-01",
        expires_on="2027-02-28",
    )
    _move(engine, "agency_appointment", appointment, "accepted", "active")
    assert _details(engine, "agency-appointments-expired") == [
        "agency appointment AA-9 expired 2027-02-28"
    ]


def test_fuel_claims_open_and_security_expired(engine: Engine, seed) -> None:
    seed("fuel_quality_claim", code="FQ-9", claim_type="short_delivery")
    investigating = seed("fuel_quality_claim", code="FQ-10", claim_type="density")
    _move(engine, "fuel_quality_claim", investigating, "investigating")
    settled = seed("fuel_quality_claim", code="FQ-11", claim_type="off_spec")
    _move(engine, "fuel_quality_claim", settled, "investigating", "accepted", "settled")
    assert _details(engine, "fuel-quality-claims-open") == [
        "fuel quality claim FQ-9 still filed",
        "fuel quality claim FQ-10 still investigating",
    ]
    security = seed(
        "salvage_security",
        reference="SEC-9",
        security_kind="club_letter",
        amount_cents=750000,
        expires_on="2027-01-31",
    )
    _move(engine, "salvage_security", security, "posted", "verified")
    current = seed(
        "salvage_security",
        reference="SEC-10",
        security_kind="cash_deposit",
        amount_cents=250000,
        expires_on="2027-12-31",
    )
    _move(engine, "salvage_security", current, "posted")
    assert _details(engine, "salvage-security-expired") == [
        "salvage security SEC-9 expired 2027-01-31"
    ]
