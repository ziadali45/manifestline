"""Specialist2 analytics: exact aggregates over independently seeded rows."""

from __future__ import annotations

from typing import Any

from conftest import ACTOR
from manifestline import analytics_specialist2 as ana
from manifestline.engine import Engine


def _place(seed: Any, engine: Engine, entity: str, path: tuple[str, ...], **fields: Any) -> str:
    """Create a row for the aggregates suite and move it along ``path``."""
    created = seed(entity, **fields)
    for target in path:
        engine.transition(ACTOR, entity, created["id"], target)
    return created["id"]


def test_carbon_capture_health(engine: Engine, seed) -> None:
    main = seed(
        "co2_capture_consignment",
        reference="CO2-A7",
        source_type="direct_air",
        capture_medium="solid_sorbent",
        shipment_grams=640000,
        freight_cents=132000,
    )
    _place(
        seed,
        engine,
        "co2_capture_consignment",
        ("cancelled",),
        reference="CO2-A8",
        source_type="oxy_fuel",
        capture_medium="cryogenic",
        shipment_grams=111000,
        freight_cents=22222,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "co2_pipeline_booking",
        ("confirmed", "flowing"),
        co2_capture_consignment=pid,
        pipeline_name="North Sea Link",
        booked_grams=310000,
    )
    _place(
        seed,
        engine,
        "co2_pipeline_booking",
        ("confirmed", "flowing", "completed"),
        co2_capture_consignment=pid,
        pipeline_name="Baltic Store",
        booked_grams=90000,
    )
    seed(
        "co2_pipeline_booking",
        co2_capture_consignment=pid,
        pipeline_name="North Sea Link",
        booked_grams=777,
    )
    _place(
        seed,
        engine,
        "co2_purity_assay",
        ("analysed", "certified"),
        co2_capture_consignment=pid,
        assay_method="chromatography",
    )
    _place(
        seed,
        engine,
        "co2_purity_assay",
        ("analysed", "rejected"),
        co2_capture_consignment=pid,
        assay_method="spectroscopy",
    )
    _place(
        seed,
        engine,
        "co2_purity_assay",
        ("analysed", "certified"),
        co2_capture_consignment=pid,
        assay_method="titration",
    )
    _place(
        seed,
        engine,
        "co2_storage_injection",
        ("pressurised", "injecting", "sealed"),
        co2_capture_consignment=pid,
        injected_grams=480000,
    )
    _place(
        seed,
        engine,
        "co2_storage_injection",
        ("pressurised", "injecting"),
        co2_capture_consignment=pid,
        injected_grams=777,
    )
    _place(
        seed,
        engine,
        "co2_credit_issuance",
        ("verified", "issued"),
        co2_capture_consignment=pid,
        registry_name="Verra",
        credit_count=21,
    )
    _place(
        seed,
        engine,
        "co2_credit_issuance",
        ("verified", "issued", "retired"),
        co2_capture_consignment=pid,
        registry_name="Gold Standard",
        credit_count=6,
    )
    seed("co2_credit_issuance", co2_capture_consignment=pid, registry_name="Verra", credit_count=99)
    _place(
        seed,
        engine,
        "co2_leak_response",
        ("contained", "remediated", "closed"),
        co2_capture_consignment=pid,
        severity="minor",
        vented_grams=1500,
    )
    _place(
        seed,
        engine,
        "co2_leak_response",
        ("escalated",),
        co2_capture_consignment=pid,
        severity="critical",
        vented_grams=26000,
    )
    assert ana.carbon_capture_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_source_type": {"direct_air": 1, "oxy_fuel": 1},
        "shipment_grams": 640000,
        "freight_cents": 132000,
        "booked_grams_by_pipeline": {"Baltic Store": 90000, "North Sea Link": 310000},
        "assays_by_method": {"chromatography": 1, "spectroscopy": 1, "titration": 1},
        "assay_certification_bp": 6667,
        "sealed_injected_grams": 480000,
        "credits_by_registry": {"Gold Standard": 6, "Verra": 21},
        "leak_responses_by_severity": {"critical": 1, "minor": 1},
    }


