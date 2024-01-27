"""Quality services: projects, quality, digital integrations, finance ops."""

from __future__ import annotations

from datetime import date

from manifestline.engine import Engine
from manifestline.errors import refuse
from manifestline.store import Row


def approve_heavy_lift(engine: Engine, actor: str, lift_id: str) -> Row:
    """Approve a heavy lift only within declared crane capacity."""
    with engine.store.transaction():
        lift = engine.get(actor, "heavy_lift", lift_id)
        if lift["state"] != "planned":
            raise refuse("state_conflict", f"heavy lift is {lift['state']}")
        capacity = lift.get("crane_capacity_grams")
        if capacity is not None and int(lift["weight_grams"]) > int(capacity):
            raise refuse("state_conflict", "lift weight exceeds crane capacity")
        permits = engine.list_rows(
            actor, "lifting_permit", {"heavy_lift": lift_id, "state": "granted"}
        )
        if not permits:
            raise refuse("state_conflict", "no granted lifting permit")
        return engine.transition(actor, "heavy_lift", lift_id, "approved")


def project_cost_total(engine: Engine, actor: str, project_id: str) -> dict[str, int]:
    by_state = engine.group_totals(
        actor, "project_cost", "state", "amount_cents", filters={"project_cargo": project_id}
    )
    approved = by_state.get("approved", 0) + by_state.get("invoiced", 0)
    draft = by_state.get("draft", 0)
    return {"approved_cents": approved, "draft_cents": draft, "total_cents": approved + draft}


def close_nonconformance(engine: Engine, actor: str, record_id: str) -> Row:
    with engine.store.transaction():
        record = engine.get(actor, "nonconformance", record_id)
        if record["state"] != "corrected":
            raise refuse("state_conflict", f"nonconformance is {record['state']}, not corrected")
        return engine.transition(actor, "nonconformance", record_id, "closed")


def supplier_score(engine: Engine, actor: str, supplier_name: str) -> dict[str, int | None]:
    filters = {"supplier_name": supplier_name}
    totals = engine.field_totals(actor, "supplier_evaluation", ("score_bp",), filters=filters)
    _low, _high, scored_count = engine.field_extremes(
        actor, "supplier_evaluation", "score_bp", filters=filters
    )
    evaluations = engine.count_filtered(actor, "supplier_evaluation", filters)
    latest = engine.latest_row(actor, "supplier_evaluation", filters)
    return {
        "evaluations": evaluations,
        "average_score_bp": (totals["score_bp"] // scored_count) if scored_count else None,
        "latest_score_bp": int(latest["score_bp"]) if latest and latest.get("score_bp") else None,
    }


def record_sync_run(
    engine: Engine,
    actor: str,
    integration_id: str,
    records: int,
    errors: int,
    *,
    started_on: str,
) -> Row:
    """Record a sync run; errors make it partial, never silent success."""
    if records < 0 or errors < 0:
        raise refuse("bad_value", "records/errors cannot be negative")
    if errors > records:
        raise refuse("bad_value", "errors cannot exceed records")
    with engine.store.transaction():
        integration = engine.get(actor, "integration", integration_id)
        if integration["state"] != "active":
            raise refuse("state_conflict", f"integration is {integration['state']}, not active")
        run = engine.create(
            actor,
            "sync_run",
            {
                "integration": integration_id,
                "started_on": started_on,
                "records": records,
                "errors": errors,
            },
        )
        target = "partial" if errors else "completed"
        return engine.transition(actor, "sync_run", str(run["id"]), target)


def post_accrual(engine: Engine, actor: str, accrual_id: str) -> Row:
    with engine.store.transaction():
        accrual = engine.get(actor, "accrual", accrual_id)
        if accrual["state"] != "draft":
            raise refuse("state_conflict", f"accrual is {accrual['state']}")
        return engine.transition(actor, "accrual", accrual_id, "posted")


def approve_write_off(engine: Engine, actor: str, write_off_id: str) -> Row:
    """Approve a write-off only against an overdue/part-paid invoice."""
    with engine.store.transaction():
        write_off = engine.get(actor, "write_off", write_off_id)
        if write_off["state"] != "requested":
            raise refuse("state_conflict", f"write-off is {write_off['state']}")
        invoice_id = write_off.get("invoice")
        if invoice_id:
            invoice = engine.get(actor, "invoice", str(invoice_id))
            if invoice["state"] not in {"overdue", "part_paid"}:
                raise refuse(
                    "state_conflict",
                    f"invoice is {invoice['state']}; write-off needs overdue/part_paid",
                )
            outstanding = int(invoice["total_cents"] or 0) - int(invoice["paid_cents"] or 0)
            if int(write_off["amount_cents"]) > outstanding:
                raise refuse("state_conflict", "write-off exceeds outstanding balance")
        return engine.transition(actor, "write_off", write_off_id, "approved")


def budget_variance(engine: Engine, actor: str, budget_id: str) -> dict[str, int | None]:
    budget = engine.get(actor, "budget", budget_id)
    accruals = engine.list_rows(actor, "accrual", {"period_label": budget["period_label"]})
    posted = sum(int(a["amount_cents"]) for a in accruals if a["state"] in {"posted", "settled"})
    return {
        "budget_cents": int(budget["amount_cents"]),
        "posted_accrual_cents": posted,
        "variance_cents": int(budget["amount_cents"]) - posted,
    }


def edi_backlog(engine: Engine, actor: str, *, today: date) -> dict[str, int]:
    queued = engine.list_rows(actor, "edi_message", {"state": "queued"})
    rejected = engine.list_rows(actor, "edi_message", {"state": "rejected"})
    return {
        "queued": len(queued),
        "rejected": len(rejected),
        "as_of": int(today.strftime("%Y%m%d")),
    }
