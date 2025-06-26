"""Cross-record service outcomes."""

from datetime import date

import pytest

from conftest import ACTOR, make, make_invoice, make_shipment, make_shipper, refuses
from manifestline import services
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_confirm_booking(engine: Engine) -> None:
    booking = make(engine, "booking")
    confirmed = services.confirm_booking(engine, ACTOR, booking["id"])
    assert confirmed["state"] == "confirmed"
    with refuses("state_conflict"):
        services.confirm_booking(engine, ACTOR, booking["id"])


def test_accept_quote_expiry(engine: Engine) -> None:
    quote = make(engine, "rate_quote", valid_until="2027-01-01")
    engine.transition(ACTOR, "rate_quote", quote["id"], "sent")
    with pytest.raises(DomainError):
        services.accept_quote(engine, ACTOR, quote["id"], today=date(2027, 2, 1))
    accepted = services.accept_quote(engine, ACTOR, quote["id"], today=date(2026, 12, 27))
    assert accepted["state"] == "accepted"


def test_assess_duty(engine: Engine) -> None:
    declaration = make(engine, "customs_declaration", regime="export")
    engine.create(
        ACTOR,
        "declaration_line",
        {
            "customs_declaration": declaration["id"],
            "tariff_code": "0901",
            "description": "Coffee",
            "value_cents": 1_000_000,
            "duty_bp": 500,
        },
    )
    with pytest.raises(DomainError):
        services.assess_duty(engine, ACTOR, declaration["id"])
    engine.transition(ACTOR, "customs_declaration", declaration["id"], "submitted")
    assessment = services.assess_duty(engine, ACTOR, declaration["id"])
    assert assessment["duty_cents"] == 50_000
    assert assessment["vat_cents"] == 210_000  # 20% of value+duty
    with refuses("state_conflict"):
        services.assess_duty(engine, ACTOR, declaration["id"])


def test_issue_and_pay_invoice(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=240_000)
    issued = services.issue_invoice(engine, ACTOR, invoice["id"])
    assert issued["state"] == "issued"
    assert issued["total_cents"] == 240_000
    services.record_payment(
        engine, ACTOR, invoice["id"], 100_000, paid_on="2027-01-10", method="bank_transfer"
    )
    part = engine.get(ACTOR, "invoice", invoice["id"])
    assert part["state"] == "part_paid"
    assert part["paid_cents"] == 100_000
    services.record_payment(
        engine, ACTOR, invoice["id"], 140_000, paid_on="2027-01-20", method="bank_transfer"
    )
    paid = engine.get(ACTOR, "invoice", invoice["id"])
    assert paid["state"] == "paid"
    assert paid["paid_cents"] == 240_000
    with pytest.raises(DomainError):
        services.record_payment(
            engine, ACTOR, invoice["id"], 1, paid_on="2027-01-21", method="cash"
        )


def test_overpayment_refused_before_write(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=50_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    with pytest.raises(DomainError) as caught:
        services.record_payment(
            engine, ACTOR, invoice["id"], 50_001, paid_on="2027-01-10", method="cash"
        )
    assert caught.value.code == "overpayment"
    row = engine.get(ACTOR, "invoice", invoice["id"])
    assert row["state"] == "issued"
    assert not row["paid_cents"]
    assert engine.list_rows(ACTOR, "payment") == []


def test_screen_party_hit_and_clear(engine: Engine) -> None:
    clear = services.screen_party(engine, ACTOR, "Acme Exports", today=date(2026, 12, 27))
    assert clear["state"] == "clear"
    engine.create(ACTOR, "restricted_party", {"name": "Bad Actor Ltd", "reason": "sanctions"})
    hit = services.screen_party(engine, ACTOR, "bad actor ltd", today=date(2026, 12, 27))
    assert hit["state"] == "hit"
    hits = engine.list_rows(ACTOR, "sanction_hit", {"state": "open"})
    assert len(hits) == 1
    assert hits[0]["score_bp"] == 10000


def test_close_consolidation_requires_members(engine: Engine) -> None:
    consolidation = make(engine, "consolidation")
    with pytest.raises(DomainError):
        services.close_consolidation(engine, ACTOR, consolidation["id"])
    shipment = make_shipment(engine)
    engine.create(
        ACTOR,
        "consolidation_member",
        {
            "consolidation": consolidation["id"],
            "shipment": shipment["id"],
            "gross_grams": 500_000,
        },
    )
    closed = services.close_consolidation(engine, ACTOR, consolidation["id"])
    assert closed["state"] == "closed"


def test_advance_milestone_and_charge_total(engine: Engine) -> None:
    shipment = make_shipment(engine)
    milestone = engine.create(
        ACTOR,
        "milestone",
        {
            "shipment": shipment["id"],
            "kind": "departed",
            "expected_on": "2027-01-05",
        },
    )
    reached = services.advance_milestone(engine, ACTOR, milestone["id"], reached_on="2027-01-05")
    assert reached["state"] == "reached"
    assert reached["reached_on"] == "2027-01-05"
    engine.create(
        ACTOR, "charge", {"shipment": shipment["id"], "kind": "freight", "amount_cents": 100_000}
    )
    waived = engine.create(
        ACTOR, "charge", {"shipment": shipment["id"], "kind": "handling", "amount_cents": 5_000}
    )
    engine.transition(ACTOR, "charge", waived["id"], "approved")
    engine.transition(ACTOR, "charge", waived["id"], "invoiced")
    assert services.shipment_charge_total(engine, ACTOR, shipment["id"]) == 105_000


def test_credit_position(engine: Engine) -> None:
    invoice = make_invoice(engine, total_cents=300_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    account_id = invoice["client_account"]
    position = services.credit_position(engine, ACTOR, account_id)
    assert position["outstanding_cents"] == 300_000
    assert position["credit_limit_cents"] == 1_000_000
    assert position["headroom_cents"] == 700_000


def test_credit_position_unknown_limit(engine: Engine) -> None:
    shipper = make_shipper(engine)
    account = engine.create(
        ACTOR, "client_account", {"code": "ACC-X", "shipper": shipper["id"], "currency": "USD"}
    )
    position = services.credit_position(engine, ACTOR, account["id"])
    assert position["credit_limit_cents"] is None
    assert position["headroom_cents"] is None
    assert position["outstanding_cents"] == 0


def test_screen_party_token_match_scores_real_overlap(engine: Engine) -> None:
    engine.create(
        ACTOR, "restricted_party", {"name": "Bad Actor Shipping Ltd", "reason": "sanctions"}
    )
    # Word order and punctuation do not evade the list: 3/4 tokens overlap.
    hit = services.screen_party(engine, ACTOR, "Shipping, Bad Actor", today=date(2026, 12, 27))
    assert hit["state"] == "hit"
    hits = engine.list_rows(ACTOR, "sanction_hit", {"state": "open"})
    assert hits[0]["matched_name"] == "Bad Actor Shipping Ltd"
    assert hits[0]["score_bp"] == 7500
    # A shared generic suffix alone stays below the hit threshold.
    clear = services.screen_party(engine, ACTOR, "Good Faith Ltd", today=date(2026, 12, 27))
    assert clear["state"] == "clear"
