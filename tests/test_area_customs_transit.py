"""Outcome tests for the customs_transit catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_customs_transit import (
    customs_transit_duty_by_procedure,
    customs_transit_escort_costs,
    customs_transit_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "transit_declaration",
        "discharged>accepted",
        {
            "reference": "TRN-200",
            "procedure": "t1",
            "office_of_departure": "EGALY customs",
            "office_of_destination": "DEHAM customs",
            "duty_at_risk_cents": 1920000,
            "time_limit_days": 14,
            "lodged_on": "2027-05-03",
        },
    ),
    (
        "transit_guarantee",
        "released>issued",
        {
            "code": "TGR-14",
            "guarantor": "Nile Surety",
            "guarantee_type": "comprehensive",
            "ceiling_cents": 9000000,
            "premium_cents": 67500,
            "issued_on": "2027-05-02",
        },
    ),
    (
        "transit_seal_check",
        "intact>verified",
        {
            "code": "TSC-31",
            "seal_number": "SL-90210",
            "seal_count": 2,
            "check_fee_cents": 4500,
            "checked_on": "2027-05-08",
        },
    ),
    (
        "transit_route_deviation",
        "accepted>explained",
        {
            "code": "TRD-6",
            "deviation_type": "route_change",
            "extra_kilometres": 118,
            "fine_cents": 25000,
            "reported_on": "2027-05-10",
        },
    ),
    (
        "transit_office_passage",
        "departed>arrived",
        {
            "code": "TOP-47",
            "office": "PLGDN transit office",
            "waiting_minutes": 95,
            "endorsement_cents": 3200,
            "passed_on": "2027-05-11",
        },
    ),
    (
        "transit_discharge_record",
        "discharged>checked",
        {
            "code": "TDR-58",
            "discharge_office": "DEHAM customs",
            "package_count": 640,
            "shortage_count": 0,
            "handling_cents": 15800,
            "discharged_on": "2027-05-17",
        },
    ),
    (
        "transit_debt_notice",
        "paid>notified",
        {
            "code": "TDN-9",
            "debtor": "principal trader",
            "duty_cents": 312000,
            "interest_cents": 9360,
            "notice_on": "2027-05-24",
        },
    ),
    (
        "transit_escort_order",
        "completed>assigned",
        {
            "code": "TEO-23",
            "escort_type": "customs",
            "officer_count": 2,
            "escort_cents": 88000,
            "escort_on": "2027-05-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_customs_transit_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_customs_transit_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "transit_declaration",
        {
            "reference": "TRN-R1",
            "procedure": "t1",
            "office_of_departure": "EGALY customs",
            "office_of_destination": "DEHAM customs",
            "duty_at_risk_cents": 1920000,
        },
        {
            "reference": "TRN-R2",
            "procedure": "tir",
            "office_of_departure": "EGPSD customs",
            "office_of_destination": "ITGOA customs",
            "duty_at_risk_cents": 640000,
        },
    )
    child = seed(
        "transit_escort_order",
        transit_declaration=pid,
        code="TEO-R1",
        escort_type="customs",
        officer_count=2,
        escort_cents=88000,
    )
    engine.transition(ACTOR, "transit_escort_order", child["id"], "assigned")
    engine.transition(ACTOR, "transit_escort_order", child["id"], "escorting")
    engine.transition(ACTOR, "transit_escort_order", child["id"], "completed")
    seed(
        "transit_guarantee",
        transit_declaration=pid,
        code="TGR-R1",
        guarantor="Nile Surety",
        guarantee_type="comprehensive",
        premium_cents=67500,
    )
    assert customs_transit_pipeline(engine, ACTOR) == {
        "declarations_by_state": {"lodged": 1, "cancelled": 1},
        "escorts_by_type": {"customs": 1},
        "guarantees_by_state": {"applied": 1},
    }
    assert customs_transit_duty_by_procedure(engine, ACTOR) == {
        "duty_at_risk_cents_by_procedure": {"t1": 1920000},
        "duty_at_risk_total_cents": 2560000,
        "duty_at_risk_known": 2,
    }
    assert customs_transit_escort_costs(engine, ACTOR) == {
        "completed_escort_totals": {"escort_cents": 88000, "officer_count": 2},
        "premium_cents_by_state": {"applied": 67500},
    }
