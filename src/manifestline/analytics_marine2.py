"""Marine2 analytics over offshore, towage, pilotage and allied areas."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


@dataclass(frozen=True)
class _Scope:
    """Engine aggregates bound to one actor."""

    engine: Engine
    actor: str

    def count(self, entity: str, field: str = "state") -> dict[str, int]:
        return self.engine.group_count(self.actor, entity, field)

    def totals(
        self,
        entity: str,
        fields: tuple[str, ...],
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.field_totals(
            self.actor, entity, fields, include_states=include, exclude_states=exclude
        )

    def group(
        self,
        entity: str,
        field: str,
        sum_field: str,
        include: tuple[str, ...] = (),
        exclude: tuple[str, ...] = (),
    ) -> dict[str, int]:
        return self.engine.group_totals(
            self.actor,
            entity,
            field,
            sum_field,
            include_states=include,
            exclude_states=exclude,
        )


def offshore_supply_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Supply runs, delivered cargo value and disputed standby exposure."""
    q = _Scope(engine, actor)
    cargo = q.count("platform_cargo_item")
    runs = q.totals(
        "offshore_supply_run", ("deck_cargo_grams", "charter_cents"), (), ("cancelled",)
    )
    standby = q.totals("platform_standby_charge", ("amount_cents",), ("disputed",))
    return {
        "runs_by_state": q.count("offshore_supply_run"),
        "runs_by_platform": q.count("offshore_supply_run", "platform_name"),
        "charter_cents": runs["charter_cents"],
        "cargo_by_state": cargo,
        "cargo_value_by_state": q.group("platform_cargo_item", "state", "value_cents"),
        "delivery_bp": ratio_bp(cargo.get("delivered", 0), sum(cargo.values())),
        "passengers_by_transfer_kind": q.group(
            "offshore_crew_transfer", "transfer_kind", "passenger_count", (), ("cancelled",)
        ),
        "disputed_standby_cents": standby["amount_cents"],
        "inspections_by_state": q.count("supply_vessel_inspection"),
    }


def towage_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Towage jobs by kind, accepted delay and invoice collection."""
    q = _Scope(engine, actor)
    invoices = q.group("towage_invoice_line", "state", "amount_cents")
    delays = q.totals("towage_delay", ("delay_minutes", "demurrage_cents"), ("accepted",))
    _low, max_pull, _known = engine.field_extremes(actor, "towage_job", "bollard_pull_tonnes")
    paid = invoices.get("paid", 0)
    owed = invoices.get("issued", 0) + invoices.get("disputed", 0)
    return {
        "jobs_by_state": q.count("towage_job"),
        "jobs_by_tow_kind": q.count("towage_job", "tow_kind"),
        "max_bollard_pull_tonnes": max_pull,
        "accepted_delay_minutes": delays["delay_minutes"],
        "delay_minutes_by_cause": q.group("towage_delay", "cause", "delay_minutes", ("accepted",)),
        "invoice_cents_by_state": invoices,
        "collection_bp": ratio_bp(paid, paid + owed),
        "wire_inspections_by_state": q.count("tow_wire_inspection"),
    }


def pilotage_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pilotage assignments by port, boardings, delays and open incidents."""
    q = _Scope(engine, actor)
    boardings = q.count("pilot_boarding")
    delays = q.totals("pilotage_delay", ("delay_minutes",), ("accepted",))
    damage = q.totals(
        "pilot_incident_report", ("damage_cents",), ("filed", "reviewing", "escalated")
    )
    fees = q.totals("pilotage_assignment", ("pilotage_cents",), (), ("cancelled",))
    return {
        "assignments_by_state": q.count("pilotage_assignment"),
        "assignments_by_port": q.count("pilotage_assignment", "port_name"),
        "pilotage_cents": fees["pilotage_cents"],
        "boardings_by_state": boardings,
        "boarding_bp": ratio_bp(boardings.get("boarded", 0), sum(boardings.values())),
        "accepted_delay_minutes": delays["delay_minutes"],
        "incidents_by_state": q.count("pilot_incident_report"),
        "open_damage_cents": damage["damage_cents"],
        "clearances_by_state": q.count("vessel_traffic_clearance"),
    }


