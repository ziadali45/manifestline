"""Report outcomes on seeded data."""

import pytest

from conftest import ACTOR, EXPECTED_ENTITIES, make, make_invoice, make_shipment
from manifestline import reports, services
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_area_and_catalogue_reports(engine: Engine) -> None:
    make_shipment(engine)
    payload = reports.run_report(engine, ACTOR, "area-shipments")
    assert payload["entities"]["shipment"]["records"] == 1
    assert payload["entities"]["shipment"]["by_state"] == {"booked": 1}
    summary = reports.run_report(engine, ACTOR, "catalogue-summary")
    assert summary["entities"] == EXPECTED_ENTITIES
    assert summary["records"] >= 3


def test_named_reports(engine: Engine) -> None:
    shipment = make_shipment(engine)
    assert reports.run_report(engine, ACTOR, "shipments-by-mode") == {"by_mode": {"sea": 1}}
    assert reports.run_report(engine, ACTOR, "shipments-by-state") == {"by_state": {"booked": 1}}
    engine.create(
        ACTOR, "charge", {"shipment": shipment["id"], "kind": "freight", "amount_cents": 100_000}
    )
    mix = reports.run_report(engine, ACTOR, "charge-mix")
    assert mix["by_kind_cents"] == {"freight": 100_000}
    assert mix["total"] == "1000.00"
    pipeline = reports.run_report(engine, ACTOR, "customs-pipeline")
    assert pipeline["declarations_by_state"] == {}


def test_invoice_ageing_and_duty(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=200_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    ageing = reports.run_report(engine, ACTOR, "invoice-ageing")
    assert ageing["buckets"]["issued"] == 1
    assert ageing["outstanding_cents"] == 200_000
    duty = reports.run_report(engine, ACTOR, "duty-collected")
    assert duty["duty"] == "0.00"


def test_depth_reports(engine: Engine) -> None:
    make(engine, "rate_quote")
    conversion = reports.run_report(engine, ACTOR, "quote-conversion")
    assert conversion["by_state"] == {"draft": 1}
    assert conversion["accepted_rate_bp"] == 0
    fleet = reports.run_report(engine, ACTOR, "container-fleet")
    assert fleet["by_state"] == {}
    staff = reports.run_report(engine, ACTOR, "staff-coverage")
    assert staff["by_role"] == {}
    audit = reports.run_report(engine, ACTOR, "audit-summary")
    assert any(row["action"] == "create" for row in audit["counts"])


def test_unknown_report_refused(engine: Engine) -> None:
    with pytest.raises(DomainError):
        reports.run_report(engine, ACTOR, "nope")


def test_every_report_runs_on_empty_db(engine: Engine) -> None:
    for name in sorted(reports.REGISTRY):
        payload = reports.run_report(engine, ACTOR, name)
        assert isinstance(payload, dict), name
