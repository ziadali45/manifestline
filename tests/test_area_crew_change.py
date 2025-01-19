"""Outcome tests for the crew_change catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_crew_change import (
    crew_change_agency_by_port,
    crew_change_pipeline,
    crew_change_travel_costs,
)

BEHAVIOUR_CASES = (
    (
        "crew_change_request",
        "completed>approved",
        {
            "reference": "CCR-500",
            "vessel_name": "MV Nile Star",
            "port_name": "Port Said",
            "joining_count": 7,
            "leaving_count": 7,
            "agency_cents": 184000,
            "change_on": "2027-08-14",
        },
    ),
    (
        "crew_visa_application",
        "granted>submitted",
        {
            "code": "CVA-33",
            "seafarer_name": "J. Santos",
            "nationality": "PH",
            "visa_type": "transit",
            "visa_cents": 14500,
            "submitted_on": "2027-08-02",
        },
    ),
    (
        "crew_travel_order",
        "travelled>ticketed",
        {
            "code": "CTO-48",
            "mode": "flight",
            "passenger_count": 7,
            "fare_cents": 392000,
            "travel_on": "2027-08-13",
        },
    ),
    (
        "crew_medical_certificate",
        "fit>examined",
        {
            "code": "CMC-21",
            "seafarer_name": "A. Rahman",
            "clinic_name": "Harbour Clinic",
            "exam_cents": 9800,
            "examined_on": "2027-08-04",
            "expires_on": "2029-08-03",
        },
    ),
    (
        "crew_sign_on_record",
        "inducted>arrived",
        {
            "code": "CSO-77",
            "seafarer_name": "M. Okafor",
            "rank_name": "second engineer",
            "advance_cents": 60000,
            "signed_on": "2027-08-14",
        },
    ),
    (
        "crew_sign_off_record",
        "repatriated>cleared",
        {
            "code": "CSF-78",
            "seafarer_name": "P. Novak",
            "rank_name": "chief officer",
            "balance_cents": 845000,
            "signed_off_on": "2027-08-14",
        },
    ),
    (
        "crew_handover_note",
        "acknowledged>briefed",
        {
            "code": "CHN-12",
            "department": "engine",
            "open_item_count": 11,
            "briefing_minutes": 150,
            "handover_cents": 0,
            "briefed_on": "2027-08-15",
        },
    ),
    (
        "crew_repatriation_case",
        "closed>arranged",
        {
            "code": "CRC-9",
            "reason": "medical",
            "ticket_cents": 118500,
            "hotel_nights": 2,
            "opened_on": "2027-08-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_crew_change_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_crew_change_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "crew_change_request",
        {
            "reference": "CCR-R1",
            "vessel_name": "MV Nile Star",
            "port_name": "Port Said",
            "agency_cents": 184000,
        },
        {
            "reference": "CCR-R2",
            "vessel_name": "MV Delta Wave",
            "port_name": "Alexandria",
            "agency_cents": 121000,
        },
    )
    child = seed(
        "crew_travel_order",
        crew_change_request=pid,
        code="CTO-R1",
        mode="flight",
        passenger_count=7,
        fare_cents=392000,
    )
    engine.transition(ACTOR, "crew_travel_order", child["id"], "ticketed")
    engine.transition(ACTOR, "crew_travel_order", child["id"], "travelled")
    seed(
        "crew_visa_application",
        crew_change_request=pid,
        code="CVA-R1",
        seafarer_name="J. Santos",
        nationality="PH",
        visa_type="transit",
        visa_cents=14500,
    )
    assert crew_change_pipeline(engine, ACTOR) == {
        "requests_by_state": {"requested": 1, "cancelled": 1},
        "travel_orders_by_mode": {"flight": 1},
        "visa_applications_by_state": {"prepared": 1},
    }
    assert crew_change_agency_by_port(engine, ACTOR) == {
        "agency_cents_by_port": {"Port Said": 184000},
        "agency_total_cents": 305000,
        "agency_known": 2,
    }
    assert crew_change_travel_costs(engine, ACTOR) == {
        "travelled_order_totals": {"fare_cents": 392000, "passenger_count": 7},
        "visa_cents_by_state": {"prepared": 14500},
    }