def test_hospital_equipment_health(engine: Engine, seed) -> None:
    main = seed(
        "hospital_equipment_consignment",
        reference="HOSP-A3",
        equipment_category="dialysis",
        priority="critical",
        unit_count=11,
        freight_cents=198000,
    )
    _place(
        seed,
        engine,
        "hospital_equipment_consignment",
        ("cancelled",),
        reference="HOSP-A4",
        equipment_category="beds",
        priority="routine",
        unit_count=5,
        freight_cents=40000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "hospital_installation_plan",
        ("scheduled", "installing", "commissioned"),
        hospital_equipment_consignment=pid,
        ward_name="Renal Unit",
        installation_cents=47000,
    )
    _place(
        seed,
        engine,
        "hospital_installation_plan",
        ("scheduled", "installing", "commissioned"),
        hospital_equipment_consignment=pid,
        ward_name="ICU West",
        installation_cents=26000,
    )
    _place(
        seed,
        engine,
        "hospital_installation_plan",
        ("scheduled", "installing"),
        hospital_equipment_consignment=pid,
        ward_name="Renal Unit",
        installation_cents=777,
    )
    _place(
        seed,
        engine,
        "hospital_sterilisation_cycle",
        ("running", "passed"),
        hospital_equipment_consignment=pid,
        method="autoclave",
    )
    _place(
        seed,
        engine,
        "hospital_sterilisation_cycle",
        ("running", "passed"),
        hospital_equipment_consignment=pid,
        method="plasma",
    )
    _place(
        seed,
        engine,
        "hospital_sterilisation_cycle",
        ("running", "failed"),
        hospital_equipment_consignment=pid,
        method="autoclave",
    )
    _place(
        seed,
        engine,
        "hospital_maintenance_contract",
        ("signed", "active"),
        hospital_equipment_consignment=pid,
        cover_level="comprehensive",
    )
    _place(
        seed,
        engine,
        "hospital_maintenance_contract",
        ("signed",),
        hospital_equipment_consignment=pid,
        cover_level="basic",
    )
    _place(
        seed,
        engine,
        "hospital_loan_unit",
        ("approved", "on_loan"),
        hospital_equipment_consignment=pid,
        borrowing_ward="Renal Unit",
    )
    _place(
        seed,
        engine,
        "hospital_loan_unit",
        ("approved", "on_loan", "returned"),
        hospital_equipment_consignment=pid,
        borrowing_ward="ICU West",
    )
    _place(
        seed,
        engine,
        "hospital_loan_unit",
        ("approved", "on_loan", "overdue"),
        hospital_equipment_consignment=pid,
        borrowing_ward="Ward 9",
    )
    _place(
        seed,
        engine,
        "hospital_acceptance_test",
        ("testing", "accepted"),
        hospital_equipment_consignment=pid,
        test_standard="iec60601",
    )
    _place(
        seed,
        engine,
        "hospital_acceptance_test",
        ("testing", "rejected"),
        hospital_equipment_consignment=pid,
        test_standard="manufacturer",
    )
    _place(
        seed,
        engine,
        "hospital_acceptance_test",
        ("testing",),
        hospital_equipment_consignment=pid,
        test_standard="in_house",
    )
    assert ana.hospital_equipment_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_category": {"beds": 1, "dialysis": 1},
        "unit_count": 11,
        "freight_cents": 198000,
        "installation_cents_by_ward": {"ICU West": 26000, "Renal Unit": 47000},
        "sterilisation_by_method": {"autoclave": 2, "plasma": 1},
        "sterilisation_pass_bp": 6667,
        "maintenance_by_cover_level": {"basic": 1, "comprehensive": 1},
        "loan_units_by_state": {"on_loan": 1, "overdue": 1, "returned": 1},
        "acceptance_tests_by_standard": {"iec60601": 1, "in_house": 1, "manufacturer": 1},
    }


