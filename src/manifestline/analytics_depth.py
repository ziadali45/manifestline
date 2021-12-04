"""Depth analytics: quote funnel, payload safety, duty variance."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.validation import ratio_bp


def quote_funnel_by_mode(engine: Engine, actor: str) -> list[dict[str, Any]]:
    """Quote counts and win rate per transport mode."""
    by_mode: dict[str, dict[str, int]] = {}
    for quote in engine.list_rows(actor, "rate_quote"):
        mode = str(quote.get("mode") or "unknown")
        entry = by_mode.setdefault(
            mode, {"quotes": 0, "accepted": 0, "decided": 0, "value_cents": 0}
        )
        entry["quotes"] += 1
        entry["value_cents"] += int(quote["total_cents"] or 0)
        if quote["state"] == "accepted":
            entry["accepted"] += 1
        if quote["state"] in {"accepted", "expired", "rejected"}:
            entry["decided"] += 1
    rows: list[dict[str, Any]] = []
    for mode in sorted(by_mode):
        entry = by_mode[mode]
        rows.append(
            {
                "mode": mode,
                **entry,
                "win_rate_bp": ratio_bp(entry["accepted"], entry["decided"]),
            }
        )
    return rows


def container_payload_safety(engine: Engine, actor: str) -> dict[str, Any]:
    """Containers whose shipment gross weight exceeds max payload."""
    shipments = {str(s["id"]): s for s in engine.list_rows(actor, "shipment")}
    overloaded = []
    checked = 0
    for container in engine.list_rows(actor, "container"):
        shipment = shipments.get(str(container.get("shipment")))
        payload = container.get("max_payload_grams")
        if shipment is None or payload is None:
            continue
        checked += 1
        gross = int(shipment["gross_grams"] or 0)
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
    line_totals: dict[str, int] = {}
    for line in engine.list_rows(actor, "declaration_line"):
        key = str(line["customs_declaration"])
        line_totals[key] = line_totals.get(key, 0) + int(line["value_cents"] or 0)
    rows: list[dict[str, Any]] = []
    for declaration in engine.list_rows(actor, "customs_declaration"):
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
    shipments = engine.list_rows(actor, "shipment")
    bookings = {str(b["id"]): b for b in engine.list_rows(actor, "booking")}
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
    by_kind: dict[str, dict[str, int]] = {}
    for charge in engine.list_rows(actor, "charge"):
        if charge["state"] == "waived":
            continue
        kind = str(charge.get("kind") or "unknown")
        entry = by_kind.setdefault(kind, {"charges": 0, "amount_cents": 0, "cost_cents": 0})
        entry["charges"] += 1
        entry["amount_cents"] += int(charge["amount_cents"] or 0)
        entry["cost_cents"] += int(charge["cost_cents"] or 0)
    rows: list[dict[str, Any]] = []
    for kind in sorted(by_kind):
        entry = by_kind[kind]
        rows.append(
            {
                "kind": kind,
                **entry,
                "margin_cents": entry["amount_cents"] - entry["cost_cents"],
                "margin_bp": ratio_bp(
                    entry["amount_cents"] - entry["cost_cents"], entry["amount_cents"]
                ),
            }
        )
    return rows


def assert_positive_horizon(horizon_days: int) -> int:
    if horizon_days < 0:
        raise refuse("bad_value", "horizon_days must not be negative")
    return horizon_days
