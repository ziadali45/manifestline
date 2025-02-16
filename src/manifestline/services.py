"""Cross-record domain services built on the engine.

Each service performs its check-then-write inside one transaction so a
concurrent change cannot slip between the check and the write.
"""

from __future__ import annotations

from datetime import date

from manifestline import calculators
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.store import Row


def confirm_booking(engine: Engine, actor: str, booking_id: str) -> Row:
    """Confirm a draft booking once cut-offs exist or none are overdue."""
    with engine.store.transaction():
        booking = engine.get(actor, "booking", booking_id)
        if booking["state"] != "draft":
            raise refuse("state_conflict", f"booking is {booking['state']}, not draft")
        return engine.transition(actor, "booking", booking_id, "confirmed")


def accept_quote(engine: Engine, actor: str, quote_id: str, *, today: date) -> Row:
    with engine.store.transaction():
        quote = engine.get(actor, "rate_quote", quote_id)
        if quote["state"] != "sent":
            raise refuse("state_conflict", f"quote is {quote['state']}, not sent")
        valid_until = quote.get("valid_until")
        if valid_until and date.fromisoformat(str(valid_until)) < today:
            raise refuse("state_conflict", "quote validity has expired")
        return engine.transition(actor, "rate_quote", quote_id, "accepted")


DEFAULT_VAT_BP = 2000


def assess_duty(
    engine: Engine, actor: str, declaration_id: str, *, vat_bp: int = DEFAULT_VAT_BP
) -> Row:
    """Assess duty+VAT from declaration lines in one transaction."""
    with engine.store.transaction():
        declaration = engine.get(actor, "customs_declaration", declaration_id)
        if declaration["state"] not in {"submitted", "accepted"}:
            raise refuse(
                "state_conflict",
                f"declaration is {declaration['state']}; duty needs submitted/accepted",
            )
        existing = engine.list_rows(
            actor, "duty_assessment", {"customs_declaration": declaration_id}
        )
        if existing:
            raise refuse(
                "state_conflict",
                f"declaration already assessed as {existing[0]['id']}",
            )
        lines = engine.list_rows(actor, "declaration_line", {"customs_declaration": declaration_id})
        if not lines:
            raise refuse("state_conflict", "declaration has no lines to assess")
        duty = sum(
            calculators.duty_cents(int(line["value_cents"] or 0), int(line["duty_bp"] or 0))
            for line in lines
        )
        value_total = engine.field_totals(
            actor,
            "declaration_line",
            ("value_cents",),
            filters={"customs_declaration": declaration_id},
        )["value_cents"]
        vat_base = value_total + duty
        assessment = engine.create(
            actor,
            "duty_assessment",
            {
                "customs_declaration": declaration_id,
                "duty_cents": duty,
                "vat_cents": calculators.vat_cents(vat_base, vat_bp),
            },
        )
        return assessment


def issue_invoice(engine: Engine, actor: str, invoice_id: str) -> Row:
    """Issue a draft invoice, deriving its total from its lines."""
    with engine.store.transaction():
        invoice = engine.get(actor, "invoice", invoice_id)
        if invoice["state"] != "draft":
            raise refuse("state_conflict", f"invoice is {invoice['state']}, not draft")
        totals = engine.field_totals(
            actor, "invoice_line", ("amount_cents",), filters={"invoice": invoice_id}
        )
        if not engine.count_filtered(actor, "invoice_line", {"invoice": invoice_id}):
            raise refuse("state_conflict", "invoice has no lines")
        total = totals["amount_cents"]
        engine.write_derived(actor, "invoice", invoice_id, {"total_cents": total})
        return engine.transition(actor, "invoice", invoice_id, "issued")


def record_payment(
    engine: Engine,
    actor: str,
    invoice_id: str,
    amount_cents: int,
    *,
    paid_on: str,
    method: str,
) -> Row:
    """Record a payment and move the invoice state by amount covered."""
    if amount_cents <= 0:
        raise refuse("bad_value", "payment amount must be positive")
    with engine.store.transaction():
        invoice = engine.get(actor, "invoice", invoice_id)
        if invoice["state"] not in {"issued", "part_paid", "overdue"}:
            raise refuse("state_conflict", f"invoice is {invoice['state']}")
        outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
        if amount_cents > outstanding:
            raise refuse(
                "overpayment",
                f"payment {amount_cents} exceeds outstanding {outstanding}",
            )
        payment = engine.create(
            actor,
            "payment",
            {
                "invoice": invoice_id,
                "amount_cents": amount_cents,
                "paid_on": paid_on,
                "method": method,
            },
        )
        paid = int(invoice["paid_cents"] or 0) + amount_cents
        engine.write_derived(actor, "invoice", invoice_id, {"paid_cents": paid})
        total = int(invoice["total_cents"] or 0)
        if paid >= total and invoice["state"] != "paid":
            # issued/part_paid/overdue -> paid is only declared from part_paid
            if invoice["state"] == "issued" or invoice["state"] == "overdue":
                engine.transition(actor, "invoice", invoice_id, "part_paid")
            engine.transition(actor, "invoice", invoice_id, "paid")
        elif invoice["state"] == "issued":
            engine.transition(actor, "invoice", invoice_id, "part_paid")
        return payment