def test_laboratory_samples_health(engine: Engine, seed) -> None:
    main = seed(
        "lab_sample_consignment",
        reference="LAB-A9",
        sample_type="water",
        hazard_class="chemical",
        vial_count=96,
        freight_cents=41000,
    )
    _place(
        seed,
        engine,
        "lab_sample_consignment",
        ("cancelled",),
        reference="LAB-A10",
        sample_type="soil",
        hazard_class="none",
        vial_count=30,
        freight_cents=9000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "lab_accession_record",
        ("checked", "accessioned"),
        lab_sample_consignment=pid,
        bench_name="Bench North",
        aliquot_count=44,
    )
    _place(
        seed,
        engine,
        "lab_accession_record",
        ("checked", "accessioned"),
        lab_sample_consignment=pid,
        bench_name="Bench South",
        aliquot_count=28,
    )
    _place(
        seed,
        engine,
        "lab_accession_record",
        ("checked", "queried"),
        lab_sample_consignment=pid,
        bench_name="Bench North",
        aliquot_count=777,
    )
    _place(
        seed,
        engine,
        "lab_assay_run",
        ("prepared", "running", "reported"),
        lab_sample_consignment=pid,
        assay_type="pcr",
    )
    _place(
        seed,
        engine,
        "lab_assay_run",
        ("prepared", "running", "failed"),
        lab_sample_consignment=pid,
        assay_type="elisa",
    )
    _place(
        seed,
        engine,
        "lab_assay_run",
        ("prepared", "running", "reported"),
        lab_sample_consignment=pid,
        assay_type="culture",
    )
    seed("lab_assay_run", lab_sample_consignment=pid, assay_type="pcr")
    _place(
        seed,
        engine,
        "lab_cold_chain_log",
        ("recording", "breached"),
        lab_sample_consignment=pid,
        excursion_minutes=83,
    )
    _place(
        seed,
        engine,
        "lab_cold_chain_log",
        ("recording", "downloaded", "reviewed"),
        lab_sample_consignment=pid,
        excursion_minutes=12,
    )
    _place(
        seed,
        engine,
        "lab_cold_chain_log",
        ("recording",),
        lab_sample_consignment=pid,
        excursion_minutes=4,
    )
    _place(
        seed,
        engine,
        "lab_reagent_lot",
        ("received", "in_use"),
        lab_sample_consignment=pid,
        reagent_name="Buffer X",
    )
    _place(
        seed,
        engine,
        "lab_reagent_lot",
        ("received", "quarantined"),
        lab_sample_consignment=pid,
        reagent_name="Enzyme Y",
    )
    _place(
        seed,
        engine,
        "lab_reagent_lot",
        ("received", "in_use", "depleted"),
        lab_sample_consignment=pid,
        reagent_name="Stain Z",
    )
    _place(
        seed,
        engine,
        "lab_result_report",
        ("reviewed", "authorised", "issued"),
        lab_sample_consignment=pid,
        finding_count=11,
    )
    _place(
        seed,
        engine,
        "lab_result_report",
        ("reviewed", "authorised", "issued", "amended"),
        lab_sample_consignment=pid,
        finding_count=4,
    )
    seed("lab_result_report", lab_sample_consignment=pid, finding_count=99)
    assert ana.laboratory_samples_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_sample_type": {"soil": 1, "water": 1},
        "vial_count": 96,
        "freight_cents": 41000,
        "accessioned_aliquots_by_bench": {"Bench North": 44, "Bench South": 28},
        "assays_by_type": {"culture": 1, "elisa": 1, "pcr": 2},
        "assay_report_bp": 6667,
        "cold_chain_logs_by_state": {"breached": 1, "recording": 1, "reviewed": 1},
        "reagents_by_state": {"depleted": 1, "in_use": 1, "quarantined": 1},
        "issued_findings": 15,
    }


