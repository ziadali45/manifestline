"""Operations analytics: quote funnel, payload safety, duty variance."""

from __future__ import annotations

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
    rows = engine.joined_ref_rows(
        actor,
        "container",
        "shipment",
        "shipment",
        ("id", "number", "max_payload_grams"),
        ("gross_grams",),
    )
    overloaded = []
    checked = 0
    for container in rows:
        payload = container.get("max_payload_grams")
        if payload is None:
            continue
        checked += 1
        gross = int(container.get("ref_gross_grams") or 0)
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
    rows = engine.parent_child_totals(
        actor,
        "customs_declaration",
        "declaration_line",
        "customs_declaration",
        "value_cents",
        ("id", "reference", "customs_value_cents"),
        order_field="reference",
    )
    return [
        {
            "declaration": row["id"],
            "reference": row["reference"],
            "declared_cents": (
                int(row["customs_value_cents"])
                if row.get("customs_value_cents") is not None
                else None
            ),
            "line_total_cents": int(row["child_total"]),
            "variance_cents": (
                int(row["child_total"]) - int(row["customs_value_cents"])
                if row.get("customs_value_cents") is not None
                else None
            ),
        }
        for row in rows
    ]


def booking_lead_times(engine: Engine, actor: str) -> dict[str, Any]:
    """Days between booking readiness and shipment ETD, where both known."""
    stats = engine.joined_date_diff_stats(
        actor, "shipment", "booking", "booking", "etd", "ready_on"
    )
    count = int(stats["count"] or 0)
    if not count:
        return {"shipments": 0, "min_days": None, "max_days": None, "mean_days": None}
    return {
        "shipments": count,
        "min_days": stats["min"],
        "max_days": stats["max"],
        "mean_days": int(stats["total"] or 0) // count,
        "negative": stats["negative"],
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
