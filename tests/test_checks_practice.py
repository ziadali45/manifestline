"""Round-two checks: findings fire and stay silent correctly."""

from datetime import date

from conftest import ACTOR, make
from manifestline import checks
from manifestline.engine import Engine

TODAY = date(2027, 3, 15)


def _run(engine: Engine, name: str) -> list[dict]:
    return checks.run_check(engine, ACTOR, name, today=TODAY)


def test_reefer_alarm_escalated_finding(engine: Engine) -> None:
    alarm = make(engine, "reefer_alarm", code="AL-X1", severity="critical")
    assert _run(engine, "reefer-alarms-escalated") == []
    engine.transition(ACTOR, "reefer_alarm", alarm["id"], "escalated")
    findings = _run(engine, "reefer-alarms-escalated")
    assert len(findings) == 1
    assert "critical" in findings[0]["detail"]


def test_cold_chain_breach_open_then_closed(engine: Engine) -> None:
    breach = make(engine, "cold_chain_breach", reference="CCB-X1")
    assert len(_run(engine, "cold-chain-breaches-open")) == 1
    engine.transition(ACTOR, "cold_chain_breach", breach["id"], "dismissed")
    assert _run(engine, "cold-chain-breaches-open") == []


def test_export_licence_expired_granted(engine: Engine) -> None:
    licence = make(engine, "export_licence", number="LIC-X1", valid_to="2027-01-31")
    engine.transition(ACTOR, "export_licence", licence["id"], "under_review")
    engine.transition(ACTOR, "export_licence", licence["id"], "granted")
    findings = _run(engine, "export-licences-expired-granted")
    assert len(findings) == 1
    assert "LIC-X1" in findings[0]["detail"]


def test_credit_hold_past_review(engine: Engine) -> None:
    make(engine, "credit_hold", reference="CH-X1", review_on="2027-03-01")
    make(engine, "credit_hold", reference="CH-X2", review_on="2027-04-01")
    findings = _run(engine, "credit-holds-past-review")
    assert len(findings) == 1
    assert "CH-X1" in findings[0]["detail"]


def test_fx_deal_unsettled_past_value(engine: Engine) -> None:
    deal = make(engine, "fx_deal", reference="FX-X1", value_on="2027-03-10")
    engine.transition(ACTOR, "fx_deal", deal["id"], "booked")
    assert len(_run(engine, "fx-deals-unsettled-past-value")) == 1
    engine.transition(ACTOR, "fx_deal", deal["id"], "settled")
    assert _run(engine, "fx-deals-unsettled-past-value") == []


def test_onboarding_case_stale_after_30_days(engine: Engine) -> None:
    make(engine, "onboarding_case", reference="OB-X1", opened_on="2027-01-01")
    make(engine, "onboarding_case", reference="OB-X2", opened_on="2027-03-01")
    findings = _run(engine, "onboarding-cases-stale")
    assert len(findings) == 1
    assert "OB-X1" in findings[0]["detail"]


def test_lease_expired_active(engine: Engine) -> None:
    lease = make(engine, "lease_agreement", reference="LS-X1", ends_on="2027-02-28")
    engine.transition(ACTOR, "lease_agreement", lease["id"], "signed")
    engine.transition(ACTOR, "lease_agreement", lease["id"], "active")
    assert len(_run(engine, "leases-expired-active")) == 1


def test_fumigation_overdue(engine: Engine) -> None:
    make(engine, "fumigation_order", reference="FUM-X1", treatment_on="2027-03-01")
    make(engine, "fumigation_order", reference="FUM-X2", treatment_on="2027-03-20")
    findings = _run(engine, "fumigation-overdue")
    assert len(findings) == 1
    assert "FUM-X1" in findings[0]["detail"]