def test_retail_seasonal_health(engine: Engine, seed) -> None:
    main = seed(
        "seasonal_retail_consignment",
        reference="RET-A4",
        season="halloween",
        channel="online",
        carton_count=260,
        freight_cents=88000,
    )
    _place(
        seed,
        engine,
        "seasonal_retail_consignment",
        ("cancelled",),
        reference="RET-A5",
        season="easter",
        channel="wholesale",
        carton_count=70,
        freight_cents=12000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "seasonal_store_allocation",
        ("allocated", "dispatched"),
        seasonal_retail_consignment=pid,
        region_name="Scotland",
        allocated_cartons=90,
    )
    _place(
        seed,
        engine,
        "seasonal_store_allocation",
        ("allocated", "dispatched", "received"),
        seasonal_retail_consignment=pid,
        region_name="Wales",
        allocated_cartons=55,
    )
    seed(
        "seasonal_store_allocation",
        seasonal_retail_consignment=pid,
        region_name="Scotland",
        allocated_cartons=777,
    )
    _place(
        seed,
        engine,
        "seasonal_display_unit",
        ("approved", "installed"),
        seasonal_retail_consignment=pid,
        display_type="window",
    )
    _place(
        seed,
        engine,
        "seasonal_display_unit",
        ("approved",),
        seasonal_retail_consignment=pid,
        display_type="floor_stand",
    )
    seed("seasonal_display_unit", seasonal_retail_consignment=pid, display_type="counter")
    _place(
        seed,
        engine,
        "seasonal_markdown_plan",
        ("approved", "live"),
        seasonal_retail_consignment=pid,
        trigger="sell_through",
    )
    seed("seasonal_markdown_plan", seasonal_retail_consignment=pid, trigger="overstock")
    _place(
        seed,
        engine,
        "seasonal_markdown_plan",
        ("approved",),
        seasonal_retail_consignment=pid,
        trigger="damaged",
    )
    _place(
        seed,
        engine,
        "seasonal_returns_batch",
        ("received", "graded", "restocked"),
        seasonal_retail_consignment=pid,
        return_reason="unsold",
        returned_units=33,
    )
    _place(
        seed,
        engine,
        "seasonal_returns_batch",
        ("received", "graded", "liquidated"),
        seasonal_retail_consignment=pid,
        return_reason="damaged",
        returned_units=7,
    )
    _place(
        seed,
        engine,
        "seasonal_returns_batch",
        ("received",),
        seasonal_retail_consignment=pid,
        return_reason="customer_return",
        returned_units=99,
    )
    _place(
        seed,
        engine,
        "seasonal_packaging_run",
        ("proofed", "printing", "packed", "delivered"),
        seasonal_retail_consignment=pid,
        pack_count=420,
    )
    _place(
        seed,
        engine,
        "seasonal_packaging_run",
        ("proofed", "printing"),
        seasonal_retail_consignment=pid,
        pack_count=777,
    )
    assert ana.retail_seasonal_health(engine, ACTOR) == {
        "consignments_by_state": {"cancelled": 1, "planned": 1},
        "consignments_by_season": {"easter": 1, "halloween": 1},
        "carton_count": 260,
        "freight_cents": 88000,
        "allocated_cartons_by_region": {"Scotland": 90, "Wales": 55},
        "display_units_by_type": {"counter": 1, "floor_stand": 1, "window": 1},
        "markdown_plans_by_trigger": {"damaged": 1, "overstock": 1, "sell_through": 1},
        "returned_units_by_reason": {"damaged": 7, "unsold": 33},
        "delivered_packs": 420,
    }


