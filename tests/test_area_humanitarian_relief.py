"""Outcome tests for the humanitarian_relief catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_humanitarian_relief import REGISTRY


def test_relief_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_shipment",
        "delivered>confirmed",
        reference="RS-100",
        aid_programme="winter shelter kits",
        destination_country="SD",
        freight_cents=290000,
        load_on="2027-05-01",
    )


def test_relief_supply_lot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_supply_lot",
        "allocated>received",
        code="RSL-7",
        commodity="shelter kits",
        donor_name="Nordic Aid Fund",
        unit_count=2000,
        net_grams=18000000,
        expiry_on="2028-05-01",
        value_cents=960000,
    )


def test_relief_distribution_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_distribution_record",
        "completed>ongoing",
        reference="RDR-4",
        distribution_site="Port Sudan depot",
        beneficiary_count=1500,
        distributed_on="2027-05-20",
        distribution_cents=68000,
    )


def test_donor_reporting_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "donor_reporting_record",
        "accepted>submitted",
        reference="DRR-2",
        donor_name="Nordic Aid Fund",
        report_kind="interim",
        due_on="2027-06-15",
        submitted_on="2027-06-10",
        preparation_cents=12000,
    )


def test_relief_warehouse_receipt_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_warehouse_receipt",
        "released>received",
        code="RWR-9",
        warehouse_name="Port Sudan Central Warehouse",
        received_units=1980,
        received_on="2027-05-18",
        storage_cents=24000,
    )


def test_cold_box_assignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cold_box_assignment",
        "returned>packed",
        code="CBA-13",
        box_serial="CB-4471",
        coolant_packs=24,
        assigned_on="2027-05-02",
        hire_cents=31000,
        return_due_on="2027-06-02",
    )


def test_relief_needs_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_needs_assessment",
        "reported>fieldwork",
        reference="RNA-5",
        assessment_area="Red Sea State",
        household_count=3200,
        priority="critical",
        assessed_on="2027-04-20",
        assessment_cents=45000,
    )


def test_relief_convoy_escort_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "relief_convoy_escort",
        "completed>approved",
        reference="RCE-6",
        escort_provider="Safe Passage Logistics",
        vehicle_count=4,
        departure_on="2027-05-19",
        escort_cents=92000,
    )


def test_humanitarian_relief_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine,
        "relief_shipment",
        reference="RS-R1",
        aid_programme="winter shelter kits",
        destination_country="SD",
        freight_cents=290000,
    )
    cancelled = make(
        engine,
        "relief_shipment",
        reference="RS-R2",
        aid_programme="school feeding",
        destination_country="TD",
        freight_cents=80000,
    )
    engine.transition(ACTOR, "relief_shipment", cancelled["id"], "cancelled")
    make(
        engine,
        "relief_supply_lot",
        relief_shipment=shipment["id"],
        code="RSL-R1",
        commodity="shelter kits",
        donor_name="Nordic Aid Fund",
        unit_count=2000,
        value_cents=960000,
    )
    make(
        engine,
        "relief_needs_assessment",
        relief_shipment=shipment["id"],
        reference="RNA-R1",
        assessment_area="Red Sea State",
        household_count=3200,
        priority="critical",
    )
    distribution = make(
        engine,
        "relief_distribution_record",
        relief_shipment=shipment["id"],
        reference="RDR-R1",
        distribution_site="Port Sudan depot",
        beneficiary_count=1500,
        distribution_cents=68000,
    )
    engine.transition(ACTOR, "relief_distribution_record", distribution["id"], "ongoing")
    engine.transition(ACTOR, "relief_distribution_record", distribution["id"], "completed")
    assert REGISTRY["humanitarian-relief-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"requested": 1, "cancelled": 1},
        "lots_by_state": {"pledged": 1},
        "assessments_by_priority": {"critical": 1},
    }
    assert REGISTRY["humanitarian-relief-freight-by-programme"](engine, ACTOR) == {
        "freight_cents_by_programme": {"winter shelter kits": 290000},
        "shipments_by_programme": {"winter shelter kits": 1, "school feeding": 1},
        "freight_total": 370000,
        "freight_total_known": 2,
    }
    assert REGISTRY["humanitarian-relief-distribution-costs"](engine, ACTOR) == {
        "completed_distribution_totals": {"distribution_cents": 68000, "beneficiary_count": 1500},
        "lot_value_cents_by_state": {"pledged": 960000},
    }
