"""Specialist2 analytics over carbon, hospital, laboratory and allied areas."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def carbon_capture_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Capture consignments by source, pipeline flow, assays and credits."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "co2_capture_consignment", ("shipment_grams", "freight_cents"), (), ("cancelled",)
    )
    assays = q.count("co2_purity_assay")
    sealed = q.totals("co2_storage_injection", ("injected_grams",), ("sealed",))
    certified, rejected = assays.get("certified", 0), assays.get("rejected", 0)
    return {
        "consignments_by_state": q.count("co2_capture_consignment"),
        "consignments_by_source_type": q.count("co2_capture_consignment", "source_type"),
        "shipment_grams": loads["shipment_grams"],
        "freight_cents": loads["freight_cents"],
        "booked_grams_by_pipeline": q.group(
            "co2_pipeline_booking", "pipeline_name", "booked_grams", ("flowing", "completed")
        ),
        "assays_by_method": q.count("co2_purity_assay", "assay_method"),
        "assay_certification_bp": ratio_bp(certified, certified + rejected),
        "sealed_injected_grams": sealed["injected_grams"],
        "credits_by_registry": q.group(
            "co2_credit_issuance", "registry_name", "credit_count", ("issued", "retired")
        ),
        "leak_responses_by_severity": q.count("co2_leak_response", "severity"),
    }


def hospital_equipment_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Hospital consignments by category, sterilisation and loan outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "hospital_equipment_consignment", ("unit_count", "freight_cents"), (), ("cancelled",)
    )
    cycles = q.count("hospital_sterilisation_cycle")
    passed, failed = cycles.get("passed", 0), cycles.get("failed", 0)
    return {
        "consignments_by_state": q.count("hospital_equipment_consignment"),
        "consignments_by_category": q.count("hospital_equipment_consignment", "equipment_category"),
        "unit_count": loads["unit_count"],
        "freight_cents": loads["freight_cents"],
        "installation_cents_by_ward": q.group(
            "hospital_installation_plan", "ward_name", "installation_cents", ("commissioned",)
        ),
        "sterilisation_by_method": q.count("hospital_sterilisation_cycle", "method"),
        "sterilisation_pass_bp": ratio_bp(passed, passed + failed),
        "maintenance_by_cover_level": q.count("hospital_maintenance_contract", "cover_level"),
        "loan_units_by_state": q.count("hospital_loan_unit"),
        "acceptance_tests_by_standard": q.count("hospital_acceptance_test", "test_standard"),
    }


def laboratory_samples_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Lab consignments by sample type, accession benches and assay results."""
    q = _Scope(engine, actor)
    loads = q.totals("lab_sample_consignment", ("vial_count", "freight_cents"), (), ("cancelled",))
    assays = q.count("lab_assay_run")
    findings = q.totals("lab_result_report", ("finding_count",), ("issued", "amended"))
    reported, failed = assays.get("reported", 0), assays.get("failed", 0)
    return {
        "consignments_by_state": q.count("lab_sample_consignment"),
        "consignments_by_sample_type": q.count("lab_sample_consignment", "sample_type"),
        "vial_count": loads["vial_count"],
        "freight_cents": loads["freight_cents"],
        "accessioned_aliquots_by_bench": q.group(
            "lab_accession_record", "bench_name", "aliquot_count", ("accessioned",)
        ),
        "assays_by_type": q.count("lab_assay_run", "assay_type"),
        "assay_report_bp": ratio_bp(reported, reported + failed),
        "cold_chain_logs_by_state": q.count("lab_cold_chain_log"),
        "reagents_by_state": q.count("lab_reagent_lot"),
        "issued_findings": findings["finding_count"],
    }


def retail_seasonal_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Seasonal consignments by season, regional allocation and returns."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "seasonal_retail_consignment", ("carton_count", "freight_cents"), (), ("cancelled",)
    )
    packs = q.totals("seasonal_packaging_run", ("pack_count",), ("delivered",))
    return {
        "consignments_by_state": q.count("seasonal_retail_consignment"),
        "consignments_by_season": q.count("seasonal_retail_consignment", "season"),
        "carton_count": loads["carton_count"],
        "freight_cents": loads["freight_cents"],
        "allocated_cartons_by_region": q.group(
            "seasonal_store_allocation",
            "region_name",
            "allocated_cartons",
            ("dispatched", "received"),
        ),
        "display_units_by_type": q.count("seasonal_display_unit", "display_type"),
        "markdown_plans_by_trigger": q.count("seasonal_markdown_plan", "trigger"),
        "returned_units_by_reason": q.group(
            "seasonal_returns_batch",
            "return_reason",
            "returned_units",
            ("restocked", "liquidated"),
        ),
        "delivered_packs": packs["pack_count"],
    }


