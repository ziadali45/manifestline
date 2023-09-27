"""Marine2 services: cross-record positions for the second marine set.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; Python only combines aggregated figures.
"""

from __future__ import annotations

from datetime import date
from types import SimpleNamespace
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp

_Fields = tuple[str, ...]


def _bound(engine: Engine, actor: str, field: str, pid: str) -> SimpleNamespace:
    """Aggregates and the parent row, bound to one parent record."""
    bound = {field: pid}

    def states(entity: str) -> dict[str, int]:
        return engine.group_count(actor, entity, "state", filters=bound)

    def totals(
        entity: str, fields: _Fields, inc: _Fields = (), exc: _Fields = ()
    ) -> dict[str, int]:
        return engine.field_totals(
            actor, entity, fields, include_states=inc, exclude_states=exc, filters=bound
        )

    def group(entity: str, group_field: str, sum_field: str) -> dict[str, int]:
        return engine.group_totals(actor, entity, group_field, sum_field, filters=bound)

    def due(entity: str, date_field: str, before: str, include: tuple[str, ...]) -> int:
        return engine.count_due(
            actor, entity, date_field, before, include_states=include, filters=bound
        )

    def project(entity: str, columns: tuple[str, ...]) -> list[dict[str, Any]]:
        return engine.project(actor, entity, columns, bound)

    return SimpleNamespace(
        states=states,
        totals=totals,
        group=group,
        due=due,
        project=project,
        row=engine.get(actor, field, pid),
    )


def offshore_supply_run_position(engine: Engine, actor: str, run_id: str) -> dict[str, Any]:
    """Cargo, crew and standby position for one offshore supply run."""
    q = _bound(engine, actor, "offshore_supply_run", run_id)
    cargo = q.states("platform_cargo_item")
    delivered = q.totals("platform_cargo_item", ("weight_grams", "value_cents"), ("delivered",))
    crew = q.totals("offshore_crew_transfer", ("passenger_count",), (), ("cancelled",))
    standby = q.totals("platform_standby_charge", ("amount_cents",), ("disputed",))
    return {
        "reference": q.row["reference"],
        "platform_name": q.row["platform_name"],
        "cargo_by_state": cargo,
        "delivery_bp": ratio_bp(cargo.get("delivered", 0), sum(cargo.values())),
        "delivered_weight_grams": delivered["weight_grams"],
        "delivered_value_cents": delivered["value_cents"],
        "crew_passengers": crew["passenger_count"],
        "disputed_standby_cents": standby["amount_cents"],
    }


def towage_job_position(
    engine: Engine, actor: str, job_id: str, *, today: date | None = None
) -> dict[str, Any]:
    """Dispatch, delay and invoice-collection position for one towage job."""
    q = _bound(engine, actor, "towage_job", job_id)
    dispatches = q.states("tug_dispatch")
    delays = q.totals("towage_delay", ("delay_minutes", "demurrage_cents"), ("accepted",))
    invoices = q.group("towage_invoice_line", "state", "amount_cents")
    overdue = q.due(
        "towage_invoice_line",
        "due_on",
        (today or date.today()).isoformat(),
        ("issued", "disputed"),
    )
    paid = invoices.get("paid", 0)
    owed = invoices.get("issued", 0) + invoices.get("disputed", 0)
    return {
        "reference": q.row["reference"],
        "tow_kind": q.row["tow_kind"],
        "released_dispatches": dispatches.get("released", 0),
        "accepted_delay_minutes": delays["delay_minutes"],
        "outstanding_cents": owed,
        "paid_cents": paid,
        "collection_bp": ratio_bp(paid, paid + owed),
        "overdue_invoice_lines": overdue,
    }


def pilotage_assignment_position(engine: Engine, actor: str, job_id: str) -> dict[str, Any]:
    """Boarding, delay and incident position for one pilotage assignment."""
    q = _bound(engine, actor, "pilotage_assignment", job_id)
    boardings = q.states("pilot_boarding")
    delays = q.totals("pilotage_delay", ("delay_minutes",), ("accepted",))
    incidents = q.states("pilot_incident_report")
    damage = q.totals(
        "pilot_incident_report", ("damage_cents",), ("filed", "reviewing", "escalated")
    )
    return {
        "reference": q.row["reference"],
        "port_name": q.row["port_name"],
        "boarded": boardings.get("boarded", 0),
        "aborted_boardings": boardings.get("aborted", 0),
        "boarding_bp": ratio_bp(boardings.get("boarded", 0), sum(boardings.values())),
        "accepted_delay_minutes": delays["delay_minutes"],
        "open_incidents": sum(incidents.get(s, 0) for s in ("filed", "reviewing", "escalated")),
        "open_damage_cents": damage["damage_cents"],
    }


