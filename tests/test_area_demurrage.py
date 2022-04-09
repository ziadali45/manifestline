"""Outcome tests for the demurrage catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline import reports_demurrage
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, record_id, target)
    assert caught.value.code == "invalid_transition"


def test_demurrage_case_accrues_then_settles_after_dispute(engine: Engine) -> None:
    case = make(
        engine,
        "demurrage_case",
        reference="DEM-1",
        port_code="EGALY",
        charge_kind="demurrage",
        free_days=7,
        chargeable_days=4,
        accrued_cents=48_000,
        container_number="MSKU1234567",
    )
    assert case["state"] == "open"
    assert case["accrued_cents"] == 48_000
    assert case["shipment"] is None
    _refused(engine, "demurrage_case", case["id"], "invoiced")
    engine.transition(ACTOR, "demurrage_case", case["id"], "accruing")
    engine.transition(ACTOR, "demurrage_case", case["id"], "disputed")
    settled = engine.transition(ACTOR, "demurrage_case", case["id"], "settled")
    assert settled["state"] == "settled"
    with pytest.raises(DomainError) as caught:
        make(engine, "demurrage_case", reference="DEM-1")
    assert caught.value.code == "unique_violation"


def test_free_time_agreement_terminates_from_draft(engine: Engine) -> None:
    agreement = make(
        engine,
        "free_time_agreement",
        reference="FTA-1",
        port_code="DEHAM",
        free_days=14,
        daily_rate_cents=9_500,
        effective_on="2027-01-01",
        expires_on="2027-12-31",
    )
    assert agreement["free_days"] == 14
    _refused(engine, "free_time_agreement", agreement["id"], "expired")
    ended = engine.transition(ACTOR, "free_time_agreement", agreement["id"], "terminated")
    assert ended["state"] == "terminated"
    with pytest.raises(DomainError):
        make(engine, "free_time_agreement", reference="FTA-1")


def test_detention_invoice_waived_after_issue(engine: Engine) -> None:
    invoice = make(
        engine,
        "detention_invoice",
        number="DET-100",
        days_billed=6,
        daily_rate_cents=7_500,
        total_cents=45_000,
        due_on="2027-03-01",
    )
    assert invoice["days_billed"] * invoice["daily_rate_cents"] == invoice["total_cents"]
    _refused(engine, "detention_invoice", invoice["id"], "paid")
    engine.transition(ACTOR, "detention_invoice", invoice["id"], "issued")
    waived = engine.transition(ACTOR, "detention_invoice", invoice["id"], "waived")
    assert waived["state"] == "waived"
    with pytest.raises(DomainError):
        make(engine, "detention_invoice", number="DET-100")


def test_waiver_request_applied_only_after_approval(engine: Engine) -> None:
    waiver = make(
        engine,
        "waiver_request",
        reference="WVR-1",
        reason="customs_hold",
        days_requested=5,
        amount_cents=37_500,
    )
    _refused(engine, "waiver_request", waiver["id"], "approved")
    engine.transition(ACTOR, "waiver_request", waiver["id"], "under_review")
    engine.transition(ACTOR, "waiver_request", waiver["id"], "approved")
    applied = engine.transition(ACTOR, "waiver_request", waiver["id"], "applied")
    assert applied["amount_cents"] == 37_500
    with pytest.raises(DomainError):
        make(engine, "waiver_request", reference="WVR-1")


def test_tariff_clock_pauses_and_resumes(engine: Engine) -> None:
    clock = make(
        engine,
        "tariff_clock",
        reference="CLK-1",
        clock_kind="detention",
        started_on="2027-02-01",
        free_days=7,
        elapsed_days=9,
        daily_rate_cents=8_000,
    )
    assert clock["elapsed_days"] - clock["free_days"] == 2
    engine.transition(ACTOR, "tariff_clock", clock["id"], "paused")
    resumed = engine.transition(ACTOR, "tariff_clock", clock["id"], "running")
    assert resumed["state"] == "running"
    _refused(engine, "tariff_clock", clock["id"], "running")
    with pytest.raises(DomainError):
        make(engine, "tariff_clock", reference="CLK-1")


def test_storage_charge_waived_from_estimate(engine: Engine) -> None:
    charge = make(
        engine,
        "storage_charge",
        reference="STO-1",
        location_code="ALY-YARD-3",
        days_stored=11,
        daily_rate_cents=2_200,
        total_cents=24_200,
    )
    _refused(engine, "storage_charge", charge["id"], "settled")
    waived = engine.transition(ACTOR, "storage_charge", charge["id"], "waived")
    assert waived["total_cents"] == 24_200
    with pytest.raises(DomainError):
        make(engine, "storage_charge", reference="STO-1")


def test_demurrage_dispute_upheld_and_rejected_branches(engine: Engine) -> None:
    upheld = make(
        engine,
        "demurrage_dispute",
        reference="DSP-1",
        grounds="free_time_miscount",
        disputed_cents=16_000,
        evidence_count=3,
    )
    rejected = make(
        engine,
        "demurrage_dispute",
        reference="DSP-2",
        grounds="wrong_tariff",
        disputed_cents=5_000,
    )
    _refused(engine, "demurrage_dispute", upheld["id"], "upheld")
    for row, target in ((upheld, "upheld"), (rejected, "rejected")):
        engine.transition(ACTOR, "demurrage_dispute", row["id"], "evidence_review")
        assert engine.transition(ACTOR, "demurrage_dispute", row["id"], target)["state"] == target
    with pytest.raises(DomainError):
        make(engine, "demurrage_dispute", reference="DSP-1")


def test_clock_pause_ends_after_activation(engine: Engine) -> None:
    pause = make(
        engine,
        "clock_pause",
        reference="PAU-1",
        reason="port_closure",
        paused_days=3,
        starts_on="2027-02-03",
        ends_on="2027-02-06",
    )
    _refused(engine, "clock_pause", pause["id"], "ended")
    engine.transition(ACTOR, "clock_pause", pause["id"], "active")
    ended = engine.transition(ACTOR, "clock_pause", pause["id"], "ended")
    assert ended["paused_days"] == 3
    with pytest.raises(DomainError):
        make(engine, "clock_pause", reference="PAU-1")


def test_demurrage_exposure_report_excludes_settled(engine: Engine) -> None:
    make(engine, "demurrage_case", charge_kind="demurrage", accrued_cents=48_000)
    make(engine, "demurrage_case", charge_kind="demurrage", accrued_cents=12_000)
    settled = make(engine, "demurrage_case", charge_kind="storage", accrued_cents=99_000)
    engine.transition(ACTOR, "demurrage_case", settled["id"], "settled")
    result = reports_demurrage.demurrage_exposure(engine, ACTOR)
    assert result["cases_by_state"] == {"open": 2, "settled": 1}
    assert result["accrued_by_kind_cents"] == {"demurrage": 60_000}
    assert result["accrued_total"] == "600.00"


def test_demurrage_waivers_report_counts_only_granted(engine: Engine) -> None:
    granted = make(
        engine, "waiver_request", reason="customs_hold", days_requested=2, amount_cents=15_000
    )
    make(engine, "waiver_request", reason="commercial", days_requested=1, amount_cents=7_000)
    rejected = make(
        engine, "waiver_request", reason="carrier_delay", days_requested=4, amount_cents=30_000
    )
    engine.transition(ACTOR, "waiver_request", granted["id"], "under_review")
    engine.transition(ACTOR, "waiver_request", granted["id"], "approved")
    engine.transition(ACTOR, "waiver_request", rejected["id"], "rejected")
    result = reports_demurrage.demurrage_waivers(engine, ACTOR)
    assert result["granted_by_reason_cents"] == {"customs_hold": 15_000}
    assert result["approval_rate_bp"] == 5_000


def test_detention_billing_report_outstanding_and_disputes(engine: Engine) -> None:
    issued = make(engine, "detention_invoice", days_billed=4, total_cents=30_000)
    paid = make(engine, "detention_invoice", days_billed=2, total_cents=15_000)
    for row in (issued, paid):
        engine.transition(ACTOR, "detention_invoice", row["id"], "issued")
    engine.transition(ACTOR, "detention_invoice", paid["id"], "paid")
    make(
        engine,
        "demurrage_dispute",
        grounds="duplicate_charge",
        disputed_cents=30_000,
    )
    result = reports_demurrage.detention_billing(engine, ACTOR)
    assert result["invoices_by_state"] == {"issued": 1, "paid": 1}
    assert result["billed_cents"] == 45_000
    assert result["billed_known"] == 2
    assert result["outstanding_cents"] == 30_000
    assert result["disputed_by_grounds_cents"] == {"duplicate_charge": 30_000}
