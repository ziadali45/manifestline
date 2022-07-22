"""Additional freight reports: free time, dunning, lanes, carriers."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline import analytics, analytics_operations, services_operations
from manifestline.engine import Engine
from manifestline.validation import format_cents


def detention_book(engine: Engine, actor: str, *, today: date | None = None) -> dict[str, Any]:
    """Container states plus shipments past ETA still not delivered."""
    today = today or date.today()
    exposed = []
    for shipment in engine.project(actor, "shipment", ("id", "state", "eta")):
        if shipment["state"] in {"delivered", "closed"}:
            continue
        eta = shipment.get("eta")
        if eta and date.fromisoformat(str(eta)) < today:
            position = services_operations.detention_position(
                engine, actor, str(shipment["id"]), today=today
            )
            exposed.append(position)
    total = sum(int(item["charge_cents"] or 0) for item in exposed)
    return {
        "containers_by_state": engine.group_count(actor, "container", "state"),
        "exposed_shipments": exposed,
        "exposure_cents": total,
        "exposure": format_cents(total),
    }


def dunning_book(engine: Engine, actor: str, *, today: date | None = None) -> dict[str, Any]:
    ladder = services_operations.dunning_ladder(engine, actor, today=today or date.today())
    stages = ladder["stages"]
    total = sum(int(stage["outstanding_cents"]) for stage in stages.values())
    return {
        "stages": stages,
        "outstanding_cents": total,
        "outstanding": format_cents(total),
        "invoices_by_state": engine.group_count(actor, "invoice", "state"),
    }


def lane_book(engine: Engine, actor: str) -> dict[str, Any]:
    lanes = analytics.lane_performance(engine, actor)
    return {
        "lanes": lanes,
        "lane_count": len(lanes),
        "revenue_cents": sum(int(lane["revenue_cents"]) for lane in lanes),
    }


def carrier_book(engine: Engine, actor: str) -> dict[str, Any]:
    carriers = analytics.carrier_scorecard(engine, actor)
    return {
        "carriers": carriers,
        "carrier_count": len(carriers),
        "legs": sum(int(carrier["legs"]) for carrier in carriers),
    }


def milestone_book(engine: Engine, actor: str, *, today: date | None = None) -> dict[str, Any]:
    forecast = services_operations.milestone_forecast(engine, actor, today=today or date.today())
    return {
        "by_state": engine.group_count(actor, "milestone", "state"),
        "by_kind": engine.group_count(actor, "milestone", "kind"),
        "forecast": forecast,
    }


def quote_funnel_book(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_mode": analytics_operations.quote_funnel_by_mode(engine, actor)}


def payload_safety_book(engine: Engine, actor: str) -> dict[str, Any]:
    return analytics_operations.container_payload_safety(engine, actor)


def duty_variance_book(engine: Engine, actor: str) -> dict[str, Any]:
    rows = analytics_operations.duty_variance(engine, actor)
    return {"declarations": rows, "declaration_count": len(rows)}


def charge_mix_book(engine: Engine, actor: str) -> dict[str, Any]:
    rows = analytics_operations.charge_mix(engine, actor)
    return {"by_kind": rows, "kind_count": len(rows)}


REGISTRY: dict[str, Any] = {
    "quote-funnel-book": quote_funnel_book,
    "payload-safety-book": payload_safety_book,
    "duty-variance-book": duty_variance_book,
    "charge-mix-book": charge_mix_book,
    "detention-book": detention_book,
    "dunning-book": dunning_book,
    "lane-book": lane_book,
    "carrier-book": carrier_book,
    "milestone-book": milestone_book,
}