def empty_repositioning_plan_position(engine: Engine, actor: str, plan_id: str) -> dict[str, Any]:
    """Move, slot and deficit position for one empty repositioning plan."""
    q = _bound(engine, actor, "empty_repositioning_plan", plan_id)
    moves = q.states("empty_container_move")
    arrived = q.totals("empty_container_move", ("haulage_cents",), ("arrived",))
    slots = q.totals(
        "repositioning_vessel_slot", ("slot_count",), ("confirmed", "loaded", "sailed")
    )
    rows = q.project("empty_container_move", ("container",))
    ids = [str(row["container"]) for row in rows if row["container"]]
    containers = engine.find_in(actor, "container", "id", ids) if ids else []
    by_state: dict[str, int] = {}
    for row in containers:
        by_state[str(row["state"])] = by_state.get(str(row["state"]), 0) + 1
    planned = int(q.row["container_count"] or 0)
    return {
        "reference": q.row["reference"],
        "planned_containers": planned,
        "arrived_moves": moves.get("arrived", 0),
        "arrival_bp": ratio_bp(moves.get("arrived", 0), planned),
        "arrived_haulage_cents": arrived["haulage_cents"],
        "committed_slots": slots["slot_count"],
        "containers_by_state": by_state,
    }


def pallet_pool_account_position(engine: Engine, actor: str, account_id: str) -> dict[str, Any]:
    """Issue, return, loss and hire position for one pallet pool account."""
    q = _bound(engine, actor, "pallet_pool_account", account_id)
    issued = q.totals("pallet_issue", ("issued_count",), ("delivered",))["issued_count"]
    returned = q.totals("pallet_return", ("returned_count",), ("credited",))
    losses = q.totals("pallet_loss_claim", ("lost_count",), ("settled", "written_off"))
    hire = q.totals("pallet_hire_invoice_line", ("amount_cents",), ("issued", "disputed"))
    return {
        "reference": q.row["reference"],
        "pallet_kind": q.row["pallet_kind"],
        "delivered_pallets": issued,
        "credited_returns": returned["returned_count"],
        "net_outstanding": issued - returned["returned_count"],
        "return_bp": ratio_bp(returned["returned_count"], issued),
        "loss_pallets": losses["lost_count"],
        "outstanding_hire_cents": hire["amount_cents"],
    }


def hazmat_consignment_position(engine: Engine, actor: str, load_id: str) -> dict[str, Any]:
    """Package-check, acceptance and emergency position for one hazmat load."""
    q = _bound(engine, actor, "hazmat_consignment", load_id)
    checks = q.states("hazmat_package_check")
    decided = q.totals(
        "hazmat_package_check", ("package_count", "defect_count"), ("passed", "failed")
    )
    acceptance = q.states("dg_acceptance_check")
    emergencies = q.states("dg_emergency_response")
    cleanup = q.totals("dg_emergency_response", ("cleanup_cents",), ("raised", "responding"))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "hazard_class": q.row["hazard_class"],
        "pass_bp": ratio_bp(passed, passed + failed),
        "decided_packages": decided["package_count"],
        "decided_defects": decided["defect_count"],
        "rejected_acceptances": acceptance.get("rejected", 0),
        "open_emergencies": emergencies.get("raised", 0) + emergencies.get("responding", 0),
        "open_cleanup_cents": cleanup["cleanup_cents"],
    }


def transit_declaration_position(engine: Engine, actor: str, declaration_id: str) -> dict[str, Any]:
    """Guarantee cover, seal, debt and discharge position for one declaration."""
    q = _bound(engine, actor, "transit_declaration", declaration_id)
    guarantee = q.totals("transit_guarantee", ("ceiling_cents",), ("issued",))
    debt = q.totals("transit_debt_notice", ("duty_cents",), ("raised", "notified", "appealed"))
    discharge = q.totals("transit_discharge_record", ("shortage_count",), (), ("presented",))
    duty = int(q.row["duty_at_risk_cents"] or 0)
    return {
        "reference": q.row["reference"],
        "procedure": q.row["procedure"],
        "duty_at_risk_cents": duty,
        "guarantee_ceiling_cents": guarantee["ceiling_cents"],
        "coverage_bp": ratio_bp(guarantee["ceiling_cents"], duty),
        "open_debt_duty_cents": debt["duty_cents"],
        "shortage_packages": discharge["shortage_count"],
    }


