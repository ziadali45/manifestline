"""Outcome tests for the bunkering catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_bunkering import (
    bunkering_pipeline,
    bunkering_spend_by_fuel_grade,
    bunkering_survey_costs,
)

BEHAVIOUR_CASES = (
    (
        "bunker_delivery",
        "completed>confirmed",
        {
            "reference": "BD-601",
            "vessel_name": "MV Suez Trader",
            "port_name": "Port Said",
            "fuel_grade": "vlsfo",
            "quantity_tonnes": 1450,
            "total_cents": 81200000,
            "delivery_on": "2027-09-02",
        },
    ),
    (
        "bunker_quantity_survey",
        "reported>measured",
        {
            "code": "BQS-16",
            "surveyor_name": "H. Farouk",
            "measured_tonnes": 1442,
            "variance_tonnes": 8,
            "surveyed_on": "2027-09-02",
            "fee_cents": 68000,
        },
    ),
    (
        "fuel_sample_record",
        "reported>sealed",
        {
            "code": "FSR-23",
            "sample_seal": "SEAL-77120",
            "lab_name": "Marine Fuels Laboratory",
            "sulphur_bp": 480,
            "taken_on": "2027-09-02",
            "test_cents": 41500,
        },
    ),
    (
        "bunker_delivery_note",
        "archived>issued",
        {
            "code": "BDN-57",
            "supplier_name": "Canal Bunkering Co",
            "signed_by": "Chief Engineer",
            "copies_count": 4,
            "issued_on": "2027-09-02",
            "fee_cents": 12000,
        },
    ),
    (
        "fuel_quality_claim",
        "settled>investigating",
        {
            "code": "FQC-10",
            "claim_type": "short_delivery",
            "evidence_count": 6,
            "lab_reference": "LAB-2291",
            "claimed_cents": 448000,
            "filed_on": "2027-09-09",
        },
    ),
    (
        "barge_bunkering_operation",
        "completed>moored",
        {
            "code": "BBO-34",
            "bunker_barge": "Barge Canal 9",
            "pumping_hours": 7,
            "hose_count": 2,
            "started_on": "2027-09-02",
            "service_cents": 185000,
        },
    ),
    (
        "bunker_price_fixing",
        "confirmed>fixed",
        {
            "code": "BPF-45",
            "pricing_basis": "index_linked",
            "price_per_tonne_cents": 56000,
            "valid_days": 5,
            "fixed_on": "2027-08-30",
            "hedge_cents": 240000,
        },
    ),
    (
        "sludge_removal_order",
        "certified>scheduled",
        {
            "code": "SRO-19",
            "contractor_name": "Port Waste Services",
            "sludge_tonnes": 12,
            "certificate_number": "CERT-5521",
            "removed_on": "2027-09-03",
            "cost_cents": 98000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_bunkering_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_bunkering_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "bunker_delivery",
        {
            "reference": "BD-R1",
            "vessel_name": "MV Suez Trader",
            "port_name": "Port Said",
            "fuel_grade": "vlsfo",
            "total_cents": 81200000,
        },
        {
            "reference": "BD-R2",
            "vessel_name": "MV Red Trader",
            "port_name": "Suez",
            "fuel_grade": "mgo",
            "total_cents": 9600000,
        },
    )
    child = seed(
        "bunker_quantity_survey",
        bunker_delivery=pid,
        code="BQS-R1",
        surveyor_name="H. Farouk",
        variance_tonnes=8,
        fee_cents=68000,
    )
    engine.transition(ACTOR, "bunker_quantity_survey", child["id"], "measured")
    engine.transition(ACTOR, "bunker_quantity_survey", child["id"], "reported")
    engine.transition(ACTOR, "bunker_quantity_survey", child["id"], "closed")
    seed(
        "fuel_quality_claim",
        bunker_delivery=pid,
        code="FQC-R1",
        claim_type="short_delivery",
        claimed_cents=448000,
    )
    assert bunkering_pipeline(engine, ACTOR) == {
        "deliveries_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "deliveries_by_fuel_grade": {
            "vlsfo": 1,
            "mgo": 1,
        },
        "quality_claims_by_type": {
            "short_delivery": 1,
        },
    }
    assert bunkering_spend_by_fuel_grade(engine, ACTOR) == {
        "spend_cents_by_fuel_grade": {
            "vlsfo": 81200000,
        },
        "spend_total_cents": 90800000,
        "spend_known": 2,
    }
    assert bunkering_survey_costs(engine, ACTOR) == {
        "closed_survey_totals": {
            "fee_cents": 68000,
            "variance_tonnes": 8,
        },
        "quality_claim_cents_by_state": {
            "filed": 448000,
        },
    }