def test_yacht_transport_health(engine: Engine, seed) -> None:
    main = seed(
        "yacht_shipment",
        reference="YHT-A6",
        vessel_type="catamaran",
        hull_material="aluminium",
        length_mm=13200,
        displacement_grams=8200000,
        freight_cents=515000,
    )
    _place(
        seed,
        engine,
        "yacht_shipment",
        ("cancelled",),
        reference="YHT-A7",
        vessel_type="motor_yacht",
        hull_material="steel",
        length_mm=21000,
        displacement_grams=999000,
        freight_cents=111000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "yacht_cradle_plan",
        ("designed", "fabricated", "fitted"),
        yacht_shipment=pid,
        cradle_type="steel_frame",
        support_count=10,
    )
    _place(
        seed,
        engine,
        "yacht_cradle_plan",
        ("designed", "fabricated", "fitted"),
        yacht_shipment=pid,
        cradle_type="timber_bunk",
        support_count=6,
    )
    _place(
        seed,
        engine,
        "yacht_cradle_plan",
        ("designed", "fabricated"),
        yacht_shipment=pid,
        cradle_type="adjustable_stand",
        support_count=99,
    )
    _place(
        seed,
        engine,
        "yacht_marine_survey",
        ("inspected", "reported", "accepted"),
        yacht_shipment=pid,
        survey_scope="hull",
    )
    _place(
        seed,
        engine,
        "yacht_marine_survey",
        ("inspected", "reported", "queried"),
        yacht_shipment=pid,
        survey_scope="machinery",
    )
    _place(
        seed,
        engine,
        "yacht_marine_survey",
        ("inspected", "reported", "accepted"),
        yacht_shipment=pid,
        survey_scope="valuation",
    )
    _place(
        seed,
        engine,
        "yacht_customs_entry",
        ("lodged", "examined", "released"),
        yacht_shipment=pid,
        regime="permanent_import",
        declared_value_cents=28000000,
    )
    _place(
        seed,
        engine,
        "yacht_customs_entry",
        ("lodged", "examined", "released"),
        yacht_shipment=pid,
        regime="transit",
        declared_value_cents=4000000,
    )
    _place(
        seed,
        engine,
        "yacht_customs_entry",
        ("lodged", "examined", "held"),
        yacht_shipment=pid,
        regime="temporary_admission",
        declared_value_cents=777,
    )
    _place(
        seed,
        engine,
        "yacht_berth_booking",
        ("reserved", "occupied"),
        yacht_shipment=pid,
        marina_name="Port Azur",
    )
    _place(
        seed,
        engine,
        "yacht_berth_booking",
        ("reserved", "occupied", "vacated"),
        yacht_shipment=pid,
        marina_name="Marina Bay",
    )
    _place(
        seed,
        engine,
        "yacht_berth_booking",
        ("reserved",),
        yacht_shipment=pid,
        marina_name="Harbour East",
    )
    _place(
        seed,
        engine,
        "yacht_handover_inspection",
        ("walked_through", "signed_off"),
        yacht_shipment=pid,
        snag_count=6,
    )
    _place(
        seed,
        engine,
        "yacht_handover_inspection",
        ("walked_through", "snagged"),
        yacht_shipment=pid,
        snag_count=99,
    )
    assert ana.yacht_transport_health(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "shipments_by_vessel_type": {"catamaran": 1, "motor_yacht": 1},
        "displacement_grams": 8200000,
        "freight_cents": 515000,
        "fitted_supports_by_cradle_type": {"steel_frame": 10, "timber_bunk": 6},
        "surveys_by_scope": {"hull": 1, "machinery": 1, "valuation": 1},
        "survey_acceptance_bp": 6667,
        "released_value_by_regime": {"permanent_import": 28000000, "transit": 4000000},
        "berth_bookings_by_state": {"occupied": 1, "reserved": 1, "vacated": 1},
        "signed_off_snags": 6,
    }


