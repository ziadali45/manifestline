"""Outcome tests for the canal_transit_operations catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_canal_transit_operations import (
    canal_transit_operations_by_vessel_kind,
    canal_transit_operations_pilot_costs,
    canal_transit_operations_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "canal_transit_booking",
        "completed>scheduled",
        {
            "reference": "CTB-830",
            "vessel_kind": "container",
            "canal_name": "suez",
            "hold_count": 9,
            "freight_cents": 12450000,
            "transit_on": "2027-10-04",
        },
    ),
    (
        "canal_transit_lockage",
        "exiting>approaching",
        {
            "code": "CTL-24",
            "lock_name": "North lock",
            "chamber_length_mm": 366000,
            "gate_count": 4,
            "lockage_cents": 182000,
            "locked_on": "2027-10-05",
        },
    ),
    (
        "canal_transit_pilot_assignment",
        "completed>assigned",
        {
            "code": "CTP-35",
            "pilot_grade": "senior",
            "pilot_count": 2,
            "boarding_height_mm": 6800,
            "pilotage_cents": 96000,
            "boarded_on": "2027-10-05",
        },
    ),
    (
        "canal_transit_tug_escort",
        "released>mobilised",
        {
            "code": "CTT-44",
            "tug_name": "Harbour Guardian",
            "tug_count": 3,
            "towline_length_mm": 45000,
            "escort_cents": 143000,
            "escorted_on": "2027-10-05",
        },
    ),
    (
        "canal_transit_convoy_slot",
        "arrived>marshalled",
        {
            "code": "CTC-51",
            "slot_kind": "northbound",
            "vessel_count": 11,
            "slot_fee_cents": 58000,
            "slot_on": "2027-10-04",
        },
    ),
    (
        "canal_transit_draft_survey",
        "cleared>sounded",
        {
            "code": "CTD-62",
            "draft_mm": 15200,
            "sounding_count": 64,
            "survey_cents": 47000,
            "surveyed_on": "2027-10-03",
        },
    ),
    (
        "canal_transit_toll_settlement",
        "paid>issued",
        {
            "code": "CTS-77",
            "currency_kind": "sdr",
            "chargeable_tonnage_count": 62100,
            "toll_cents": 912000,
            "issued_on": "2027-10-06",
        },
    ),
    (
        "canal_transit_delay_notice",
        "resolved>assessed",
        {
            "code": "CTN-88",
            "cause_kind": "congestion",
            "delay_hour_count": 7,
            "demurrage_cents": 129000,
            "raised_on": "2027-10-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_canal_transit_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_canal_transit_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "canal_transit_booking",
        {
            "reference": "CTB-830-R1",
            "vessel_kind": "container",
            "canal_name": "suez",
            "freight_cents": 12450000,
        },
        {
            "reference": "CTB-830-R2",
            "vessel_kind": "bulk_carrier",
            "canal_name": "suez",
            "freight_cents": 3870000,
        },
    )
    child = seed(
        "canal_transit_pilot_assignment",
        canal_transit_booking=pid,
        code="CTP-35-R1",
        pilot_grade="senior",
        pilot_count=2,
        pilotage_cents=96000,
    )
    engine.transition(ACTOR, "canal_transit_pilot_assignment", child["id"], "assigned")
    engine.transition(ACTOR, "canal_transit_pilot_assignment", child["id"], "boarded")
    engine.transition(ACTOR, "canal_transit_pilot_assignment", child["id"], "relieved")
    engine.transition(ACTOR, "canal_transit_pilot_assignment", child["id"], "completed")
    seed(
        "canal_transit_draft_survey",
        canal_transit_booking=pid,
        code="CTD-62-R1",
        survey_cents=47000,
    )
    assert canal_transit_operations_pipeline(engine, ACTOR) == {
        "bookings_by_state": {"booked": 1, "cancelled": 1},
        "canal_transit_pilot_assignment_by_pilot_grade": {"senior": 1},
        "canal_transit_draft_survey_by_state": {"requested": 1},
    }
    assert canal_transit_operations_by_vessel_kind(engine, ACTOR) == {
        "freight_cents_by_vessel_kind": {"container": 12450000},
        "freight_total_cents": 16320000,
        "freight_known": 2,
    }
    assert canal_transit_operations_pilot_costs(engine, ACTOR) == {
        "completed_canal_transit_pilot_assignment_totals": {
            "pilotage_cents": 96000,
            "pilot_count": 2,
        },
        "survey_cents_by_state": {"requested": 47000},
    }
