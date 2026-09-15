"""Operations services: free time, landed cost, consolidation, dunning."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.validation import apply_bp, ratio_bp

# Tiered daily demurrage: (last day in tier or None, cents per day).
DEMURRAGE_TIERS: tuple[tuple[int | None, int], ...] = (
    (7, 7_500),
    (14, 12_500),
    (None, 20_000),
)


def free_time_charge(days_used: int, free_days: int) -> dict[str, int]:
    """Tiered demurrage/detention charge beyond the free-time allowance."""
    if days_used < 0 or free_days < 0:
        raise refuse("bad_value", "days must not be negative")
    chargeable = max(0, days_used - free_days)
    remaining = chargeable
    total = 0
    tier_start = 0
    for last_day, rate in DEMURRAGE_TIERS:
        if remaining <= 0:
            break
        width = remaining if last_day is None else min(remaining, last_day - tier_start)
        if width > 0:
            total += width * rate
            remaining -= width
        if last_day is not None:
            tier_start = last_day
    return {
        "days_used": days_used,
        "free_days": free_days,
        "chargeable_days": chargeable,
        "charge_cents": total,
    }


def detention_position(
    engine: Engine, actor: str, shipment_id: str, *, today: date, free_days: int = 7
) -> dict[str, Any]:
    """Free-time exposure for a shipment's containers since arrival."""
    engine.get(actor, "shipment", shipment_id)
    return detention_positions(engine, actor, [shipment_id], today=today, free_days=free_days)[0]


def detention_positions(
    engine: Engine, actor: str, shipment_ids: list[str], *, today: date, free_days: int = 7
) -> list[dict[str, Any]]:
    """Batched detention positions: two queries for any shipment count."""
    if not shipment_ids:
        return []
    shipments = {
        str(row["id"]): row for row in engine.find_in(actor, "shipment", "id", shipment_ids)
    }
    containers = engine.group_count_in(actor, "container", "shipment", shipment_ids)
    positions = []
    for shipment_id in shipment_ids:
        shipment = shipments[shipment_id]
        boxes = containers.get(shipment_id, 0)
        eta = shipment.get("eta")
        if not eta:
            positions.append(
                {
                    "shipment": shipment_id,
                    "containers": boxes,
                    "days_used": None,
                    "charge_cents": None,
                }
            )
            continue
        days_used = max(0, (today - date.fromisoformat(str(eta))).days)
        per_box = free_time_charge(days_used, free_days)
        positions.append(
            {
                "shipment": shipment_id,
                "containers": boxes,
                "days_used": days_used,
                "free_days": free_days,
                "chargeable_days": per_box["chargeable_days"],
                "charge_cents": per_box["charge_cents"] * boxes,
            }
        )
    return positions


def landed_cost(engine: Engine, actor: str, declaration_id: str) -> dict[str, Any]:
    """Customs value plus line duty for one declaration, exact cents."""
    declaration = engine.get(actor, "customs_declaration", declaration_id)
    lines = engine.project(
        actor,
        "declaration_line",
        ("value_cents", "duty_bp"),
        {"customs_declaration": declaration_id},
    )
    value = engine.field_totals(
        actor, "declaration_line", ("value_cents",), filters={"customs_declaration": declaration_id}
    )["value_cents"]
    duty = sum(apply_bp(int(line["value_cents"] or 0), int(line["duty_bp"] or 0)) for line in lines)
    declared = declaration.get("customs_value_cents")
    return {
        "declaration": declaration_id,
        "lines": len(lines),
        "line_value_cents": value,
        "declared_value_cents": int(declared) if declared is not None else None,
        "duty_cents": duty,
        "landed_cents": value + duty,
        "effective_duty_bp": ratio_bp(duty, value),
    }


def consolidation_utilisation(
    engine: Engine, actor: str, consolidation_id: str, *, capacity_grams: int
) -> dict[str, Any]:
    """Loaded weight/volume of a consolidation against a stated capacity."""
    if capacity_grams <= 0:
        raise refuse("bad_value", "capacity_grams must be positive")
    engine.get(actor, "consolidation", consolidation_id)
    members = engine.list_rows(actor, "consolidation_member", {"consolidation": consolidation_id})
    loaded = [m for m in members if m["state"] in {"loaded", "delivered"}]
    grams = sum(int(m["gross_grams"] or 0) for m in loaded)
    volume = sum(int(m["volume_mm3"] or 0) for m in loaded)
    return {
        "consolidation": consolidation_id,
        "members": len(members),
        "loaded_members": len(loaded),
        "gross_grams": grams,
        "volume_mm3": volume,
        "capacity_grams": capacity_grams,
        "utilisation_bp": ratio_bp(grams, capacity_grams),
        "over_capacity": grams > capacity_grams,
    }


def dunning_ladder(engine: Engine, actor: str, *, today: date) -> dict[str, Any]:
    """Overdue invoices grouped into dunning escalation stages."""
    stages: dict[str, dict[str, int]] = {
        "reminder": {"invoices": 0, "outstanding_cents": 0},
        "escalation": {"invoices": 0, "outstanding_cents": 0},
        "final_notice": {"invoices": 0, "outstanding_cents": 0},
    }
    due_invoices = [
        invoice
        for state in ("issued", "part_paid", "overdue")
        for invoice in engine.rows_due(
            actor, "invoice", "due_on", today.isoformat(), state=state, exclusive=True
        )
    ]
    for invoice in due_invoices:
        due = invoice["due_on"]
        days = (today - date.fromisoformat(str(due))).days
        if days <= 0:
            continue
        outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
        if outstanding <= 0:
            continue
        stage = "reminder" if days <= 14 else "escalation" if days <= 45 else "final_notice"
        stages[stage]["invoices"] += 1
        stages[stage]["outstanding_cents"] += outstanding
    return {"today": today.isoformat(), "stages": stages}


def milestone_forecast(
    engine: Engine, actor: str, *, today: date, horizon_days: int = 14
) -> dict[str, Any]:
    """Expected milestones falling due inside the horizon, by kind."""
    if horizon_days < 0:
        raise refuse("bad_value", "horizon_days must not be negative")
    by_kind: dict[str, int] = {}
    overdue = 0
    for milestone in engine.project(
        actor, "milestone", ("kind", "expected_on"), {"state": "expected"}
    ):
        expected = milestone.get("expected_on")
        if not expected:
            continue
        delta = (date.fromisoformat(str(expected)) - today).days
        if delta < 0:
            overdue += 1
        elif delta <= horizon_days:
            kind = str(milestone["kind"])
            by_kind[kind] = by_kind.get(kind, 0) + 1
    return {
        "today": today.isoformat(),
        "horizon_days": horizon_days,
        "due_by_kind": by_kind,
        "due_total": sum(by_kind.values()),
        "already_overdue": overdue,
    }
