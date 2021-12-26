"""Idempotent sweeps: expire quotes, flag overdue invoices, miss milestones.

Each sweep transitions only records still in the source state, so
running a sweep twice changes nothing the second time.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine


def expire_quotes(engine: Engine, actor: str, *, today: date) -> list[str]:
    expired: list[str] = []
    with engine.store.transaction():
        for quote in engine.list_rows(actor, "rate_quote", {"state": "sent"}):
            valid = quote.get("valid_until")
            if valid and date.fromisoformat(str(valid)) < today:
                engine.transition(actor, "rate_quote", str(quote["id"]), "expired")
                expired.append(str(quote["id"]))
    return expired


def flag_overdue_invoices(engine: Engine, actor: str, *, today: date) -> list[str]:
    flagged: list[str] = []
    with engine.store.transaction():
        for invoice in engine.list_rows(actor, "invoice"):
            due = invoice.get("due_on")
            if (
                invoice["state"] in {"issued", "part_paid"}
                and due
                and date.fromisoformat(str(due)) < today
            ):
                engine.transition(actor, "invoice", str(invoice["id"]), "overdue")
                flagged.append(str(invoice["id"]))
    return flagged


def miss_milestones(engine: Engine, actor: str, *, today: date) -> list[str]:
    missed: list[str] = []
    with engine.store.transaction():
        for milestone in engine.list_rows(actor, "milestone", {"state": "expected"}):
            expected = milestone.get("expected_on")
            if expected and date.fromisoformat(str(expected)) < today:
                engine.transition(actor, "milestone", str(milestone["id"]), "missed")
                missed.append(str(milestone["id"]))
    return missed


def expire_permits(engine: Engine, actor: str, *, today: date) -> list[str]:
    expired: list[str] = []
    with engine.store.transaction():
        for permit in engine.list_rows(actor, "permit", {"state": "granted"}):
            expires = permit.get("expires_on")
            if expires and date.fromisoformat(str(expires)) < today:
                engine.transition(actor, "permit", str(permit["id"]), "expired")
                expired.append(str(permit["id"]))
    return expired


def run_all(engine: Engine, actor: str, *, today: date) -> dict[str, Any]:
    return {
        "expired_quotes": expire_quotes(engine, actor, today=today),
        "overdue_invoices": flag_overdue_invoices(engine, actor, today=today),
        "missed_milestones": miss_milestones(engine, actor, today=today),
        "expired_permits": expire_permits(engine, actor, today=today),
    }
