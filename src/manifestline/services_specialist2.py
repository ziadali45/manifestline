"""Specialist2 services: cross-record positions for further freight areas.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; Python only combines aggregated figures.
"""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import bound as _bound
from manifestline.validation import ratio_bp


def co2_capture_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Pipeline, assay, injection, credit and leak position for one load."""
    q = _bound(engine, actor, "co2_capture_consignment", consignment_id)
    pipeline = q.totals(
        "co2_pipeline_booking", ("booked_grams", "booking_cents"), ("flowing", "completed")
    )
    assays = q.states("co2_purity_assay")
    sealed = q.totals("co2_storage_injection", ("injected_grams", "injection_cents"), ("sealed",))
    credits = q.totals("co2_credit_issuance", ("credit_count",), ("issued", "retired"))
    leaks = q.totals(
        "co2_leak_response", ("vented_grams",), ("contained", "remediated", "closed", "escalated")
    )
    certified, rejected = assays.get("certified", 0), assays.get("rejected", 0)
    return {
        "reference": q.row["reference"],
        "source_type": q.row["source_type"],
        "capture_medium": q.row["capture_medium"],
        "shipment_grams": q.row["shipment_grams"],
        "flowing_booked_grams": pipeline["booked_grams"],
        "pipeline_booking_cents": pipeline["booking_cents"],
        "assay_certification_bp": ratio_bp(certified, certified + rejected),
        "rejected_assays": rejected,
        "sealed_injected_grams": sealed["injected_grams"],
        "injection_cents": sealed["injection_cents"],
        "injection_bp": ratio_bp(sealed["injected_grams"], int(q.row["shipment_grams"] or 0)),
        "issued_credits": credits["credit_count"],
        "vented_grams": leaks["vented_grams"],
    }


def hospital_equipment_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Installation, sterilisation, calibration and acceptance position."""
    q = _bound(engine, actor, "hospital_equipment_consignment", consignment_id)
    installs = q.totals(
        "hospital_installation_plan", ("engineer_count", "installation_cents"), ("commissioned",)
    )
    cycles = q.states("hospital_sterilisation_cycle")
    calibrated = q.totals("hospital_calibration_record", ("calibration_cents",), ("calibrated",))
    acceptance = q.states("hospital_acceptance_test")
    faults = q.totals("hospital_acceptance_test", ("fault_count",), ("rejected",))
    loans = q.states("hospital_loan_unit")
    passed, failed = cycles.get("passed", 0), cycles.get("failed", 0)
    accepted, rejected = acceptance.get("accepted", 0), acceptance.get("rejected", 0)
    return {
        "reference": q.row["reference"],
        "equipment_category": q.row["equipment_category"],
        "priority": q.row["priority"],
        "unit_count": q.row["unit_count"],
        "commissioned_engineers": installs["engineer_count"],
        "installation_cents": installs["installation_cents"],
        "sterilisation_pass_bp": ratio_bp(passed, passed + failed),
        "failed_sterilisation_cycles": failed,
        "calibration_cents": calibrated["calibration_cents"],
        "acceptance_bp": ratio_bp(accepted, accepted + rejected),
        "rejected_fault_count": faults["fault_count"],
        "overdue_loan_units": loans.get("overdue", 0),
    }


def lab_sample_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Accession, assay, cold-chain, custody and report position."""
    q = _bound(engine, actor, "lab_sample_consignment", consignment_id)
    accessioned = q.totals("lab_accession_record", ("aliquot_count",), ("accessioned",))
    accessions = q.states("lab_accession_record")
    assays = q.states("lab_assay_run")
    reported = q.totals("lab_assay_run", ("replicate_count", "assay_cents"), ("reported",))
    excursions = q.totals("lab_cold_chain_log", ("excursion_minutes",), ("reviewed", "breached"))
    custody = q.states("lab_custody_handover")
    findings = q.totals("lab_result_report", ("finding_count",), ("issued", "amended"))
    done, failed = assays.get("reported", 0), assays.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "sample_type": q.row["sample_type"],
        "hazard_class": q.row["hazard_class"],
        "vial_count": q.row["vial_count"],
        "accessioned_aliquots": accessioned["aliquot_count"],
        "rejected_accessions": accessions.get("rejected", 0),
        "assay_report_bp": ratio_bp(done, done + failed),
        "reported_replicates": reported["replicate_count"],
        "assay_cents": reported["assay_cents"],
        "excursion_minutes": excursions["excursion_minutes"],
        "disputed_handovers": custody.get("disputed", 0),
        "issued_findings": findings["finding_count"],
    }


def seasonal_retail_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Allocation, display, markdown, returns and packaging position."""
    q = _bound(engine, actor, "seasonal_retail_consignment", consignment_id)
    allocated = q.totals(
        "seasonal_store_allocation", ("allocated_cartons",), ("dispatched", "received")
    )
    displays = q.totals("seasonal_display_unit", ("store_count", "display_cents"), ("installed",))
    markdowns = q.states("seasonal_markdown_plan")
    returns = q.totals("seasonal_returns_batch", ("returned_units",), ("restocked", "liquidated"))
    packs = q.totals("seasonal_packaging_run", ("pack_count", "packaging_cents"), ("delivered",))
    return {
        "reference": q.row["reference"],
        "season": q.row["season"],
        "channel": q.row["channel"],
        "carton_count": q.row["carton_count"],
        "allocated_cartons": allocated["allocated_cartons"],
        "allocation_bp": ratio_bp(allocated["allocated_cartons"], int(q.row["carton_count"] or 0)),
        "display_stores": displays["store_count"],
        "display_cents": displays["display_cents"],
        "live_markdowns": markdowns.get("live", 0),
        "graded_returned_units": returns["returned_units"],
        "delivered_packs": packs["pack_count"],
        "packaging_cents": packs["packaging_cents"],
    }