def test_aircraft_engines_health(engine: Engine, seed) -> None:
    main = seed(
        "aero_engine_consignment",
        reference="AERO-A2",
        engine_family="turboprop",
        thrust_class="regional",
        module_count=3,
        dry_weight_grams=940000,
        freight_cents=290000,
    )
    _place(
        seed,
        engine,
        "aero_engine_consignment",
        ("cancelled",),
        reference="AERO-A3",
        engine_family="apu",
        thrust_class="business",
        module_count=1,
        dry_weight_grams=120000,
        freight_cents=60000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "aero_engine_stand_allocation",
        ("allocated", "inspected", "in_use"),
        aero_engine_consignment=pid,
        stand_type="transport_stand",
    )
    _place(
        seed,
        engine,
        "aero_engine_stand_allocation",
        ("allocated",),
        aero_engine_consignment=pid,
        stand_type="shop_stand",
    )
    _place(
        seed,
        engine,
        "aero_engine_stand_allocation",
        ("allocated", "inspected"),
        aero_engine_consignment=pid,
        stand_type="bootstrap_kit",
    )
    _place(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "accepted"),
        aero_engine_consignment=pid,
        inspection_stage="pre_dispatch",
    )
    _place(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed", "escalated"),
        aero_engine_consignment=pid,
        inspection_stage="lease_return",
    )
    _place(
        seed,
        engine,
        "aero_engine_borescope_report",
        ("scoped", "reviewed"),
        aero_engine_consignment=pid,
        inspection_stage="post_arrival",
    )
    _place(
        seed,
        engine,
        "aero_engine_export_clearance",
        ("screened", "licensed"),
        aero_engine_consignment=pid,
        control_regime="dual_use",
    )
    _place(
        seed,
        engine,
        "aero_engine_export_clearance",
        ("screened", "refused"),
        aero_engine_consignment=pid,
        control_regime="military_list",
    )
    _place(
        seed,
        engine,
        "aero_engine_export_clearance",
        ("screened",),
        aero_engine_consignment=pid,
        control_regime="end_use",
    )
    _place(
        seed,
        engine,
        "aero_engine_test_cell_slot",
        ("booked", "tested", "passed"),
        aero_engine_consignment=pid,
        test_type="acceptance",
    )
    _place(
        seed,
        engine,
        "aero_engine_test_cell_slot",
        ("booked", "tested", "passed"),
        aero_engine_consignment=pid,
        test_type="vibration",
    )
    _place(
        seed,
        engine,
        "aero_engine_test_cell_slot",
        ("booked", "tested", "failed"),
        aero_engine_consignment=pid,
        test_type="leak_check",
    )
    _place(
        seed,
        engine,
        "aero_engine_shock_monitor",
        ("armed", "in_transit"),
        aero_engine_consignment=pid,
        device_type="gps_tracker",
    )
    _place(
        seed,
        engine,
        "aero_engine_shock_monitor",
        ("armed", "in_transit", "downloaded"),
        aero_engine_consignment=pid,
        device_type="temperature",
    )
    _place(
        seed,
        engine,
        "aero_engine_shock_monitor",
        ("armed", "in_transit", "flagged"),
        aero_engine_consignment=pid,
        device_type="shock_tilt",
    )
    _place(
        seed,
        engine,
        "aero_engine_release_note",
        ("signed", "issued"),
        aero_engine_consignment=pid,
        page_count=14,
    )
    _place(
        seed,
        engine,
        "aero_engine_release_note",
        ("signed", "issued", "superseded"),
        aero_engine_consignment=pid,
        page_count=9,
    )
    seed("aero_engine_release_note", aero_engine_consignment=pid, page_count=99)
    assert ana.aircraft_engines_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_family": {"apu": 1, "turboprop": 1},
        "module_count": 3,
        "freight_cents": 290000,
        "stands_by_type": {"bootstrap_kit": 1, "shop_stand": 1, "transport_stand": 1},
        "borescopes_by_stage": {"lease_return": 1, "post_arrival": 1, "pre_dispatch": 1},
        "clearances_by_regime": {"dual_use": 1, "end_use": 1, "military_list": 1},
        "test_cell_pass_bp": 6667,
        "shock_monitors_by_device": {"gps_tracker": 1, "shock_tilt": 1, "temperature": 1},
        "issued_release_pages": 14,
    }