def ftz_admission_position(engine: Engine, actor: str, admission_id: str) -> dict[str, Any]:
    """Withdrawal, inventory and licence position for one FTZ admission."""
    q = _bound(engine, actor, "ftz_admission", admission_id)
    exported = q.totals("ftz_withdrawal_order", ("package_count", "duty_cents"), ("exported",))
    variance = q.totals("ftz_inventory_count", ("variance_packages",), ("discrepancy",))
    licences = q.project("ftz_operator_licence", ("state", "expires_on"))
    expiries = [
        str(row["expires_on"])
        for row in licences
        if row["expires_on"] and row["state"] in {"granted", "renewed"}
    ]
    admitted = int(q.row["package_count"] or 0)
    return {
        "reference": q.row["reference"],
        "zone_name": q.row["zone_name"],
        "admitted_packages": admitted,
        "exported_packages": exported["package_count"],
        "remaining_packages": admitted - exported["package_count"],
        "withdrawal_bp": ratio_bp(exported["package_count"], admitted),
        "variance_packages": variance["variance_packages"],
        "earliest_licence_expiry_on": min(expiries) if expiries else None,
    }


def ballast_water_plan_position(engine: Engine, actor: str, plan_id: str) -> dict[str, Any]:
    """Treatment, sampling and discharge position for one ballast plan."""
    q = _bound(engine, actor, "ballast_water_plan", plan_id)
    treatments = q.states("ballast_treatment_run")
    treated = q.totals("ballast_treatment_run", ("volume_cbm",), ("completed",))
    samples = q.states("ballast_sampling_record")
    discharge = q.totals("ballast_discharge_log", ("volume_cbm",), ("completed",))
    tanks = q.states("ballast_tank_inspection")
    compliant, non = samples.get("compliant", 0), samples.get("non_compliant", 0)
    return {
        "reference": q.row["reference"],
        "method": q.row["method"],
        "completed_treatments": treatments.get("completed", 0),
        "failed_treatments": treatments.get("failed", 0),
        "treated_volume_cbm": treated["volume_cbm"],
        "compliance_bp": ratio_bp(compliant, compliant + non),
        "discharged_volume_cbm": discharge["volume_cbm"],
        "defective_tanks": tanks.get("defective", 0),
    }


def crew_change_request_position(engine: Engine, actor: str, request_id: str) -> dict[str, Any]:
    """Visa, travel, medical and sign-off position for one crew change."""
    q = _bound(engine, actor, "crew_change_request", request_id)
    visas = q.states("crew_visa_application")
    travelled = q.totals("crew_travel_order", ("passenger_count",), ("travelled",))
    medicals = q.states("crew_medical_certificate")
    balance = q.totals("crew_sign_off_record", ("balance_cents",), ("repatriated",))
    granted, refused = visas.get("granted", 0), visas.get("refused", 0)
    return {
        "reference": q.row["reference"],
        "port_name": q.row["port_name"],
        "joining_count": q.row["joining_count"],
        "visa_grant_bp": ratio_bp(granted, granted + refused),
        "travelled_passengers": travelled["passenger_count"],
        "fit_medicals": medicals.get("fit", 0),
        "unfit_medicals": medicals.get("unfit", 0),
        "repatriation_balance_cents": balance["balance_cents"],
    }


def defence_consignment_position(engine: Engine, actor: str, load_id: str) -> dict[str, Any]:
    """Movement, escort, packing and receipt position for one defence load."""
    q = _bound(engine, actor, "defence_consignment", load_id)
    movements = q.states("defence_movement_order")
    escort = q.totals("defence_escort_plan", ("personnel_count",), ("deployed",))
    packing = q.states("defence_packing_inspection")
    routes = q.states("defence_route_clearance")
    receipts = q.totals(
        "defence_delivery_receipt", ("received_units", "shortage_units"), (), ("expected",)
    )
    passed, failed = packing.get("passed", 0), packing.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "cargo_category": q.row["cargo_category"],
        "classification": q.row["classification"],
        "completed_movements": movements.get("completed", 0),
        "escort_personnel": escort["personnel_count"],
        "packing_pass_bp": ratio_bp(passed, passed + failed),
        "blocked_routes": routes.get("blocked", 0),
        "shortage_bp": ratio_bp(receipts["shortage_units"], receipts["received_units"]),
    }