def yacht_shipment_position(engine: Engine, actor: str, shipment_id: str) -> dict[str, Any]:
    """Cradle, survey, customs, berth and handover position for one yacht."""
    q = _bound(engine, actor, "yacht_shipment", shipment_id)
    cradle = q.totals(
        "yacht_cradle_plan", ("support_count", "pad_count", "cradle_cents"), ("fitted",)
    )
    surveys = q.states("yacht_marine_survey")
    defects = q.totals("yacht_marine_survey", ("defect_count",), ("accepted", "queried"))
    customs = q.totals(
        "yacht_customs_entry", ("declared_value_cents", "entry_cents"), ("released",)
    )
    entries = q.states("yacht_customs_entry")
    berths = q.totals("yacht_berth_booking", ("berth_cents",), ("occupied", "vacated"))
    snags = q.totals("yacht_handover_inspection", ("snag_count",), ("signed_off",))
    accepted, queried = surveys.get("accepted", 0), surveys.get("queried", 0)
    return {
        "reference": q.row["reference"],
        "vessel_type": q.row["vessel_type"],
        "hull_material": q.row["hull_material"],
        "length_mm": q.row["length_mm"],
        "cradle_supports": cradle["support_count"],
        "cradle_pads": cradle["pad_count"],
        "cradle_cents": cradle["cradle_cents"],
        "survey_acceptance_bp": ratio_bp(accepted, accepted + queried),
        "survey_defects": defects["defect_count"],
        "released_declared_value_cents": customs["declared_value_cents"],
        "customs_entry_cents": customs["entry_cents"],
        "held_customs_entries": entries.get("held", 0),
        "berth_cents": berths["berth_cents"],
        "signed_off_snags": snags["snag_count"],
    }


def aero_engine_consignment_position(
    engine: Engine, actor: str, consignment_id: str
) -> dict[str, Any]:
    """Stand, borescope, preservation, clearance and test-cell position."""
    q = _bound(engine, actor, "aero_engine_consignment", consignment_id)
    stands = q.totals(
        "aero_engine_stand_allocation",
        ("stand_weight_grams", "caster_count", "stand_cents"),
        ("in_use",),
    )
    borescopes = q.states("aero_engine_borescope_report")
    defects = q.totals(
        "aero_engine_borescope_report", ("blade_defect_count",), ("accepted", "escalated")
    )
    preservation = q.states("aero_engine_preservation_record")
    clearances = q.states("aero_engine_export_clearance")
    tests = q.states("aero_engine_test_cell_slot")
    passed_runs = q.totals(
        "aero_engine_test_cell_slot", ("run_minutes", "fuel_burn_grams"), ("passed",)
    )
    pages = q.totals("aero_engine_release_note", ("page_count",), ("issued",))
    accepted, escalated = borescopes.get("accepted", 0), borescopes.get("escalated", 0)
    passed, failed = tests.get("passed", 0), tests.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "engine_family": q.row["engine_family"],
        "thrust_class": q.row["thrust_class"],
        "module_count": q.row["module_count"],
        "stand_weight_grams": stands["stand_weight_grams"],
        "stand_casters": stands["caster_count"],
        "stand_cents": stands["stand_cents"],
        "borescope_acceptance_bp": ratio_bp(accepted, accepted + escalated),
        "blade_defects": defects["blade_defect_count"],
        "expired_preservations": preservation.get("expired", 0),
        "refused_clearances": clearances.get("refused", 0),
        "test_cell_pass_bp": ratio_bp(passed, passed + failed),
        "passed_run_minutes": passed_runs["run_minutes"],
        "passed_fuel_burn_grams": passed_runs["fuel_burn_grams"],
        "issued_release_pages": pages["page_count"],
    }