def test_crane_hire_health(engine: Engine, seed) -> None:
    main = seed(
        "crane_hire_booking",
        reference="CRN-A8",
        crane_class="tower",
        capacity_grams=12000000,
        boom_length_mm=55000,
        hire_cents=540000,
    )
    _place(
        seed,
        engine,
        "crane_hire_booking",
        ("cancelled",),
        reference="CRN-A9",
        crane_class="spider",
        capacity_grams=3000000,
        boom_length_mm=18000,
        hire_cents=90000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "crane_hire_site_assessment",
        ("surveyed", "assessed", "approved"),
        crane_hire_booking=pid,
        access_route="North gate",
    )
    _place(
        seed,
        engine,
        "crane_hire_site_assessment",
        ("surveyed", "assessed", "rejected"),
        crane_hire_booking=pid,
        access_route="South lane",
    )
    _place(
        seed,
        engine,
        "crane_hire_site_assessment",
        ("surveyed", "assessed"),
        crane_hire_booking=pid,
        access_route="East yard",
    )
    _place(
        seed,
        engine,
        "crane_hire_operator_assignment",
        ("assigned", "briefed", "on_shift", "completed"),
        crane_hire_booking=pid,
        licence_class="cpcs_blue",
        shift_hours=14,
    )
    _place(
        seed,
        engine,
        "crane_hire_operator_assignment",
        ("assigned", "briefed", "on_shift"),
        crane_hire_booking=pid,
        licence_class="npors",
        shift_hours=9,
    )
    _place(
        seed,
        engine,
        "crane_hire_operator_assignment",
        ("assigned",),
        crane_hire_booking=pid,
        licence_class="equivalent",
        shift_hours=99,
    )
    _place(
        seed,
        engine,
        "crane_hire_ground_check",
        ("tested", "passed"),
        crane_hire_booking=pid,
        mat_type="steel_plate",
    )
    _place(
        seed,
        engine,
        "crane_hire_ground_check",
        ("tested", "passed"),
        crane_hire_booking=pid,
        mat_type="timber_mat",
    )
    _place(
        seed,
        engine,
        "crane_hire_ground_check",
        ("tested", "failed"),
        crane_hire_booking=pid,
        mat_type="composite_mat",
    )
    _place(
        seed,
        engine,
        "crane_hire_rigging_kit",
        ("inspected", "issued"),
        crane_hire_booking=pid,
        sling_type="chain",
    )
    _place(
        seed,
        engine,
        "crane_hire_rigging_kit",
        ("inspected", "issued", "returned"),
        crane_hire_booking=pid,
        sling_type="webbing",
    )
    seed("crane_hire_rigging_kit", crane_hire_booking=pid, sling_type="round_sling")
    _place(
        seed,
        engine,
        "crane_hire_offhire_record",
        ("inspected", "charged"),
        crane_hire_booking=pid,
        damage_items=4,
    )
    _place(
        seed,
        engine,
        "crane_hire_offhire_record",
        ("inspected", "charged", "closed"),
        crane_hire_booking=pid,
        damage_items=2,
    )
    seed("crane_hire_offhire_record", crane_hire_booking=pid, damage_items=99)
    assert ana.crane_hire_health(engine, ACTOR) == {
        "bookings_by_state": {"cancelled": 1, "enquired": 1},
        "bookings_by_class": {"spider": 1, "tower": 1},
        "capacity_grams": 12000000,
        "hire_cents": 540000,
        "assessments_by_state": {"approved": 1, "assessed": 1, "rejected": 1},
        "operator_hours_by_licence": {"cpcs_blue": 14, "npors": 9},
        "ground_pass_bp": 6667,
        "rigging_kits_by_sling_type": {"chain": 1, "round_sling": 1, "webbing": 1},
        "offhire_damage_items": 6,
    }


