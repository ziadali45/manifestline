"""Analytics SpecialistC analytics over specialist freight areas."""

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


def port_state_control_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Port state inspections by regime, detentions and reinspection outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "port_state_inspection",
        ("inspector_count", "freight_cents"),
        (),
        ("cancelled",),
    )
    reinspections = q.count("port_state_reinspection")
    lifted = q.totals("port_state_detention_order", ("detention_days",), ("lifted",))
    passed, failed = reinspections.get("passed", 0), reinspections.get("failed", 0)
    return {
        "inspections_by_state": q.count("port_state_inspection"),
        "inspections_by_regime": q.count("port_state_inspection", "regime"),
        "inspector_count": loads["inspector_count"],
        "freight_cents": loads["freight_cents"],
        "reinspections_by_state": reinspections,
        "reinspection_pass_bp": ratio_bp(passed, passed + failed),
        "lifted_detention_days": lifted["detention_days"],
        "rectification_cents_by_category": q.group(
            "port_state_deficiency",
            "category",
            "rectification_cents",
            ("verified",),
        ),
        "certificate_checks_by_kind": q.count("port_state_certificate_check", "certificate_kind"),
    }


def oil_spill_response_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Oil spill incidents by oil kind, skimming recovery and wildlife outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals("oil_spill_incident", ("spill_grams", "freight_cents"), (), ("cancelled",))
    rescues = q.count("oil_spill_wildlife_rescue")
    recovered = q.totals("oil_spill_skimmer_run", ("recovered_grams",), ("completed",))
    released, died = rescues.get("released", 0), rescues.get("died", 0)
    return {
        "incidents_by_state": q.count("oil_spill_incident"),
        "incidents_by_oil_kind": q.count("oil_spill_incident", "oil_kind"),
        "spill_grams": loads["spill_grams"],
        "freight_cents": loads["freight_cents"],
        "wildlife_rescues_by_state": rescues,
        "wildlife_release_bp": ratio_bp(released, released + died),
        "recovered_grams": recovered["recovered_grams"],
        "disposed_waste_grams_by_kind": q.group(
            "oil_spill_waste_disposal",
            "waste_kind",
            "waste_grams",
            ("disposed",),
        ),
        "claims_by_kind": q.count("oil_spill_claim", "claim_kind"),
    }


def shore_power_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Shore power connections by supply kind, metering and cable outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals("shore_power_connection", ("cable_count", "freight_cents"), (), ("cancelled",))
    inspections = q.count("shore_power_cable_inspection")
    invoiced = q.totals("shore_power_meter_reading", ("energy_units_count",), ("invoiced",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "connections_by_state": q.count("shore_power_connection"),
        "connections_by_supply_kind": q.count("shore_power_connection", "supply_kind"),
        "cable_count": loads["cable_count"],
        "freight_cents": loads["freight_cents"],
        "cable_inspections_by_state": inspections,
        "cable_inspection_pass_bp": ratio_bp(passed, passed + failed),
        "invoiced_energy_units": invoiced["energy_units_count"],
        "repair_cents_by_fault_kind": q.group(
            "shore_power_fault_report",
            "fault_kind",
            "repair_cents",
            ("closed",),
        ),
        "tariff_contracts_by_kind": q.count("shore_power_tariff_contract", "tariff_kind"),
    }


def lng_terminal_operations_health(engine: Engine, actor: str) -> dict[str, Any]:
    """LNG cargoes by trade kind, sendout and loading-arm outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals("lng_cargo", ("parcel_grams", "freight_cents"), (), ("cancelled",))
    inspections = q.count("lng_loading_arm_inspection")
    sendout = q.totals("lng_regasification_run", ("sendout_grams",), ("completed",))
    passed, failed = inspections.get("passed", 0), inspections.get("failed", 0)
    return {
        "cargoes_by_state": q.count("lng_cargo"),
        "cargoes_by_trade_kind": q.count("lng_cargo", "trade_kind"),
        "parcel_grams": loads["parcel_grams"],
        "freight_cents": loads["freight_cents"],
        "loading_arm_inspections_by_state": inspections,
        "loading_arm_pass_bp": ratio_bp(passed, passed + failed),
        "completed_sendout_grams": sendout["sendout_grams"],
        "dispatched_truck_grams_by_haulier": q.group(
            "lng_truck_loading",
            "haulier_name",
            "loaded_grams",
            ("dispatched",),
        ),
        "gas_quality_tests_by_sample_kind": q.count("lng_gas_quality_test", "sample_kind"),
    }
