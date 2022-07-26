"""Depth-2 service outcomes: projects, quality, digital, finance ops."""

from datetime import date

import pytest

from conftest import ACTOR, make, make_invoice
from manifestline import services, services_quality
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_approve_heavy_lift_guards(engine: Engine) -> None:
    lift = make(engine, "heavy_lift", weight_grams=50_000_000, crane_capacity_grams=40_000_000)
    engine.create(
        ACTOR, "lifting_permit", {"heavy_lift": lift["id"], "authority": "Port Authority"}
    )
    permit = engine.list_rows(ACTOR, "lifting_permit")[0]
    engine.transition(ACTOR, "lifting_permit", permit["id"], "granted")
    with pytest.raises(DomainError) as caught:
        services_quality.approve_heavy_lift(engine, ACTOR, lift["id"])
    assert caught.value.code == "state_conflict"
    engine.update(ACTOR, "heavy_lift", lift["id"], {"crane_capacity_grams": 60_000_000})
    approved = services_quality.approve_heavy_lift(engine, ACTOR, lift["id"])
    assert approved["state"] == "approved"


def test_heavy_lift_without_permit_refused(engine: Engine) -> None:
    lift = make(engine, "heavy_lift", weight_grams=1000, crane_capacity_grams=2000)
    with pytest.raises(DomainError):
        services_quality.approve_heavy_lift(engine, ACTOR, lift["id"])


def test_project_cost_total(engine: Engine) -> None:
    project = make(engine, "project_cargo")
    approved = engine.create(
        ACTOR,
        "project_cost",
        {"project_cargo": project["id"], "kind": "crane", "amount_cents": 500_000},
    )
    engine.transition(ACTOR, "project_cost", approved["id"], "approved")
    engine.create(
        ACTOR,
        "project_cost",
        {"project_cargo": project["id"], "kind": "survey", "amount_cents": 50_000},
    )
    totals = services_quality.project_cost_total(engine, ACTOR, project["id"])
    assert totals == {"approved_cents": 500_000, "draft_cents": 50_000, "total_cents": 550_000}


def test_close_nonconformance_and_supplier_score(engine: Engine) -> None:
    record = make(engine, "nonconformance")
    with pytest.raises(DomainError):
        services_quality.close_nonconformance(engine, ACTOR, record["id"])
    engine.transition(ACTOR, "nonconformance", record["id"], "investigating")
    engine.transition(ACTOR, "nonconformance", record["id"], "corrected")
    closed = services_quality.close_nonconformance(engine, ACTOR, record["id"])
    assert closed["state"] == "closed"
    for score in (8000, 9000):
        make(engine, "supplier_evaluation", supplier_name="Example Line", score_bp=score)
    summary = services_quality.supplier_score(engine, ACTOR, "Example Line")
    assert summary["evaluations"] == 2
    assert summary["average_score_bp"] == 8500
    assert services_quality.supplier_score(engine, ACTOR, "Unknown")["average_score_bp"] is None


def test_record_sync_run_partial_and_clean(engine: Engine) -> None:
    integration = make(engine, "integration")
    with pytest.raises(DomainError):
        services_quality.record_sync_run(
            engine, ACTOR, integration["id"], 100, 0, started_on="2027-01-15"
        )
    engine.transition(ACTOR, "integration", integration["id"], "active")
    clean = services_quality.record_sync_run(
        engine, ACTOR, integration["id"], 100, 0, started_on="2027-01-15"
    )
    assert clean["state"] == "completed"
    partial = services_quality.record_sync_run(
        engine, ACTOR, integration["id"], 100, 3, started_on="2027-01-16"
    )
    assert partial["state"] == "partial"
    with pytest.raises(DomainError):
        services_quality.record_sync_run(
            engine, ACTOR, integration["id"], 10, 11, started_on="2027-01-17"
        )


def test_post_accrual_and_budget_variance(engine: Engine) -> None:
    budget = make(engine, "budget", period_label="2027-01", amount_cents=1_000_000)
    accrual = make(engine, "accrual", period_label="2027-01", amount_cents=250_000)
    posted = services_quality.post_accrual(engine, ACTOR, accrual["id"])
    assert posted["state"] == "posted"
    variance = services_quality.budget_variance(engine, ACTOR, budget["id"])
    assert variance == {
        "budget_cents": 1_000_000,
        "posted_accrual_cents": 250_000,
        "variance_cents": 750_000,
    }


def test_approve_write_off(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=200_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    write_off = engine.create(
        ACTOR,
        "write_off",
        {"invoice": invoice["id"], "amount_cents": 50_000, "reason": "uncollectable"},
    )
    with pytest.raises(DomainError):
        services_quality.approve_write_off(engine, ACTOR, write_off["id"])
    engine.transition(ACTOR, "invoice", invoice["id"], "overdue")
    approved = services_quality.approve_write_off(engine, ACTOR, write_off["id"])
    assert approved["state"] == "approved"


def test_edi_backlog(engine: Engine) -> None:
    make(engine, "edi_message")
    backlog = services_quality.edi_backlog(engine, ACTOR, today=date(2027, 1, 15))
    assert backlog["queued"] == 1
    assert backlog["rejected"] == 0
