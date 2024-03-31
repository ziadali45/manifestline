"""Analytics Round6C analytics over round-6 freight areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def chassis_pooling_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Chassis pool agreements by model, unit availability and inspections."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "chassis_pool_agreement", ("chassis_count", "freight_cents"), (), ("cancelled",)
    )
    inspections = q.count("chassis_pool_inspection")
    available = q.totals("chassis_pool_unit", ("axle_count",), ("available",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "agreements_by_state": q.count("chassis_pool_agreement"),
        "agreements_by_pool_model": q.count("chassis_pool_agreement", "pool_model"),
        "chassis_count": loads["chassis_count"],
        "freight_cents": loads["freight_cents"],
        "units_by_state": q.count("chassis_pool_unit"),
        "available_axle_count": available["axle_count"],
        "inspections_by_state": inspections,
        "inspection_pass_bp": ratio_bp(passed, passed + failed),
        "billing_cents_by_state": q.group(
            "chassis_pool_billing", "state", "billing_cents", ("issued", "paid")
        ),
    }


def inland_container_depot_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Depot consignments by container kind, lifts and customs holds."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "inland_depot_consignment", ("container_count", "freight_cents"), (), ("cancelled",)
    )
    holds = q.count("inland_depot_customs_hold")
    completed = q.totals("inland_depot_lift", ("lift_count",), ("completed",))
    cleared, seized = holds.get("cleared", 0), holds.get("seized", 0)
    return {
        "consignments_by_state": q.count("inland_depot_consignment"),
        "consignments_by_container_kind": q.count("inland_depot_consignment", "container_kind"),
        "container_count": loads["container_count"],
        "freight_cents": loads["freight_cents"],
        "lifts_by_state": q.count("inland_depot_lift"),
        "completed_lift_count": completed["lift_count"],
        "customs_holds_by_state": holds,
        "customs_clearance_bp": ratio_bp(cleared, cleared + seized),
        "storage_cents_by_state": q.group(
            "inland_depot_storage_invoice", "state", "storage_cents", ("issued", "paid")
        ),
    }


def dry_dock_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Dry dock bookings by vessel kind, hull surveys and coating runs."""
    q = _Scope(engine, actor)
    loads = q.totals("drydock_booking", ("displacement_grams", "freight_cents"), (), ("cancelled",))
    surveys = q.count("drydock_hull_survey")
    cured = q.totals("drydock_coating_run", ("panel_count",), ("cured",))
    passed, failed = surveys.get("passed", 0), surveys.get("failed", 0)
    return {
        "bookings_by_state": q.count("drydock_booking"),
        "bookings_by_vessel_kind": q.count("drydock_booking", "vessel_kind"),
        "displacement_grams": loads["displacement_grams"],
        "freight_cents": loads["freight_cents"],
        "coating_runs_by_state": q.count("drydock_coating_run"),
        "cured_panel_count": cured["panel_count"],
        "hull_surveys_by_state": surveys,
        "hull_survey_pass_bp": ratio_bp(passed, passed + failed),
        "discharge_grams_by_state": q.group(
            "drydock_ballast_discharge",
            "state",
            "discharge_grams",
            ("treated", "discharged"),
        ),
    }


def vessel_chartering_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Charter fixtures by kind, hire statements and redelivery surveys."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "vessel_charter_fixture", ("deadweight_grams", "freight_cents"), (), ("cancelled",)
    )
    surveys = q.count("vessel_charter_redelivery_survey")
    paid = q.totals("vessel_charter_hire_statement", ("hire_day_count",), ("paid",))
    passed, failed = surveys.get("passed", 0), surveys.get("failed", 0)
    return {
        "fixtures_by_state": q.count("vessel_charter_fixture"),
        "fixtures_by_charter_kind": q.count("vessel_charter_fixture", "charter_kind"),
        "deadweight_grams": loads["deadweight_grams"],
        "freight_cents": loads["freight_cents"],
        "hire_statements_by_state": q.count("vessel_charter_hire_statement"),
        "paid_hire_day_count": paid["hire_day_count"],
        "redelivery_surveys_by_state": surveys,
        "redelivery_pass_bp": ratio_bp(passed, passed + failed),
        "offhire_cents_by_cause": q.group(
            "vessel_charter_offhire_event",
            "cause",
            "offhire_cents",
            ("agreed", "credited"),
        ),
    }