def yacht_transport_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Yacht shipments by vessel type, surveys, customs and berths."""
    q = _Scope(engine, actor)
    loads = q.totals("yacht_shipment", ("displacement_grams", "freight_cents"), (), ("cancelled",))
    surveys = q.count("yacht_marine_survey")
    snags = q.totals("yacht_handover_inspection", ("snag_count",), ("signed_off",))
    accepted, queried = surveys.get("accepted", 0), surveys.get("queried", 0)
    return {
        "shipments_by_state": q.count("yacht_shipment"),
        "shipments_by_vessel_type": q.count("yacht_shipment", "vessel_type"),
        "displacement_grams": loads["displacement_grams"],
        "freight_cents": loads["freight_cents"],
        "fitted_supports_by_cradle_type": q.group(
            "yacht_cradle_plan", "cradle_type", "support_count", ("fitted",)
        ),
        "surveys_by_scope": q.count("yacht_marine_survey", "survey_scope"),
        "survey_acceptance_bp": ratio_bp(accepted, accepted + queried),
        "released_value_by_regime": q.group(
            "yacht_customs_entry", "regime", "declared_value_cents", ("released",)
        ),
        "berth_bookings_by_state": q.count("yacht_berth_booking"),
        "signed_off_snags": snags["snag_count"],
    }


def aircraft_engines_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Engine consignments by family, borescope stages and test outcomes."""
    q = _Scope(engine, actor)
    loads = q.totals(
        "aero_engine_consignment", ("module_count", "freight_cents"), (), ("cancelled",)
    )
    tests = q.count("aero_engine_test_cell_slot")
    pages = q.totals("aero_engine_release_note", ("page_count",), ("issued",))
    passed, failed = tests.get("passed", 0), tests.get("failed", 0)
    return {
        "consignments_by_state": q.count("aero_engine_consignment"),
        "consignments_by_family": q.count("aero_engine_consignment", "engine_family"),
        "module_count": loads["module_count"],
        "freight_cents": loads["freight_cents"],
        "stands_by_type": q.count("aero_engine_stand_allocation", "stand_type"),
        "borescopes_by_stage": q.count("aero_engine_borescope_report", "inspection_stage"),
        "clearances_by_regime": q.count("aero_engine_export_clearance", "control_regime"),
        "test_cell_pass_bp": ratio_bp(passed, passed + failed),
        "shock_monitors_by_device": q.count("aero_engine_shock_monitor", "device_type"),
        "issued_release_pages": pages["page_count"],
    }


def crane_hire_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Crane bookings by class, operator hours, ground checks and offhire."""
    q = _Scope(engine, actor)
    loads = q.totals("crane_hire_booking", ("capacity_grams", "hire_cents"), (), ("cancelled",))
    ground = q.count("crane_hire_ground_check")
    damage = q.totals(
        "crane_hire_offhire_record", ("damage_items",), ("charged", "closed", "disputed")
    )
    passed, failed = ground.get("passed", 0), ground.get("failed", 0)
    return {
        "bookings_by_state": q.count("crane_hire_booking"),
        "bookings_by_class": q.count("crane_hire_booking", "crane_class"),
        "capacity_grams": loads["capacity_grams"],
        "hire_cents": loads["hire_cents"],
        "assessments_by_state": q.count("crane_hire_site_assessment"),
        "operator_hours_by_licence": q.group(
            "crane_hire_operator_assignment",
            "licence_class",
            "shift_hours",
            ("on_shift", "completed"),
        ),
        "ground_pass_bp": ratio_bp(passed, passed + failed),
        "rigging_kits_by_sling_type": q.count("crane_hire_rigging_kit", "sling_type"),
        "offhire_damage_items": damage["damage_items"],
    }


def modular_housing_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Modular shipments by home type, sealed fixtures and utility hookups."""
    q = _Scope(engine, actor)
    loads = q.totals("modular_home_shipment", ("module_count", "freight_cents"), (), ("cancelled",))
    foundations = q.count("modular_foundation_readiness")
    set_days = q.totals("modular_set_day_plan", ("crane_hours",), ("set",))
    manuals = q.totals("modular_handover_pack", ("manual_count",), ("issued", "acknowledged"))
    ready, not_ready = foundations.get("ready", 0), foundations.get("not_ready", 0)
    return {
        "shipments_by_state": q.count("modular_home_shipment"),
        "shipments_by_home_type": q.count("modular_home_shipment", "home_type"),
        "module_count": loads["module_count"],
        "freight_cents": loads["freight_cents"],
        "sealed_fixtures_by_room": q.group(
            "modular_module_manifest", "room_type", "fixture_count", ("sealed",)
        ),
        "foundations_by_type": q.count("modular_foundation_readiness", "foundation_type"),
        "foundation_readiness_bp": ratio_bp(ready, ready + not_ready),
        "set_crane_hours": set_days["crane_hours"],
        "utilities_by_type": q.count("modular_utility_hookup", "utility"),
        "handover_manuals": manuals["manual_count"],
    }
