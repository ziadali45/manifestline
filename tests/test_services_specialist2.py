"""Specialist2 position services: exact cross-record outcomes."""

from __future__ import annotations

from typing import Any

from conftest import ACTOR
from manifestline import services_specialist2 as svc
from manifestline.engine import Engine


def _walk(
    engine: Engine, seed: Any, entity: str, states: tuple[str, ...] = (), **fields: Any
) -> dict:
    """Seed one specialist2 row and walk it through ``states``."""
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def test_co2_capture_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "co2_capture_consignment",
        reference="CO2-S1",
        source_type="post_combustion",
        capture_medium="amine",
        shipment_grams=1000000,
        freight_cents=210000,
    )
    pid = parent["id"]
    _walk(
        engine,
        seed,
        "co2_pipeline_booking",
        ("confirmed", "flowing"),
        co2_capture_consignment=pid,
        booked_grams=600000,
        booking_cents=30000,
    )
    _walk(
        engine,
        seed,
        "co2_pipeline_booking",
        ("confirmed", "flowing", "completed"),
        co2_capture_consignment=pid,
        booked_grams=200000,
        booking_cents=10000,
    )
    seed("co2_pipeline_booking", co2_capture_consignment=pid, booked_grams=999)
    for entity, states, fields in (
        (
            "co2_purity_assay",
            ("analysed", "certified"),
            {"co2_capture_consignment": pid, "impurity_count": 2},
        ),
        (
            "co2_purity_assay",
            ("analysed", "rejected"),
            {"co2_capture_consignment": pid, "impurity_count": 9},
        ),
        (
            "co2_storage_injection",
            ("pressurised", "injecting", "sealed"),
            {"co2_capture_consignment": pid, "injected_grams": 750000, "injection_cents": 45000},
        ),
        (
            "co2_storage_injection",
            ("pressurised", "injecting"),
            {"co2_capture_consignment": pid, "injected_grams": 999, "injection_cents": 999},
        ),
        (
            "co2_credit_issuance",
            ("verified", "issued"),
            {"co2_capture_consignment": pid, "credit_count": 12},
        ),
        (
            "co2_credit_issuance",
            ("verified", "issued", "retired"),
            {"co2_capture_consignment": pid, "credit_count": 3},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("co2_credit_issuance", co2_capture_consignment=pid, credit_count=99)
    _walk(
        engine,
        seed,
        "co2_leak_response",
        ("contained", "remediated", "closed"),
        co2_capture_consignment=pid,
        vented_grams=4000,
    )
    seed("co2_leak_response", co2_capture_consignment=pid, vented_grams=999)
    assert svc.co2_capture_consignment_position(engine, ACTOR, pid) == {
        "reference": "CO2-S1",
        "source_type": "post_combustion",
        "capture_medium": "amine",
        "shipment_grams": 1000000,
        "flowing_booked_grams": 800000,
        "pipeline_booking_cents": 40000,
        "assay_certification_bp": 5000,
        "rejected_assays": 1,
        "sealed_injected_grams": 750000,
        "injection_cents": 45000,
        "injection_bp": 7500,
        "issued_credits": 15,
        "vented_grams": 4000,
    }


def test_hospital_equipment_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "hospital_equipment_consignment",
        reference="HOSP-S1",
        equipment_category="imaging",
        priority="urgent",
        unit_count=18,
        freight_cents=260000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "hospital_installation_plan",
            ("scheduled", "installing", "commissioned"),
            {
                "hospital_equipment_consignment": pid,
                "engineer_count": 4,
                "installation_cents": 62000,
            },
        ),
        (
            "hospital_installation_plan",
            ("scheduled", "installing", "commissioned"),
            {
                "hospital_equipment_consignment": pid,
                "engineer_count": 2,
                "installation_cents": 18000,
            },
        ),
        (
            "hospital_installation_plan",
            ("scheduled", "installing"),
            {
                "hospital_equipment_consignment": pid,
                "engineer_count": 99,
                "installation_cents": 999,
            },
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    for outcome in ("passed", "passed", "failed"):
        _walk(
            engine,
            seed,
            "hospital_sterilisation_cycle",
            ("running", outcome),
            hospital_equipment_consignment=pid,
            load_count=6,
        )
    for entity, states, fields in (
        (
            "hospital_calibration_record",
            ("in_progress", "calibrated"),
            {"hospital_equipment_consignment": pid, "calibration_cents": 9000},
        ),
        (
            "hospital_calibration_record",
            ("in_progress", "failed"),
            {"hospital_equipment_consignment": pid, "calibration_cents": 999},
        ),
        (
            "hospital_acceptance_test",
            ("testing", "accepted"),
            {"hospital_equipment_consignment": pid, "fault_count": 0},
        ),
        (
            "hospital_acceptance_test",
            ("testing", "rejected"),
            {"hospital_equipment_consignment": pid, "fault_count": 3},
        ),
        (
            "hospital_loan_unit",
            ("approved", "on_loan", "overdue"),
            {"hospital_equipment_consignment": pid, "loan_days": 21},
        ),
        (
            "hospital_loan_unit",
            ("approved", "on_loan"),
            {"hospital_equipment_consignment": pid, "loan_days": 7},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    assert svc.hospital_equipment_consignment_position(engine, ACTOR, pid) == {
        "reference": "HOSP-S1",
        "equipment_category": "imaging",
        "priority": "urgent",
        "unit_count": 18,
        "commissioned_engineers": 6,
        "installation_cents": 80000,
        "sterilisation_pass_bp": 6667,
        "failed_sterilisation_cycles": 1,
        "calibration_cents": 9000,
        "acceptance_bp": 5000,
        "rejected_fault_count": 3,
        "overdue_loan_units": 1,
    }


def test_lab_sample_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "lab_sample_consignment",
        reference="LAB-S1",
        sample_type="blood",
        hazard_class="biohazard",
        vial_count=240,
        freight_cents=84000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "lab_accession_record",
            ("checked", "accessioned"),
            {"lab_sample_consignment": pid, "aliquot_count": 96},
        ),
        (
            "lab_accession_record",
            ("checked", "rejected"),
            {"lab_sample_consignment": pid, "aliquot_count": 99},
        ),
        (
            "lab_accession_record",
            ("checked", "queried"),
            {"lab_sample_consignment": pid, "aliquot_count": 88},
        ),
        (
            "lab_assay_run",
            ("prepared", "running", "reported"),
            {"lab_sample_consignment": pid, "replicate_count": 48, "assay_cents": 21000},
        ),
        (
            "lab_assay_run",
            ("prepared", "running", "failed"),
            {"lab_sample_consignment": pid, "replicate_count": 99, "assay_cents": 999},
        ),
        (
            "lab_cold_chain_log",
            ("recording", "downloaded", "reviewed"),
            {"lab_sample_consignment": pid, "excursion_minutes": 35},
        ),
        (
            "lab_cold_chain_log",
            ("recording", "breached"),
            {"lab_sample_consignment": pid, "excursion_minutes": 25},
        ),
        (
            "lab_cold_chain_log",
            ("recording",),
            {"lab_sample_consignment": pid, "excursion_minutes": 999},
        ),
        (
            "lab_custody_handover",
            ("signed", "collected", "delivered", "disputed"),
            {"lab_sample_consignment": pid, "seal_count": 4},
        ),
        (
            "lab_result_report",
            ("reviewed", "authorised", "issued"),
            {"lab_sample_consignment": pid, "finding_count": 7},
        ),
        (
            "lab_result_report",
            ("reviewed", "authorised", "issued", "amended"),
            {"lab_sample_consignment": pid, "finding_count": 2},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("lab_result_report", lab_sample_consignment=pid, finding_count=99)
    assert svc.lab_sample_consignment_position(engine, ACTOR, pid) == {
        "reference": "LAB-S1",
        "sample_type": "blood",
        "hazard_class": "biohazard",
        "vial_count": 240,
        "accessioned_aliquots": 96,
        "rejected_accessions": 1,
        "assay_report_bp": 5000,
        "reported_replicates": 48,
        "assay_cents": 21000,
        "excursion_minutes": 60,
        "disputed_handovers": 1,
        "issued_findings": 9,
    }


def test_seasonal_retail_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "seasonal_retail_consignment",
        reference="RET-S1",
        season="christmas",
        channel="stores",
        carton_count=500,
        freight_cents=175000,
    )
    pid = parent["id"]
    _walk(
        engine,
        seed,
        "seasonal_store_allocation",
        ("allocated", "dispatched"),
        seasonal_retail_consignment=pid,
        allocated_cartons=180,
    )
    _walk(
        engine,
        seed,
        "seasonal_store_allocation",
        ("allocated", "dispatched", "received"),
        seasonal_retail_consignment=pid,
        allocated_cartons=120,
    )
    seed("seasonal_store_allocation", seasonal_retail_consignment=pid, allocated_cartons=999)
    _walk(
        engine,
        seed,
        "seasonal_display_unit",
        ("approved", "installed"),
        seasonal_retail_consignment=pid,
        store_count=14,
        display_cents=38000,
    )
    seed("seasonal_display_unit", seasonal_retail_consignment=pid, store_count=99)
    _walk(
        engine,
        seed,
        "seasonal_markdown_plan",
        ("approved", "live"),
        seasonal_retail_consignment=pid,
        markdown_bp=2500,
    )
    seed("seasonal_markdown_plan", seasonal_retail_consignment=pid, markdown_bp=9000)
    for entity, states, fields in (
        (
            "seasonal_returns_batch",
            ("received", "graded", "restocked"),
            {"seasonal_retail_consignment": pid, "returned_units": 40},
        ),
        (
            "seasonal_returns_batch",
            ("received", "graded", "liquidated"),
            {"seasonal_retail_consignment": pid, "returned_units": 10},
        ),
        (
            "seasonal_returns_batch",
            ("received",),
            {"seasonal_retail_consignment": pid, "returned_units": 999},
        ),
        (
            "seasonal_packaging_run",
            ("proofed", "printing", "packed", "delivered"),
            {"seasonal_retail_consignment": pid, "pack_count": 900, "packaging_cents": 27000},
        ),
        (
            "seasonal_packaging_run",
            ("proofed", "printing"),
            {"seasonal_retail_consignment": pid, "pack_count": 999, "packaging_cents": 999},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    assert svc.seasonal_retail_consignment_position(engine, ACTOR, pid) == {
        "reference": "RET-S1",
        "season": "christmas",
        "channel": "stores",
        "carton_count": 500,
        "allocated_cartons": 300,
        "allocation_bp": 6000,
        "display_stores": 14,
        "display_cents": 38000,
        "live_markdowns": 1,
        "graded_returned_units": 50,
        "delivered_packs": 900,
        "packaging_cents": 27000,
    }


def test_yacht_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "yacht_shipment",
        reference="YHT-S1",
        vessel_type="sailing_yacht",
        hull_material="grp",
        length_mm=18400,
        displacement_grams=14000000,
        freight_cents=890000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "yacht_cradle_plan",
            ("designed", "fabricated", "fitted"),
            {"yacht_shipment": pid, "support_count": 8, "pad_count": 16, "cradle_cents": 52000},
        ),
        (
            "yacht_cradle_plan",
            ("designed", "fabricated"),
            {"yacht_shipment": pid, "support_count": 99, "pad_count": 99, "cradle_cents": 999},
        ),
        (
            "yacht_marine_survey",
            ("inspected", "reported", "accepted"),
            {"yacht_shipment": pid, "defect_count": 2},
        ),
        (
            "yacht_marine_survey",
            ("inspected", "reported", "queried"),
            {"yacht_shipment": pid, "defect_count": 3},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("yacht_marine_survey", yacht_shipment=pid, defect_count=99)
    for entity, states, fields in (
        (
            "yacht_customs_entry",
            ("lodged", "examined", "released"),
            {"yacht_shipment": pid, "declared_value_cents": 45000000, "entry_cents": 75000},
        ),
        (
            "yacht_customs_entry",
            ("lodged", "examined", "held"),
            {"yacht_shipment": pid, "declared_value_cents": 999, "entry_cents": 999},
        ),
        (
            "yacht_berth_booking",
            ("reserved", "occupied"),
            {"yacht_shipment": pid, "berth_cents": 21000},
        ),
        (
            "yacht_berth_booking",
            ("reserved", "occupied", "vacated"),
            {"yacht_shipment": pid, "berth_cents": 9000},
        ),
        ("yacht_berth_booking", ("reserved",), {"yacht_shipment": pid, "berth_cents": 999}),
        (
            "yacht_handover_inspection",
            ("walked_through", "snagged", "signed_off"),
            {"yacht_shipment": pid, "snag_count": 4},
        ),
        (
            "yacht_handover_inspection",
            ("walked_through", "snagged"),
            {"yacht_shipment": pid, "snag_count": 99},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    assert svc.yacht_shipment_position(engine, ACTOR, pid) == {
        "reference": "YHT-S1",
        "vessel_type": "sailing_yacht",
        "hull_material": "grp",
        "length_mm": 18400,
        "cradle_supports": 8,
        "cradle_pads": 16,
        "cradle_cents": 52000,
        "survey_acceptance_bp": 5000,
        "survey_defects": 5,
        "released_declared_value_cents": 45000000,
        "customs_entry_cents": 75000,
        "held_customs_entries": 1,
        "berth_cents": 30000,
        "signed_off_snags": 4,
    }


def test_aero_engine_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "aero_engine_consignment",
        reference="AERO-S1",
        engine_family="turbofan",
        thrust_class="narrowbody",
        module_count=6,
        dry_weight_grams=2800000,
        freight_cents=640000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "aero_engine_stand_allocation",
            ("allocated", "inspected", "in_use"),
            {
                "aero_engine_consignment": pid,
                "stand_weight_grams": 1200000,
                "caster_count": 8,
                "stand_cents": 34000,
            },
        ),
        (
            "aero_engine_stand_allocation",
            ("allocated",),
            {
                "aero_engine_consignment": pid,
                "stand_weight_grams": 999,
                "caster_count": 99,
                "stand_cents": 999,
            },
        ),
        (
            "aero_engine_borescope_report",
            ("scoped", "reviewed", "accepted"),
            {"aero_engine_consignment": pid, "blade_defect_count": 1},
        ),
        (
            "aero_engine_borescope_report",
            ("scoped", "reviewed", "escalated"),
            {"aero_engine_consignment": pid, "blade_defect_count": 4},
        ),
        (
            "aero_engine_preservation_record",
            ("inhibited", "sealed", "monitored", "expired"),
            {"aero_engine_consignment": pid, "desiccant_bags": 20},
        ),
        (
            "aero_engine_preservation_record",
            ("inhibited", "sealed"),
            {"aero_engine_consignment": pid, "desiccant_bags": 99},
        ),
        (
            "aero_engine_export_clearance",
            ("screened", "refused"),
            {"aero_engine_consignment": pid, "screening_hits": 2},
        ),
        (
            "aero_engine_export_clearance",
            ("screened", "licensed"),
            {"aero_engine_consignment": pid, "screening_hits": 0},
        ),
        (
            "aero_engine_test_cell_slot",
            ("booked", "tested", "passed"),
            {"aero_engine_consignment": pid, "run_minutes": 90, "fuel_burn_grams": 2400000},
        ),
        (
            "aero_engine_test_cell_slot",
            ("booked", "tested", "failed"),
            {"aero_engine_consignment": pid, "run_minutes": 99, "fuel_burn_grams": 999},
        ),
        (
            "aero_engine_release_note",
            ("signed", "issued"),
            {"aero_engine_consignment": pid, "page_count": 22},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("aero_engine_release_note", aero_engine_consignment=pid, page_count=99)
    assert svc.aero_engine_consignment_position(engine, ACTOR, pid) == {
        "reference": "AERO-S1",
        "engine_family": "turbofan",
        "thrust_class": "narrowbody",
        "module_count": 6,
        "stand_weight_grams": 1200000,
        "stand_casters": 8,
        "stand_cents": 34000,
        "borescope_acceptance_bp": 5000,
        "blade_defects": 5,
        "expired_preservations": 1,
        "refused_clearances": 1,
        "test_cell_pass_bp": 5000,
        "passed_run_minutes": 90,
        "passed_fuel_burn_grams": 2400000,
        "issued_release_pages": 22,
    }


def test_crane_hire_booking_position(engine: Engine, seed) -> None:
    parent = seed(
        "crane_hire_booking",
        reference="CRN-S1",
        crane_class="mobile",
        capacity_grams=80000000,
        boom_length_mm=42000,
        hire_cents=720000,
    )
    pid = parent["id"]
    for outcome in ("approved", "approved", "rejected"):
        _walk(
            engine,
            seed,
            "crane_hire_site_assessment",
            ("surveyed", "assessed", outcome),
            crane_hire_booking=pid,
            overhead_obstructions=3,
        )
    for entity, states, fields in (
        (
            "crane_hire_operator_assignment",
            ("assigned", "briefed", "on_shift"),
            {"crane_hire_booking": pid, "shift_hours": 10, "operator_cents": 28000},
        ),
        (
            "crane_hire_operator_assignment",
            ("assigned", "briefed", "on_shift", "completed"),
            {"crane_hire_booking": pid, "shift_hours": 6, "operator_cents": 17000},
        ),
        (
            "crane_hire_operator_assignment",
            ("assigned",),
            {"crane_hire_booking": pid, "shift_hours": 99, "operator_cents": 999},
        ),
        (
            "crane_hire_ground_check",
            ("tested", "passed"),
            {"crane_hire_booking": pid, "mat_count": 12},
        ),
        (
            "crane_hire_ground_check",
            ("tested", "failed"),
            {"crane_hire_booking": pid, "mat_count": 99},
        ),
        (
            "crane_hire_rigging_kit",
            ("inspected", "issued"),
            {"crane_hire_booking": pid, "sling_count": 9, "rated_load_grams": 60000000},
        ),
        (
            "crane_hire_rigging_kit",
            ("inspected", "issued", "quarantined"),
            {"crane_hire_booking": pid, "sling_count": 99, "rated_load_grams": 999},
        ),
        (
            "crane_hire_wind_watch",
            ("monitoring", "stood_down"),
            {"crane_hire_booking": pid, "peak_gust_kmh": 58},
        ),
        (
            "crane_hire_wind_watch",
            ("monitoring",),
            {"crane_hire_booking": pid, "peak_gust_kmh": 20},
        ),
        (
            "crane_hire_offhire_record",
            ("inspected", "charged", "closed"),
            {"crane_hire_booking": pid, "damage_items": 2, "overtime_hours": 5},
        ),
        (
            "crane_hire_offhire_record",
            ("inspected", "charged", "disputed"),
            {"crane_hire_booking": pid, "damage_items": 1, "overtime_hours": 3},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("crane_hire_offhire_record", crane_hire_booking=pid, damage_items=99, overtime_hours=99)
    assert svc.crane_hire_booking_position(engine, ACTOR, pid) == {
        "reference": "CRN-S1",
        "crane_class": "mobile",
        "capacity_grams": 80000000,
        "boom_length_mm": 42000,
        "assessment_approval_bp": 6667,
        "operator_shift_hours": 16,
        "operator_cents": 45000,
        "ground_pass_bp": 5000,
        "passed_mats": 12,
        "issued_slings": 9,
        "issued_rated_load_grams": 60000000,
        "quarantined_rigging_kits": 1,
        "stood_down_wind_watches": 1,
        "offhire_damage_items": 3,
        "offhire_overtime_hours": 8,
    }


def test_modular_home_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "modular_home_shipment",
        reference="MOD-S1",
        home_type="detached",
        module_count=4,
        module_length_mm=12000,
        freight_cents=980000,
    )
    pid = parent["id"]
    for entity, states, fields in (
        (
            "modular_module_manifest",
            ("itemised", "checked", "sealed"),
            {
                "modular_home_shipment": pid,
                "fixture_count": 36,
                "module_weight_grams": 18000000,
                "manifest_cents": 41000,
            },
        ),
        (
            "modular_module_manifest",
            ("itemised", "checked"),
            {
                "modular_home_shipment": pid,
                "fixture_count": 99,
                "module_weight_grams": 999,
                "manifest_cents": 999,
            },
        ),
        (
            "modular_foundation_readiness",
            ("surveyed", "ready"),
            {"modular_home_shipment": pid, "anchor_count": 24},
        ),
        (
            "modular_foundation_readiness",
            ("surveyed", "not_ready"),
            {"modular_home_shipment": pid, "anchor_count": 99},
        ),
        (
            "modular_set_day_plan",
            ("briefed", "lifting", "set"),
            {"modular_home_shipment": pid, "crane_hours": 9, "crew_count": 7},
        ),
        (
            "modular_set_day_plan",
            ("briefed", "weather_delayed"),
            {"modular_home_shipment": pid, "crane_hours": 99, "crew_count": 99},
        ),
        (
            "modular_escort_permit",
            ("approved", "escorted"),
            {"modular_home_shipment": pid, "escort_vehicles": 2, "permit_cents": 15000},
        ),
        (
            "modular_escort_permit",
            ("approved", "escorted", "completed"),
            {"modular_home_shipment": pid, "escort_vehicles": 1, "permit_cents": 8000},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("modular_escort_permit", modular_home_shipment=pid, escort_vehicles=99)
    for entity, states, fields in (
        (
            "modular_utility_hookup",
            ("booked", "connected", "certified"),
            {"modular_home_shipment": pid, "utility": "water", "hookup_cents": 19000},
        ),
        (
            "modular_utility_hookup",
            ("booked", "connected", "certified"),
            {"modular_home_shipment": pid, "utility": "electricity", "hookup_cents": 11000},
        ),
        (
            "modular_utility_hookup",
            ("booked", "connected", "failed"),
            {"modular_home_shipment": pid, "utility": "drainage", "hookup_cents": 999},
        ),
        (
            "modular_handover_pack",
            ("reviewed", "issued"),
            {"modular_home_shipment": pid, "manual_count": 6, "key_count": 8},
        ),
        (
            "modular_handover_pack",
            ("reviewed", "issued", "acknowledged"),
            {"modular_home_shipment": pid, "manual_count": 2, "key_count": 4},
        ),
    ):
        _walk(engine, seed, entity, states, **fields)
    seed("modular_handover_pack", modular_home_shipment=pid, manual_count=99, key_count=99)
    assert svc.modular_home_shipment_position(engine, ACTOR, pid) == {
        "reference": "MOD-S1",
        "home_type": "detached",
        "module_count": 4,
        "sealed_fixtures": 36,
        "sealed_module_weight_grams": 18000000,
        "manifest_cents": 41000,
        "foundation_readiness_bp": 5000,
        "ready_anchors": 24,
        "set_crane_hours": 9,
        "set_crew_count": 7,
        "weather_delayed_plans": 1,
        "escort_vehicles": 3,
        "escort_permit_cents": 23000,
        "certified_hookups": 2,
        "failed_hookups": 1,
        "hookup_cents": 30000,
        "handover_manuals": 8,
        "handover_keys": 12,
    }
