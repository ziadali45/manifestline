"""Outcome tests for the hospital_equipment catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_hospital_equipment import (
    hospital_equipment_by_category,
    hospital_equipment_contract_costs,
    hospital_equipment_pipeline,
)


def test_hospital_equipment_consignment_behaviour(behaviour) -> None:
    behaviour(
        "hospital_equipment_consignment",
        "installed>dispatched",
        reference="HE-720",
        equipment_category="imaging",
        priority="urgent",
        unit_count=6,
        freight_cents=1245000,
        delivery_on="2027-09-14",
    )


def test_hospital_installation_plan_behaviour(behaviour) -> None:
    behaviour(
        "hospital_installation_plan",
        "commissioned>scheduled",
        code="HIP-21",
        ward_name="radiology suite 2",
        engineer_count=5,
        installation_cents=684000,
        install_on="2027-09-16",
    )


def test_hospital_sterilisation_cycle_behaviour(behaviour) -> None:
    behaviour(
        "hospital_sterilisation_cycle",
        "passed>running",
        code="HSC-88",
        method="autoclave",
        load_count=42,
        sterilisation_cents=19300,
        cycle_on="2027-09-17",
    )


def test_hospital_calibration_record_behaviour(behaviour) -> None:
    behaviour(
        "hospital_calibration_record",
        "calibrated>in_progress",
        code="HCR-37",
        device_tag="patient monitor PM-114",
        tolerance_bp=150,
        calibration_cents=42700,
        calibrated_on="2027-09-18",
    )


def test_hospital_maintenance_contract_behaviour(behaviour) -> None:
    behaviour(
        "hospital_maintenance_contract",
        "expired>signed",
        code="HMC-12",
        provider_name="MedServe engineering",
        cover_level="comprehensive",
        visit_count=24,
        contract_cents=1890000,
        starts_on="2027-10-01",
    )


def test_hospital_loan_unit_behaviour(behaviour) -> None:
    behaviour(
        "hospital_loan_unit",
        "returned>approved",
        code="HLU-59",
        borrowing_ward="intensive care unit",
        loan_days=21,
        deposit_cents=250000,
        loaned_on="2027-09-20",
    )


def test_hospital_decommissioning_behaviour(behaviour) -> None:
    behaviour(
        "hospital_decommissioning",
        "disposed>assessed",
        code="HDC-30",
        disposal_route="resale",
        asset_count=11,
        recovered_cents=317500,
        removed_on="2027-09-25",
    )


def test_hospital_acceptance_test_behaviour(behaviour) -> None:
    behaviour(
        "hospital_acceptance_test",
        "accepted>testing",
        code="HAT-64",
        test_standard="iec60601",
        fault_count=2,
        test_cents=95800,
        tested_on="2027-09-15",
    )


def test_hospital_equipment_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "hospital_equipment_consignment",
        reference="HE-R1",
        equipment_category="imaging",
        priority="urgent",
        freight_cents=1245000,
    )
    cancelled = seed(
        "hospital_equipment_consignment",
        reference="HE-R2",
        equipment_category="beds",
        priority="routine",
        freight_cents=462000,
    )
    engine.transition(ACTOR, "hospital_equipment_consignment", cancelled["id"], "cancelled")
    child = seed(
        "hospital_maintenance_contract",
        hospital_equipment_consignment=parent["id"],
        code="HMC-R1",
        provider_name="MedServe engineering",
        cover_level="comprehensive",
        visit_count=24,
        contract_cents=1890000,
    )
    engine.transition(ACTOR, "hospital_maintenance_contract", child["id"], "signed")
    engine.transition(ACTOR, "hospital_maintenance_contract", child["id"], "active")
    seed(
        "hospital_installation_plan",
        hospital_equipment_consignment=parent["id"],
        code="HIP-R1",
        ward_name="radiology suite 2",
        installation_cents=684000,
    )
    assert hospital_equipment_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "hospital_maintenance_contract_by_cover_level": {"comprehensive": 1},
        "hospital_installation_plan_by_state": {"planned": 1},
    }
    assert hospital_equipment_by_category(engine, ACTOR) == {
        "freight_cents_by_equipment_category": {"imaging": 1245000},
        "freight_total_cents": 1707000,
        "freight_known": 2,
    }
    assert hospital_equipment_contract_costs(engine, ACTOR) == {
        "active_hospital_maintenance_contract_totals": {
            "contract_cents": 1890000,
            "visit_count": 24,
        },
        "installation_cents_by_state": {"planned": 684000},
    }
