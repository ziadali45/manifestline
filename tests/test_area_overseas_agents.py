"""Outcome tests for the overseas_agents catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_overseas_agents import (
    agent_commission_position,
    agent_profit_share,
    agent_service_levels,
)


def test_agent_agreement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "agent_agreement",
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
        invalid="active",
        valid="signed",
        duplicate=True,
    )


def test_agent_commission_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "agent_commission",
        {
            "reference": "COM-4102",
            "basis_cents": 240000,
            "rate_bp": 250,
            "amount_cents": 6000,
            "earned_on": "2027-01-25",
        },
        invalid="payable",
        valid="statemented",
        duplicate=True,
    )


def test_profit_share_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "profit_share",
        {
            "reference": "PS-2027-01",
            "period": "2027-01",
            "gross_profit_cents": 980000,
            "share_bp": 5000,
            "share_cents": 490000,
            "shipments_count": 41,
        },
        invalid="invoiced",
        valid="agreed",
        duplicate=True,
    )


def test_agent_statement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "agent_statement",
        {
            "number": "AST-2027-01",
            "period": "2027-01",
            "opening_cents": 125000,
            "closing_cents": 621000,
            "due_on": "2027-02-28",
            "lines_count": 43,
        },
        invalid="acknowledged",
        valid="issued",
        duplicate=True,
    )


def test_agent_visit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "agent_visit",
        {
            "reference": "VIS-118",
            "visited_on": "2027-03-08",
            "visitor": "S. Nasser",
            "purpose": "audit",
            "travel_cost_cents": 84500,
            "findings_count": 3,
        },
        invalid="reported",
        valid="completed",
        duplicate=True,
    )


def test_service_level_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "service_level_review",
        {
            "reference": "SLR-2027-Q1",
            "period": "2027-Q1",
            "on_time_bp": 9400,
            "documentation_bp": 9750,
            "response_hours": 6,
            "score_bp": 9575,
        },
        invalid="passed",
        valid="in_review",
        duplicate=True,
    )


def test_agent_dispute_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "agent_dispute",
        {
            "reference": "DSP-064",
            "dispute_kind": "profit_share",
            "amount_cents": 73500,
            "raised_on": "2027-02-14",
        },
        invalid="escalated",
        valid="negotiating",
        duplicate=True,
    )


def test_remittance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "remittance",
        {
            "reference": "REM-9021",
            "amount_cents": 621000,
            "currency": "EUR",
            "fx_rate_bp": 10825,
            "sent_on": "2027-02-25",
            "bank_charges_cents": 1800,
        },
        invalid="received",
        valid="sent",
        duplicate=True,
    )


def test_agent_commission_position_report(engine: Engine) -> None:
    agreement = make(engine, "agent_agreement")
    make(engine, "agent_commission", agent_agreement=agreement["id"], amount_cents=6_000)
    paid = make(engine, "agent_commission", agent_agreement=agreement["id"], amount_cents=4_500)
    for target in ("statemented", "payable", "paid"):
        engine.transition(ACTOR, "agent_commission", paid["id"], target)
    assert agent_commission_position(engine, ACTOR) == {
        "commissions_by_state_cents": {"accrued": 6_000, "paid": 4_500},
        "commission_total_cents": 10_500,
        "commissions_known": 2,
    }


def test_agent_profit_share_report(engine: Engine) -> None:
    agreement = make(engine, "agent_agreement")
    make(engine, "profit_share", agent_agreement=agreement["id"], share_cents=490_000)
    statement = make(
        engine,
        "agent_statement",
        agent_agreement=agreement["id"],
        closing_cents=621_000,
    )
    engine.transition(ACTOR, "agent_statement", statement["id"], "issued")
    make(engine, "remittance", agent_statement=statement["id"], amount_cents=621_000)
    assert agent_profit_share(engine, ACTOR) == {
        "shares_by_state_cents": {"calculated": 490_000},
        "statements_by_state": {"issued": 1},
        "remitted_cents": 621_000,
        "remittances_known": 1,
    }


def test_agent_service_levels_report(engine: Engine) -> None:
    agreement = make(engine, "agent_agreement")
    make(engine, "service_level_review", agent_agreement=agreement["id"])
    make(
        engine,
        "agent_dispute",
        agent_agreement=agreement["id"],
        dispute_kind="profit_share",
        amount_cents=73_500,
    )
    make(
        engine,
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