def crane_hire_booking_position(engine: Engine, actor: str, booking_id: str) -> dict[str, Any]:
    """Assessment, operator, ground, rigging, wind and offhire position."""
    q = _bound(engine, actor, "crane_hire_booking", booking_id)
    assessments = q.states("crane_hire_site_assessment")
    operators = q.totals(
        "crane_hire_operator_assignment",
        ("shift_hours", "operator_cents"),
        ("on_shift", "completed"),
    )
    ground = q.states("crane_hire_ground_check")
    mats = q.totals("crane_hire_ground_check", ("mat_count",), ("passed",))
    rigging = q.totals("crane_hire_rigging_kit", ("sling_count", "rated_load_grams"), ("issued",))
    kits = q.states("crane_hire_rigging_kit")
    wind = q.states("crane_hire_wind_watch")
    offhire = q.totals(
        "crane_hire_offhire_record",
        ("damage_items", "overtime_hours"),
        ("charged", "closed", "disputed"),
    )
    approved, rejected = assessments.get("approved", 0), assessments.get("rejected", 0)
    passed, failed = ground.get("passed", 0), ground.get("failed", 0)
    return {
        "reference": q.row["reference"],
        "crane_class": q.row["crane_class"],
        "capacity_grams": q.row["capacity_grams"],
        "boom_length_mm": q.row["boom_length_mm"],
        "assessment_approval_bp": ratio_bp(approved, approved + rejected),
        "operator_shift_hours": operators["shift_hours"],
        "operator_cents": operators["operator_cents"],
        "ground_pass_bp": ratio_bp(passed, passed + failed),
        "passed_mats": mats["mat_count"],
        "issued_slings": rigging["sling_count"],
        "issued_rated_load_grams": rigging["rated_load_grams"],
        "quarantined_rigging_kits": kits.get("quarantined", 0),
        "stood_down_wind_watches": wind.get("stood_down", 0),
        "offhire_damage_items": offhire["damage_items"],
        "offhire_overtime_hours": offhire["overtime_hours"],
    }


def modular_home_shipment_position(engine: Engine, actor: str, shipment_id: str) -> dict[str, Any]:
    """Manifest, foundation, set-day, escort, utility and handover position."""
    q = _bound(engine, actor, "modular_home_shipment", shipment_id)
    manifests = q.totals(
        "modular_module_manifest",
        ("fixture_count", "module_weight_grams", "manifest_cents"),
        ("sealed",),
    )
    foundations = q.states("modular_foundation_readiness")
    anchors = q.totals("modular_foundation_readiness", ("anchor_count",), ("ready",))
    set_days = q.totals("modular_set_day_plan", ("crane_hours", "crew_count"), ("set",))
    plans = q.states("modular_set_day_plan")
    escorts = q.totals(
        "modular_escort_permit", ("escort_vehicles", "permit_cents"), ("escorted", "completed")
    )
    utilities = q.states("modular_utility_hookup")
    hookups = q.totals("modular_utility_hookup", ("hookup_cents",), ("certified",))
    handover = q.totals(
        "modular_handover_pack", ("manual_count", "key_count"), ("issued", "acknowledged")
    )
    ready, not_ready = foundations.get("ready", 0), foundations.get("not_ready", 0)
    return {
        "reference": q.row["reference"],
        "home_type": q.row["home_type"],
        "module_count": q.row["module_count"],
        "sealed_fixtures": manifests["fixture_count"],
        "sealed_module_weight_grams": manifests["module_weight_grams"],
        "manifest_cents": manifests["manifest_cents"],
        "foundation_readiness_bp": ratio_bp(ready, ready + not_ready),
        "ready_anchors": anchors["anchor_count"],
        "set_crane_hours": set_days["crane_hours"],
        "set_crew_count": set_days["crew_count"],
        "weather_delayed_plans": plans.get("weather_delayed", 0),
        "escort_vehicles": escorts["escort_vehicles"],
        "escort_permit_cents": escorts["permit_cents"],
        "certified_hookups": utilities.get("certified", 0),
        "failed_hookups": utilities.get("failed", 0),
        "hookup_cents": hookups["hookup_cents"],
        "handover_manuals": handover["manual_count"],
        "handover_keys": handover["key_count"],
    }
