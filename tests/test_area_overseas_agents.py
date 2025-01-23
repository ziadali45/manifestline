"""Outcome tests for the overseas_agents catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_overseas_agents import (
    agent_commission_position,
    agent_profit_share,
    agent_service_levels,
)

BEHAVIOUR_CASES = (
    (
        "agent_agreement",
        "active>signed",
        {
            "code": "AGT-DE-01",
            "agent_name": "Hanseatic Forwarding GmbH",
            "country": "DE",
            "territory": "Northern Germany",
            "commission_bp": 250,
            "profit_share_bp": 5000,
            "signed_on": "2027-01-10",
            "expires_on": "2028-01-09",
        },
    ),
    (
        "agent_commission",
        "payable>statemented",
        {
            "reference": "COM-4102",
            "basis_cents": 240000,
            "rate_bp": 250,
            "amount_cents": 6000,
            "earned_on": "2027-01-25",
        },
    ),
    (
        "profit_share",
        "invoiced>agreed",
        {
            "reference": "PS-2027-01",
            "period": "2027-01",
            "gross_profit_cents": 980000,
            "share_bp": 5000,
            "share_cents": 490000,
            "shipments_count": 41,
        },
    ),
    (
        "agent_statement",
        "acknowledged>issued",
        {
            "number": "AST-2027-01",
            "period": "2027-01",
            "opening_cents": 125000,
            "closing_cents": 621000,
            "due_on": "2027-02-28",
            "lines_count": 43,
        },
    ),
    (
        "agent_visit",
        "reported>completed",
        {
            "reference": "VIS-118",
            "visited_on": "2027-03-08",
            "visitor": "S. Nasser",
            "purpose": "audit",
            "travel_cost_cents": 84500,
            "findings_count": 3,
        },
    ),
    (
        "service_level_review",
        "passed>in_review",
        {
            "reference": "SLR-2027-Q1",
            "period": "2027-Q1",
            "on_time_bp": 9400,
            "documentation_bp": 9750,
            "response_hours": 6,
            "score_bp": 9575,
        },
    ),
    (
        "agent_dispute",
        "escalated>negotiating",
        {
            "reference": "DSP-064",
            "dispute_kind": "profit_share",
            "amount_cents": 73500,
            "raised_on": "2027-02-14",
        },
    ),
    (
        "remittance",
        "received>sent",
        {
            "reference": "REM-9021",
            "amount_cents": 621000,
            "currency": "EUR",
            "fx_rate_bp": 10825,
            "sent_on": "2027-02-25",
            "bank_charges_cents": 1800,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_overseas_agents_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_agent_commission_position_report(engine: Engine, seed) -> None:
    agreement = seed("agent_agreement")
    seed("agent_commission", agent_agreement=agreement["id"], amount_cents=6_000)
    paid = seed("agent_commission", agent_agreement=agreement["id"], amount_cents=4_500)
    for target in ("statemented", "payable", "paid"):
        engine.transition(ACTOR, "agent_commission", paid["id"], target)
    assert agent_commission_position(engine, ACTOR) == {
        "commissions_by_state_cents": {"accrued": 6_000, "paid": 4_500},
        "commission_total_cents": 10_500,
        "commissions_known": 2,
    }


def test_agent_profit_share_report(engine: Engine, seed) -> None:
    agreement = seed("agent_agreement")
    seed("profit_share", agent_agreement=agreement["id"], share_cents=490_000)
    statement = seed(
        "agent_statement",
        agent_agreement=agreement["id"],
        closing_cents=621_000,
    )
    engine.transition(ACTOR, "agent_statement", statement["id"], "issued")
    seed("remittance", agent_statement=statement["id"], amount_cents=621_000)
    assert agent_profit_share(engine, ACTOR) == {
        "shares_by_state_cents": {"calculated": 490_000},
        "statements_by_state": {"issued": 1},
        "remitted_cents": 621_000,
        "remittances_known": 1,
    }


def test_agent_service_levels_report(engine: Engine, seed) -> None:
    agreement = seed("agent_agreement")
    seed("service_level_review", agent_agreement=agreement["id"])
    seed(
        "agent_dispute",
        agent_agreement=agreement["id"],
        dispute_kind="profit_share",
        amount_cents=73_500,
    )
    seed(
        "agent_dispute",
        agent_agreement=agreement["id"],
        dispute_kind="commission",
        amount_cents=12_000,
    )
    assert agent_service_levels(engine, ACTOR) == {
        "reviews_by_state": {"scheduled": 1},
        "disputes_by_kind": {"profit_share": 1, "commission": 1},
        "disputed_cents": {"amount_cents": 85_500},
    }
