"""Outcome tests for the pilotage catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_pilotage import (
    pilotage_costs,
    pilotage_fees_by_port,
    pilotage_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "pilotage_assignment",
        "disembarked>confirmed",
        {
            "reference": "PIL-701",
            "vessel_name": "MV Damietta Queen",
            "pilot_name": "Capt. S. Farouk",
            "port_name": "Damietta",
            "draught_mm": 14200,
            "pilotage_cents": 5240000,
            "pilot_on": "2027-06-15",
        },
    ),
    (
        "pilot_boarding",
        "boarded>launched",
        {
            "code": "PB-33",
            "launch_name": "Pilot Launch 4",
            "boarding_minutes": 27,
            "boarding_on": "2027-06-15",
            "launch_cents": 420000,
        },
    ),
    (
        "pilot_exemption_certificate",
        "expired>examined",
        {
            "reference": "PEC-9",
            "master_name": "Capt. E. Novak",
            "exam_score_bp": 8800,
            "granted_on": "2027-06-20",
            "fee_cents": 150000,
        },
    ),
    (
        "pilotage_delay",
        "accepted>investigating",
        {
            "reference": "PDL-6",
            "delay_minutes": 53,
            "cause": "fog",
            "reported_on": "2027-06-15",
            "charge_cents": 610000,
        },
    ),
    (
        "vessel_traffic_clearance",
        "expired>cleared",
        {
            "code": "VTC-52",
            "channel": "Damietta approach channel",
            "clearance_minutes": 18,
            "cleared_on": "2027-06-15",
            "fee_cents": 95000,
        },
    ),
    (
        "pilot_roster_shift",
        "rested>on_call",
        {
            "code": "PRS-14",
            "pilot_name": "Capt. S. Farouk",
            "shift_hours": 12,
            "shift_on": "2027-06-15",
            "allowance_cents": 380000,
        },
    ),
    (
        "pilotage_tariff_line",
        "superseded>published",
        {
            "reference": "PTL-2027-A",
            "vessel_class": "bulk carrier over 40000 gt",
            "rate_cents": 5240000,
            "effective_on": "2027-01-01",
            "gross_tonnage_count": 42800,
        },
    ),
    (
        "pilot_incident_report",
        "closed>reviewing",
        {
            "reference": "PIR-3",
            "incident_kind": "near_miss",
            "filed_on": "2027-06-16",
            "damage_cents": 0,
            "witness_count": 4,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_pilotage_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_pilotage_reports_exact(engine: Engine, seed) -> None:
    assignment = seed(
        "pilotage_assignment",
        reference="PIL-R1",
        vessel_name="MV Damietta Queen",
        pilot_name="Capt. S. Farouk",
        port_name="Damietta",
        pilotage_cents=5240000,
    )
    cancelled = seed(
        "pilotage_assignment",
        reference="PIL-R2",
        vessel_name="MV Mansoura",
        pilot_name="Capt. H. Azab",
        port_name="Port Said",
        pilotage_cents=3900000,
    )
    engine.transition(ACTOR, "pilotage_assignment", cancelled["id"], "cancelled")
    boarding = seed(
        "pilot_boarding",
        pilotage_assignment=assignment["id"],
        code="PB-R1",
        launch_name="Pilot Launch 4",
        boarding_minutes=27,
        launch_cents=420000,
    )
    engine.transition(ACTOR, "pilot_boarding", boarding["id"], "launched")
    engine.transition(ACTOR, "pilot_boarding", boarding["id"], "alongside")
    engine.transition(ACTOR, "pilot_boarding", boarding["id"], "boarded")
    incident = seed(
        "pilot_incident_report",
        pilotage_assignment=assignment["id"],
        reference="PIR-R1",
        incident_kind="contact",
        damage_cents=875000,
    )
    engine.transition(ACTOR, "pilot_incident_report", incident["id"], "reviewing")
    assert pilotage_pipeline(engine, ACTOR) == {
        "assignments_by_state": {"requested": 1, "cancelled": 1},
        "boardings_by_state": {"boarded": 1},
        "incidents_by_kind": {"contact": 1},
    }
    assert pilotage_fees_by_port(engine, ACTOR) == {
        "pilotage_cents_by_port": {"Damietta": 5240000},
        "pilotage_total_cents": 9140000,
        "pilotage_known": 2,
    }
    assert pilotage_costs(engine, ACTOR) == {
        "boarded_launch_totals": {"launch_cents": 420000, "boarding_minutes": 27},
        "incident_cents_by_state": {"reviewing": 875000},
    }
