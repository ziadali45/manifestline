"""Outcome tests for the overseas agents catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_overseas_agents import (
    agent_commission_position,
    agent_profit_share,
    agent_service_levels,
)


def test_agent_agreement_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "agent_agreement",
        code="AGT-DE-01",
        agent_name="Hanseatic Forwarding GmbH",
        country="DE",
        territory="Northern Germany",
        commission_bp=250,
        profit_share_bp=5000,
        signed_on="2027-01-10",
        expires_on="2028-01-09",
    )
    assert row["state"] == "draft"
    assert row["code"] == "AGT-DE-01"
    assert row["agent_name"] == "Hanseatic Forwarding GmbH"
    assert row["country"] == "DE"
    assert row["territory"] == "Northern Germany"
    assert row["commission_bp"] == 250
    assert row["profit_share_bp"] == 5000
    assert row["signed_on"] == "2027-01-10"
    assert row["expires_on"] == "2028-01-09"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "agent_agreement", row["id"], "active")
    moved = engine.transition(ACTOR, "agent_agreement", row["id"], "signed")
    assert moved["state"] == "signed"
    with pytest.raises(DomainError):
        make(
            engine,
            "agent_agreement",
            code="AGT-DE-01",
            agent_name="Hanseatic Forwarding GmbH",
            country="DE",
            territory="Northern Germany",
            commission_bp=250,
            profit_share_bp=5000,
            signed_on="2027-01-10",
            expires_on="2028-01-09",
        )


def test_agent_commission_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "agent_commission",
        reference="COM-4102",
        agent_agreement=agent_agreement["id"],
        basis_cents=240000,
        rate_bp=250,
        amount_cents=6000,
        earned_on="2027-01-25",
    )
    assert row["state"] == "accrued"
    assert row["reference"] == "COM-4102"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["basis_cents"] == 240000
    assert row["rate_bp"] == 250
    assert row["amount_cents"] == 6000
    assert row["earned_on"] == "2027-01-25"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "agent_commission", row["id"], "payable")
    moved = engine.transition(ACTOR, "agent_commission", row["id"], "statemented")
    assert moved["state"] == "statemented"
    with pytest.raises(DomainError):
        make(
            engine,
            "agent_commission",
            reference="COM-4102",
            agent_agreement=agent_agreement["id"],
            basis_cents=240000,
            rate_bp=250,
            amount_cents=6000,
            earned_on="2027-01-25",
        )


def test_profit_share_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "profit_share",
        reference="PS-2027-01",
        agent_agreement=agent_agreement["id"],
        period="2027-01",
        gross_profit_cents=980000,
        share_bp=5000,
        share_cents=490000,
        shipments_count=41,
    )
    assert row["state"] == "calculated"
    assert row["reference"] == "PS-2027-01"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["period"] == "2027-01"
    assert row["gross_profit_cents"] == 980000
    assert row["share_bp"] == 5000
    assert row["share_cents"] == 490000
    assert row["shipments_count"] == 41
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "profit_share", row["id"], "invoiced")
    moved = engine.transition(ACTOR, "profit_share", row["id"], "agreed")
    assert moved["state"] == "agreed"
    with pytest.raises(DomainError):
        make(
            engine,
            "profit_share",
            reference="PS-2027-01",
            agent_agreement=agent_agreement["id"],
            period="2027-01",
            gross_profit_cents=980000,
            share_bp=5000,
            share_cents=490000,
            shipments_count=41,
        )


def test_agent_statement_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "agent_statement",
        number="AST-2027-01",
        agent_agreement=agent_agreement["id"],
        period="2027-01",
        opening_cents=125000,
        closing_cents=621000,
        due_on="2027-02-28",
        lines_count=43,
    )
    assert row["state"] == "draft"
    assert row["number"] == "AST-2027-01"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["period"] == "2027-01"
    assert row["opening_cents"] == 125000
    assert row["closing_cents"] == 621000
    assert row["due_on"] == "2027-02-28"
    assert row["lines_count"] == 43
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "agent_statement", row["id"], "acknowledged")
    moved = engine.transition(ACTOR, "agent_statement", row["id"], "issued")
    assert moved["state"] == "issued"
    with pytest.raises(DomainError):
        make(
            engine,
            "agent_statement",
            number="AST-2027-01",
            agent_agreement=agent_agreement["id"],
            period="2027-01",
            opening_cents=125000,
            closing_cents=621000,
            due_on="2027-02-28",
            lines_count=43,
        )


def test_agent_visit_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "agent_visit",
        reference="VIS-118",
        agent_agreement=agent_agreement["id"],
        visited_on="2027-03-08",
        visitor="S. Nasser",
        purpose="audit",
        travel_cost_cents=84500,
        findings_count=3,
    )
    assert row["state"] == "planned"
    assert row["reference"] == "VIS-118"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["visited_on"] == "2027-03-08"
    assert row["visitor"] == "S. Nasser"
    assert row["purpose"] == "audit"
    assert row["travel_cost_cents"] == 84500
    assert row["findings_count"] == 3
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "agent_visit", row["id"], "reported")
    moved = engine.transition(ACTOR, "agent_visit", row["id"], "completed")
    assert moved["state"] == "completed"
    with pytest.raises(DomainError):
        make(
            engine,
            "agent_visit",
            reference="VIS-118",
            agent_agreement=agent_agreement["id"],
            visited_on="2027-03-08",
            visitor="S. Nasser",
            purpose="audit",
            travel_cost_cents=84500,
            findings_count=3,
        )


def test_service_level_review_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "service_level_review",
        reference="SLR-2027-Q1",
        agent_agreement=agent_agreement["id"],
        period="2027-Q1",
        on_time_bp=9400,
        documentation_bp=9750,
        response_hours=6,
        score_bp=9575,
    )
    assert row["state"] == "scheduled"
    assert row["reference"] == "SLR-2027-Q1"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["period"] == "2027-Q1"
    assert row["on_time_bp"] == 9400
    assert row["documentation_bp"] == 9750
    assert row["response_hours"] == 6
    assert row["score_bp"] == 9575
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "service_level_review", row["id"], "passed")
    moved = engine.transition(ACTOR, "service_level_review", row["id"], "in_review")
    assert moved["state"] == "in_review"
    with pytest.raises(DomainError):
        make(
            engine,
            "service_level_review",
            reference="SLR-2027-Q1",
            agent_agreement=agent_agreement["id"],
            period="2027-Q1",
            on_time_bp=9400,
            documentation_bp=9750,
            response_hours=6,
            score_bp=9575,
        )


def test_agent_dispute_behaviour(engine: Engine) -> None:
    agent_agreement = make(engine, "agent_agreement")
    row = make(
        engine,
        "agent_dispute",
        reference="DSP-064",
        agent_agreement=agent_agreement["id"],
        dispute_kind="profit_share",
        amount_cents=73500,
        raised_on="2027-02-14",
    )
    assert row["state"] == "raised"
    assert row["reference"] == "DSP-064"
    assert row["agent_agreement"] == agent_agreement["id"]
    assert row["dispute_kind"] == "profit_share"
    assert row["amount_cents"] == 73500
    assert row["raised_on"] == "2027-02-14"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "agent_dispute", row["id"], "escalated")
    moved = engine.transition(ACTOR, "agent_dispute", row["id"], "negotiating")
    assert moved["state"] == "negotiating"
    with pytest.raises(DomainError):
        make(
            engine,
            "agent_dispute",
            reference="DSP-064",
            agent_agreement=agent_agreement["id"],
            dispute_kind="profit_share",
            amount_cents=73500,
            raised_on="2027-02-14",
        )


def test_remittance_behaviour(engine: Engine) -> None:
    agent_statement = make(engine, "agent_statement")
    row = make(
        engine,
        "remittance",
        reference="REM-9021",
        agent_statement=agent_statement["id"],
        amount_cents=621000,
        currency="EUR",
        fx_rate_bp=10825,
        sent_on="2027-02-25",
        bank_charges_cents=1800,
    )
    assert row["state"] == "instructed"
    assert row["reference"] == "REM-9021"
    assert row["agent_statement"] == agent_statement["id"]
    assert row["amount_cents"] == 621000
    assert row["currency"] == "EUR"
    assert row["fx_rate_bp"] == 10825
    assert row["sent_on"] == "2027-02-25"
    assert row["bank_charges_cents"] == 1800
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "remittance", row["id"], "received")
    moved = engine.transition(ACTOR, "remittance", row["id"], "sent")
    assert moved["state"] == "sent"
    with pytest.raises(DomainError):
        make(
            engine,
            "remittance",
            reference="REM-9021",
            agent_statement=agent_statement["id"],
            amount_cents=621000,
            currency="EUR",
            fx_rate_bp=10825,
            sent_on="2027-02-25",
            bank_charges_cents=1800,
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