def empty_repositioning_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Empty plans, move outcomes by equipment and committed vessel slots."""
    q = _Scope(engine, actor)
    moves = q.count("empty_container_move")
    plans = q.totals(
        "empty_repositioning_plan", ("container_count", "reposition_cents"), (), ("cancelled",)
    )
    slots = q.totals(
        "repositioning_vessel_slot", ("slot_count", "slot_cents"), ("confirmed", "loaded", "sailed")
    )
    forecast = q.totals("container_deficit_forecast", ("deficit_count",), ("published", "revised"))
    return {
        "plans_by_state": q.count("empty_repositioning_plan"),
        "planned_containers": plans["container_count"],
        "reposition_cents": plans["reposition_cents"],
        "moves_by_state": moves,
        "moves_by_equipment": q.count("empty_container_move", "equipment_kind"),
        "arrival_bp": ratio_bp(moves.get("arrived", 0), sum(moves.values())),
        "haulage_cents_by_state": q.group("empty_container_move", "state", "haulage_cents"),
        "committed_slots": slots["slot_count"],
        "forecast_deficit": forecast["deficit_count"],
    }


def pallet_pooling_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pallet accounts by kind, net outstanding stock and loss exposure."""
    q = _Scope(engine, actor)
    accounts = q.totals("pallet_pool_account", ("balance_count", "deposit_cents"), (), ("closed",))
    issued = q.totals("pallet_issue", ("issued_count",), ("delivered",))["issued_count"]
    returned = q.totals("pallet_return", ("returned_count", "damaged_count"), ("credited",))
    losses = q.totals(
        "pallet_loss_claim", ("lost_count", "claim_cents"), ("settled", "written_off")
    )
    hire = q.totals("pallet_hire_invoice_line", ("amount_cents",), ("issued", "disputed"))
    return {
        "accounts_by_state": q.count("pallet_pool_account"),
        "accounts_by_pallet_kind": q.count("pallet_pool_account", "pallet_kind"),
        "balance_count": accounts["balance_count"],
        "delivered_pallets": issued,
        "credited_returns": returned["returned_count"],
        "net_outstanding": issued - returned["returned_count"],
        "return_bp": ratio_bp(returned["returned_count"], issued),
        "loss_claim_cents": losses["claim_cents"],
        "outstanding_hire_cents": hire["amount_cents"],
    }


def dangerous_goods_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Hazmat consignments by class, check outcomes and open emergencies."""
    q = _Scope(engine, actor)
    checks = q.count("hazmat_package_check")
    loads = q.totals("hazmat_consignment", ("net_mass_grams", "freight_cents"), (), ("cancelled",))
    cleanup = q.totals("dg_emergency_response", ("cleanup_cents",), ("raised", "responding"))
    passed, failed = checks.get("passed", 0), checks.get("failed", 0)
    return {
        "consignments_by_state": q.count("hazmat_consignment"),
        "consignments_by_hazard_class": q.count("hazmat_consignment", "hazard_class"),
        "net_mass_grams": loads["net_mass_grams"],
        "freight_cents": loads["freight_cents"],
        "package_checks_by_state": checks,
        "pass_bp": ratio_bp(passed, passed + failed),
        "defects_by_package_type": q.group("hazmat_package_check", "package_type", "defect_count"),
        "acceptance_by_state": q.count("dg_acceptance_check"),
        "open_cleanup_cents": cleanup["cleanup_cents"],
    }


def customs_transit_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Transit declarations by procedure, guarantee cover and open debt."""
    q = _Scope(engine, actor)
    open_states = ("lodged", "accepted", "in_transit", "presented")
    declarations = q.totals("transit_declaration", ("duty_at_risk_cents",), open_states)
    guarantee = q.totals("transit_guarantee", ("ceiling_cents", "premium_cents"), ("issued",))
    debt = q.totals(
        "transit_debt_notice", ("duty_cents", "interest_cents"), ("raised", "notified", "appealed")
    )
    return {
        "declarations_by_state": q.count("transit_declaration"),
        "declarations_by_procedure": q.count("transit_declaration", "procedure"),
        "duty_at_risk_cents": declarations["duty_at_risk_cents"],
        "guarantee_ceiling_cents": guarantee["ceiling_cents"],
        "coverage_bp": ratio_bp(guarantee["ceiling_cents"], declarations["duty_at_risk_cents"]),
        "seal_checks_by_state": q.count("transit_seal_check"),
        "fine_cents_by_deviation_type": q.group(
            "transit_route_deviation", "deviation_type", "fine_cents", ("penalised",)
        ),
        "open_debt_duty_cents": debt["duty_cents"],
        "open_debt_interest_cents": debt["interest_cents"],
    }


