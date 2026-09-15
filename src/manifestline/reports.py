"""Reports: SQL-aggregated books over the catalogue.

Generic per-area reports derive from declarations; named reports add
freight-specific derivations. Renderers format only — every number is
computed here or in SQL, never in the CLI.
"""

from __future__ import annotations

import inspect
from collections.abc import Callable
from datetime import date
from importlib import import_module
from typing import Any, cast

from manifestline import catalog
from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.validation import format_cents, ratio_bp

ReportFunc = Callable[[Engine, str], dict[str, Any]]


def _area_report(area: str) -> ReportFunc:
    def run(engine: Engine, actor: str) -> dict[str, Any]:
        entities: dict[str, Any] = {}
        for entity in catalog.by_area(area):
            entry: dict[str, Any] = {
                "records": engine.count_filtered(actor, entity.name, {}),
                "by_state": engine.group_count(actor, entity.name, "state"),
            }
            if entity.money_field:
                total, known = engine.money_totals(actor, entity.name, entity.money_field)
                entry["money_field"] = entity.money_field
                entry["money_total"] = format_cents(total)
                entry["money_known"] = known
            entities[entity.name] = entry
        return {"area": area, "entities": entities}

    return run


def shipments_by_mode(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_mode": engine.group_count(actor, "shipment", "mode")}


def shipments_by_state(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_state": engine.group_count(actor, "shipment", "state")}


def bookings_by_mode(engine: Engine, actor: str) -> dict[str, Any]:
    return {"by_mode": engine.group_count(actor, "booking", "mode")}


def invoice_ageing(engine: Engine, actor: str) -> dict[str, Any]:
    counts = engine.group_count(actor, "invoice", "state")
    buckets = {
        state: counts.get(state, 0) for state in ("draft", "issued", "part_paid", "overdue", "paid")
    }
    totals = engine.field_totals(
        actor,
        "invoice",
        ("total_cents", "paid_cents"),
        include_states=("issued", "part_paid", "overdue"),
    )
    outstanding = totals["total_cents"] - totals["paid_cents"]
    return {
        "buckets": buckets,
        "outstanding": format_cents(outstanding),
        "outstanding_cents": outstanding,
    }


def charge_mix(engine: Engine, actor: str) -> dict[str, Any]:
    by_kind = engine.group_totals(
        actor, "charge", "kind", "amount_cents", exclude_states=("waived",)
    )
    return {"by_kind_cents": by_kind, "total": format_cents(sum(by_kind.values()))}


def customs_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "declarations_by_state": engine.group_count(actor, "customs_declaration", "state"),
        "declarations_by_regime": engine.group_count(actor, "customs_declaration", "regime"),
        "exams_by_state": engine.group_count(actor, "customs_exam", "state"),
    }


def duty_collected(engine: Engine, actor: str) -> dict[str, Any]:
    duty, known = engine.money_totals(actor, "duty_assessment", "duty_cents")
    vat, _ = engine.money_totals(actor, "duty_assessment", "vat_cents")
    return {"duty": format_cents(duty), "vat": format_cents(vat), "assessments_known": known}


def screening_outcomes(engine: Engine, actor: str) -> dict[str, Any]:
    by_state = engine.group_count(actor, "screening_check", "state")
    total = sum(by_state.values())
    return {"by_state": by_state, "hit_rate_bp": ratio_bp(by_state.get("hit", 0), total)}


def exception_summary(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "by_kind": engine.group_count(actor, "exception_case", "kind"),
        "by_state": engine.group_count(actor, "exception_case", "state"),
    }


def carrier_mix(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "carriers_by_mode": engine.group_count(actor, "carrier", "mode"),
        "routes_by_state": engine.group_count(actor, "service_route", "state"),
    }


def document_status(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "documents_by_type": engine.group_count(actor, "document", "doc_type"),
        "checks_by_state": engine.group_count(actor, "document_check", "state"),
    }


def audit_summary(engine: Engine, actor: str) -> dict[str, Any]:
    engine.authorize_read(actor)
    return {"counts": engine.store.audit_counts()}


def catalogue_summary(engine: Engine, actor: str) -> dict[str, Any]:
    engine.authorize_read(actor)
    return {
        "areas": list(catalog.AREAS),
        "entities": len(catalog.ENTITIES),
        "records": sum(engine.store.counts(catalog.ENTITIES).values()),
    }


REGISTRY: dict[str, ReportFunc] = {
    **{f"area-{area}": _area_report(area) for area in catalog.AREAS},
    "shipments-by-mode": shipments_by_mode,
    "shipments-by-state": shipments_by_state,
    "bookings-by-mode": bookings_by_mode,
    "invoice-ageing": invoice_ageing,
    "charge-mix": charge_mix,
    "customs-pipeline": customs_pipeline,
    "duty-collected": duty_collected,
    "screening-outcomes": screening_outcomes,
    "exception-summary": exception_summary,
    "carrier-mix": carrier_mix,
    "document-status": document_status,
    "audit-summary": audit_summary,
    "catalogue-summary": catalogue_summary,
}


def run_report(engine: Engine, actor: str, name: str, *, today: date) -> dict[str, Any]:
    try:
        func = REGISTRY[name]
    except KeyError:
        raise refuse("bad_value", f"unknown report: {name!r}") from None
    with engine.read_seat(actor):
        if "today" in inspect.signature(func).parameters:
            return cast("Callable[..., dict[str, Any]]", func)(engine, actor, today=today)
        return func(engine, actor)


# Report modules derive from the catalogue areas: every area from
# reefer onward ships one, plus the trade and exceptions books. The
# leading core areas have no per-area report module.
_NO_REPORT_AREAS = frozenset(
    {
        "bookings",
        "carriers",
        "charges",
        "compliance",
        "customs",
        "digital",
        "documents",
        "finance_ops",
        "insurance",
        "parties",
        "portal",
        "pricing",
        "projects",
        "shipments",
        "staffing",
        "sustainability",
        "tracking",
        "trade_finance",
        "operations",
        "quality",
    }
)
_REPORT_MODULES = (
    "operations",
    "trade",
    "quality",
    "exceptions",
    *(area for area in catalog.AREAS if area not in _NO_REPORT_AREAS),
)
for _name in _REPORT_MODULES:
    REGISTRY.update(import_module(f"manifestline.reports_{_name}").REGISTRY)