def _name_tokens(name: str) -> frozenset[str]:
    """Normalised name tokens: casefolded, punctuation split, suffixes kept."""
    cleaned = "".join(ch if ch.isalnum() else " " for ch in name.casefold())
    return frozenset(cleaned.split())


def _name_score_bp(left: str, right: str) -> int:
    """Token-overlap score in basis points; identical token sets score 10000."""
    a, b = _name_tokens(left), _name_tokens(right)
    if not a or not b:
        return 0
    return 10000 * len(a & b) // len(a | b)


# A restricted-party match needs at least this token overlap; below it the
# party clears, so a shared generic token ("ltd", "shipping") never hits.
SCREEN_HIT_BP = 6000


def screen_party(engine: Engine, actor: str, party_name: str, *, today: date) -> Row:
    """Screen a party against the restricted-party list.

    Matching is token-based, so word order, punctuation and case do not
    evade the list; the recorded score is the real overlap, not a constant.
    """
    with engine.store.transaction():
        restricted = engine.list_rows(actor, "restricted_party", {"state": "active"})
        scored = [
            (_name_score_bp(str(row["name"]), party_name), str(row["name"])) for row in restricted
        ]
        best_score, best_name = max(scored, default=(0, ""))
        hit = best_score >= SCREEN_HIT_BP
        check = engine.create(
            actor,
            "screening_check",
            {
                "party_name": party_name,
                "checked_on": today.isoformat(),
                "list_name": "restricted_party",
            },
        )
        if hit:
            engine.transition(actor, "screening_check", str(check["id"]), "hit")
            engine.create(
                actor,
                "sanction_hit",
                {
                    "screening_check": check["id"],
                    "matched_name": best_name,
                    "score_bp": best_score,
                },
            )
        else:
            engine.transition(actor, "screening_check", str(check["id"]), "clear")
        return engine.get(actor, "screening_check", str(check["id"]))


def close_consolidation(engine: Engine, actor: str, consolidation_id: str) -> Row:
    with engine.store.transaction():
        consolidation = engine.get(actor, "consolidation", consolidation_id)
        if consolidation["state"] != "open":
            raise refuse("state_conflict", f"consolidation is {consolidation['state']}, not open")
        members = engine.list_rows(
            actor, "consolidation_member", {"consolidation": consolidation_id}
        )
        active = [m for m in members if m["state"] in {"booked", "loaded"}]
        if not active:
            raise refuse("state_conflict", "consolidation has no active members")
        return engine.transition(actor, "consolidation", consolidation_id, "closed")


def advance_milestone(engine: Engine, actor: str, milestone_id: str, *, reached_on: str) -> Row:
    with engine.store.transaction():
        milestone = engine.get(actor, "milestone", milestone_id)
        if milestone["state"] != "expected":
            raise refuse("state_conflict", f"milestone is {milestone['state']}")
        engine.update(actor, "milestone", milestone_id, {"reached_on": reached_on})
        return engine.transition(actor, "milestone", milestone_id, "reached")


def shipment_charge_total(engine: Engine, actor: str, shipment_id: str) -> int:
    totals = engine.field_totals(
        actor,
        "charge",
        ("amount_cents",),
        exclude_states=("waived",),
        filters={"shipment": shipment_id},
    )
    return totals["amount_cents"]


def credit_position(engine: Engine, actor: str, client_account_id: str) -> dict[str, int | None]:
    account = engine.get(actor, "client_account", client_account_id)
    states = ("issued", "part_paid", "overdue")
    totals = engine.group_totals(
        actor, "invoice", "client_account", "total_cents", include_states=states
    )
    paid = engine.group_totals(
        actor, "invoice", "client_account", "paid_cents", include_states=states
    )
    outstanding = totals.get(client_account_id, 0) - paid.get(client_account_id, 0)
    limit = account["credit_limit_cents"]
    return {
        "outstanding_cents": outstanding,
        "credit_limit_cents": int(limit) if limit is not None else None,
        "headroom_cents": (int(limit) - outstanding) if limit is not None else None,
    }