def free_trade_zone_health(engine: Engine, actor: str) -> dict[str, Any]:
    """FTZ admissions by zone, exported packages and inventory variance."""
    q = _Scope(engine, actor)
    admissions = q.totals(
        "ftz_admission", ("package_count", "customs_value_cents"), (), ("cancelled", "withdrawn")
    )
    exported = q.totals("ftz_withdrawal_order", ("package_count", "duty_cents"), ("exported",))
    variance = q.totals("ftz_inventory_count", ("variance_packages",), ("discrepancy",))
    return {
        "admissions_by_state": q.count("ftz_admission"),
        "admissions_by_zone": q.count("ftz_admission", "zone_name"),
        "stored_packages": admissions["package_count"],
        "customs_value_cents": admissions["customs_value_cents"],
        "exported_packages": exported["package_count"],
        "export_duty_cents": exported["duty_cents"],
        "exports_by_destination": q.group(
            "ftz_withdrawal_order", "destination", "package_count", ("exported",)
        ),
        "variance_packages": variance["variance_packages"],
        "licences_by_state": q.count("ftz_operator_licence"),
    }


def ballast_water_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ballast plans by method, treatment volume and sample compliance."""
    q = _Scope(engine, actor)
    samples = q.count("ballast_sampling_record")
    treated = q.totals(
        "ballast_treatment_run", ("volume_cbm", "energy_kwh", "treatment_cents"), ("completed",)
    )
    capacity = q.totals("ballast_water_plan", ("capacity_cbm",), ("approved", "in_force"))
    compliant, non = samples.get("compliant", 0), samples.get("non_compliant", 0)
    return {
        "plans_by_state": q.count("ballast_water_plan"),
        "plans_by_method": q.count("ballast_water_plan", "method"),
        "capacity_cbm": capacity["capacity_cbm"],
        "treatments_by_state": q.count("ballast_treatment_run"),
        "treated_volume_cbm": treated["volume_cbm"],
        "treatment_cents": treated["treatment_cents"],
        "volume_by_system_type": q.group(
            "ballast_treatment_run", "system_type", "volume_cbm", ("completed",)
        ),
        "samples_by_state": samples,
        "compliance_bp": ratio_bp(compliant, compliant + non),
    }


def crew_change_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Crew changes by port, visa outcomes, travel and medical fitness."""
    q = _Scope(engine, actor)
    visas = q.count("crew_visa_application")
    requests = q.totals(
        "crew_change_request",
        ("joining_count", "leaving_count", "agency_cents"),
        (),
        ("cancelled",),
    )
    travelled = q.totals("crew_travel_order", ("passenger_count", "fare_cents"), ("travelled",))
    granted, refused = visas.get("granted", 0), visas.get("refused", 0)
    return {
        "requests_by_state": q.count("crew_change_request"),
        "requests_by_port": q.count("crew_change_request", "port_name"),
        "joining_count": requests["joining_count"],
        "leaving_count": requests["leaving_count"],
        "visas_by_state": visas,
        "visa_grant_bp": ratio_bp(granted, granted + refused),
        "travelled_passengers": travelled["passenger_count"],
        "fare_by_mode": q.group("crew_travel_order", "mode", "fare_cents", ("travelled",)),
        "medicals_by_state": q.count("crew_medical_certificate"),
    }


def defence_freight_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Defence consignments by category, packing outcomes and shortages."""
    q = _Scope(engine, actor)
    packing = q.count("defence_packing_inspection")
    loads = q.totals("defence_consignment", ("unit_count", "freight_cents"), (), ("cancelled",))
    receipts = q.totals(
        "defence_delivery_receipt", ("received_units", "shortage_units"), (), ("expected",)
    )
    passed, failed = packing.get("passed", 0), packing.get("failed", 0)
    return {
        "consignments_by_state": q.count("defence_consignment"),
        "consignments_by_category": q.count("defence_consignment", "cargo_category"),
        "unit_count": loads["unit_count"],
        "freight_cents": loads["freight_cents"],
        "packing_by_state": packing,
        "packing_pass_bp": ratio_bp(passed, passed + failed),
        "defects_by_standard": q.group("defence_packing_inspection", "standard", "defect_count"),
        "routes_by_state": q.count("defence_route_clearance"),
        "received_units": receipts["received_units"],
        "shortage_bp": ratio_bp(receipts["shortage_units"], receipts["received_units"]),
    }
