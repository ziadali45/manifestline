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
        due = engine.rows_due(
            actor, "rate_quote", "valid_until", today.isoformat(), state="sent", exclusive=True
        )
        for quote in due:
            engine.transition(actor, "rate_quote", str(quote["id"]), "expired")
            expired.append(str(quote["id"]))
    return expired


def flag_overdue_invoices(engine: Engine, actor: str, *, today: date) -> list[str]:
    flagged: list[str] = []
    with engine.store.transaction():
        for state in ("issued", "part_paid"):
            due = engine.rows_due(
                actor, "invoice", "due_on", today.isoformat(), state=state, exclusive=True
            )
            for invoice in due:
                engine.transition(actor, "invoice", str(invoice["id"]), "overdue")
                flagged.append(str(invoice["id"]))
    return flagged


def miss_milestones(engine: Engine, actor: str, *, today: date) -> list[str]:
    missed: list[str] = []
    with engine.store.transaction():
        due = engine.rows_due(
            actor, "milestone", "expected_on", today.isoformat(), state="expected", exclusive=True
        )
        for milestone in due:
            engine.transition(actor, "milestone", str(milestone["id"]), "missed")
            missed.append(str(milestone["id"]))
    return missed


def expire_permits(engine: Engine, actor: str, *, today: date) -> list[str]:
    expired: list[str] = []
    with engine.store.transaction():
        due = engine.rows_due(
            actor, "permit", "expires_on", today.isoformat(), state="granted", exclusive=True
        )
        for permit in due:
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
