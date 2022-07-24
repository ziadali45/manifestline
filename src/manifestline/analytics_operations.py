"""Operations analytics: quote funnel, payload safety, duty variance."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def quote_funnel_by_mode(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Quote counts and win rate per transport mode."""
    quotes = engine.group_count(actor, "rate_quote", "mode")
    values = engine.group_totals(actor, "rate_quote", "mode", "total_cents")
    accepted = engine.group_count(actor, "rate_quote", "mode", include_states=("accepted",))
    decided = engine.group_count(
        actor, "rate_quote", "mode", include_states=("accepted", "expired", "rejected")
    )
    return [
        {
            "mode": mode,
            "quotes": quotes[mode],
            "accepted": accepted.get(mode, 0),
            "decided": decided.get(mode, 0),
            "value_cents": values.get(mode, 0),
            "win_rate_bp": ratio_bp(accepted.get(mode, 0), decided.get(mode, 0)),
        }
        for mode in sorted(quotes)
    ]


def container_payload_safety(engine: Engine, actor: str) -> dict[str, Any]:
    """Containers whose shipment gross weight exceeds max payload."""
    gross_by_id = {
        str(row["id"]): row["gross_grams"]
        for row in engine.project(actor, "shipment", ("id", "gross_grams"))
    }
    overloaded = []
    checked = 0
    for container in engine.project(
        actor, "container", ("id", "number", "shipment", "max_payload_grams")
    ):
        payload = container.get("max_payload_grams")
        if str(container.get("shipment")) not in gross_by_id or payload is None:
            continue
        checked += 1
        gross = int(gross_by_id[str(container["shipment"])] or 0)
        if gross > int(payload):
            overloaded.append(
                {
                    "container": container["id"],
                    "number": container["number"],
                    "gross_grams": gross,
                    "max_payload_grams": int(payload),
                    "excess_grams": gross - int(payload),
                }
            )
    return {"checked": checked, "overloaded": overloaded, "overloaded_count": len(overloaded)}


def duty_variance(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Declared customs value versus summed declaration lines, per declaration."""
    line_totals = engine.group_totals(
        actor, "declaration_line", "customs_declaration", "value_cents"
    )
    rows: list[dict[str, Any]] = []
    for declaration in engine.project(
        actor, "customs_declaration", ("id", "reference", "customs_value_cents")
    ):
        declared = declaration.get("customs_value_cents")
        lines_total = line_totals.get(str(declaration["id"]), 0)
        rows.append(
            {
                "declaration": declaration["id"],
                "reference": declaration["reference"],
                "declared_cents": int(declared) if declared is not None else None,
                "line_total_cents": lines_total,
                "variance_cents": (lines_total - int(declared)) if declared is not None else None,
            }
        )
    return sorted(rows, key=lambda item: str(item["reference"]))


def booking_lead_times(engine: Engine, actor: str) -> dict[str, Any]:
    """Days between booking readiness and shipment ETD, where both known."""
    shipments = engine.project(actor, "shipment", ("booking", "etd"))
    bookings = {str(row["id"]): row for row in engine.project(actor, "booking", ("id", "ready_on"))}
    leads: list[int] = []
    for shipment in shipments:
        booking = bookings.get(str(shipment.get("booking")))
        if booking is None:
            continue
        ready = booking.get("ready_on")
        etd = shipment.get("etd")
        if ready and etd:
            leads.append((date.fromisoformat(str(etd)) - date.fromisoformat(str(ready))).days)
    if not leads:
        return {"shipments": 0, "min_days": None, "max_days": None, "mean_days": None}
    return {
        "shipments": len(leads),
        "min_days": min(leads),
        "max_days": max(leads),
        "mean_days": sum(leads) // len(leads),
        "negative": sum(1 for lead in leads if lead < 0),
    }


def charge_mix(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Charge amount and cost by kind, excluding waived charges."""
    counts = engine.group_count(actor, "charge", "kind", exclude_states=("waived",))
    amounts = engine.group_totals(
        actor, "charge", "kind", "amount_cents", exclude_states=("waived",)
    )
    costs = engine.group_totals(actor, "charge", "kind", "cost_cents", exclude_states=("waived",))
    return [
        {
            "kind": kind,
            "charges": counts[kind],
            "amount_cents": amounts.get(kind, 0),
            "cost_cents": costs.get(kind, 0),
            "margin_cents": amounts.get(kind, 0) - costs.get(kind, 0),
            "margin_bp": ratio_bp(amounts.get(kind, 0) - costs.get(kind, 0), amounts.get(kind, 0)),
        }
        for kind in sorted(counts)
    ]