def test_modular_housing_health(engine: Engine, seed) -> None:
    main = seed(
        "modular_home_shipment",
        reference="MOD-A5",
        home_type="terraced",
        module_count=6,
        module_length_mm=9800,
        freight_cents=1240000,
    )
    _place(
        seed,
        engine,
        "modular_home_shipment",
        ("cancelled",),
        reference="MOD-A6",
        home_type="annexe",
        module_count=2,
        module_length_mm=7200,
        freight_cents=300000,
    )
    pid = main["id"]
    _place(
        seed,
        engine,
        "modular_module_manifest",
        ("itemised", "checked", "sealed"),
        modular_home_shipment=pid,
        room_type="kitchen",
        fixture_count=18,
    )
    _place(
        seed,
        engine,
        "modular_module_manifest",
        ("itemised", "checked", "sealed"),
        modular_home_shipment=pid,
        room_type="bathroom",
        fixture_count=12,
    )
    _place(
        seed,
        engine,
        "modular_module_manifest",
        ("itemised", "checked"),
        modular_home_shipment=pid,
        room_type="bedroom",
        fixture_count=99,
    )
    _place(
        seed,
        engine,
        "modular_foundation_readiness",
        ("surveyed", "ready"),
        modular_home_shipment=pid,
        foundation_type="raft",
    )
    _place(
        seed,
        engine,
        "modular_foundation_readiness",
        ("surveyed", "not_ready"),
        modular_home_shipment=pid,
        foundation_type="pile",
    )
    _place(
        seed,
        engine,
        "modular_foundation_readiness",
        ("surveyed", "ready"),
        modular_home_shipment=pid,
        foundation_type="strip",
    )
    _place(
        seed,
        engine,
        "modular_set_day_plan",
        ("briefed", "lifting", "set"),
        modular_home_shipment=pid,
        crane_hours=13,
    )
    _place(
        seed,
        engine,
        "modular_set_day_plan",
        ("briefed", "weather_delayed"),
        modular_home_shipment=pid,
        crane_hours=99,
    )
    _place(
        seed,
        engine,
        "modular_set_day_plan",
        ("briefed",),
        modular_home_shipment=pid,
        crane_hours=77,
    )
    _place(
        seed,
        engine,
        "modular_utility_hookup",
        ("booked", "connected", "certified"),
        modular_home_shipment=pid,
        utility="water",
    )
    _place(
        seed,
        engine,
        "modular_utility_hookup",
        ("booked", "connected"),
        modular_home_shipment=pid,
        utility="broadband",
    )
    _place(
        seed,
        engine,
        "modular_utility_hookup",
        ("booked", "connected", "failed"),
        modular_home_shipment=pid,
        utility="heating",
    )
    _place(
        seed,
        engine,
        "modular_handover_pack",
        ("reviewed", "issued"),
        modular_home_shipment=pid,
        manual_count=9,
    )
    _place(
        seed,
        engine,
        "modular_handover_pack",
        ("reviewed", "issued", "acknowledged"),
        modular_home_shipment=pid,
        manual_count=5,
    )
    seed("modular_handover_pack", modular_home_shipment=pid, manual_count=99)
    assert ana.modular_housing_health(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "shipments_by_home_type": {"annexe": 1, "terraced": 1},
        "module_count": 6,
        "freight_cents": 1240000,
        "sealed_fixtures_by_room": {"bathroom": 12, "kitchen": 18},
        "foundations_by_type": {"pile": 1, "raft": 1, "strip": 1},
        "foundation_readiness_bp": 6667,
        "set_crane_hours": 13,
        "utilities_by_type": {"broadband": 1, "heating": 1, "water": 1},
        "handover_manuals": 14,
    }
