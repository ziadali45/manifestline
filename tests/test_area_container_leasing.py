"""Outcome tests for the container_leasing catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_container_leasing import lease_damage_costs, lease_pipeline, lease_revenue


def test_lease_agreement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lease_agreement",
        {
            "reference": "LA-2027-05",
            "lessee_name": "Acme Exports",
            "starts_on": "2027-03-01",
            "ends_on": "2028-02-29",
            "units": 25,
            "monthly_rate_cents": 95000,
            "deposit_cents": 500000,
        },
        invalid="expired",
        valid="signed",
        duplicate=True,
    )


def test_container_lease_unit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "container_lease_unit",
        {
            "code": "CLU-1001",
            "equipment_type": "40hc",
            "daily_rate_cents": 3200,
            "on_hire_on": "2027-03-01",
        },
        invalid="damaged",
        valid="on_hire",
        duplicate=True,
    )


def test_lease_invoice_run_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lease_invoice_run",
        {"number": "LIR-2027-03", "period_on": "2027-03-01", "units": 25, "total_cents": 2375000},
        invalid="void",
        valid="generated",
        duplicate=True,
    )


def test_damage_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "damage_survey",
        {
            "reference": "DS-88",
            "surveyor": "Port Survey Co",
            "severity": "major",
            "damage_count": 4,
            "survey_fee_cents": 22000,
            "surveyed_on": "2027-09-14",
        },
        invalid="disputed",
        valid="surveyed",
        duplicate=True,
    )


def test_repair_estimate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "repair_estimate",
        {
            "reference": "RE-88",
            "labour_cents": 64000,
            "parts_cents": 91000,
            "total_cents": 155000,
            "repair_days": 5,
            "valid_until": "2027-10-14",
        },
        invalid="completed",
        valid="sent",
        duplicate=True,
    )


def test_offhire_notice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "offhire_notice",
        {
            "reference": "OHN-41",
            "depot": "Alexandria depot",
            "notice_on": "2028-01-15",
            "notice_days": 30,
            "offhire_cents": 96000,
        },
        invalid="disputed",
        valid="acknowledged",
        duplicate=True,
    )


def test_interchange_receipt_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "interchange_receipt",
        {
            "number": "EIR-5501",
            "depot": "Alexandria depot",
            "direction": "out",
            "seal_number": "SL-88123",
            "fee_cents": 3500,
            "exchanged_on": "2027-03-01",
        },
        invalid="closed",
        valid="signed",
        duplicate=True,
    )


def test_lease_renewal_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lease_renewal",
        {
            "reference": "LRN-05",
            "new_monthly_rate_cents": 102600,
            "term_months": 12,
            "uplift_bp": 800,
            "proposed_on": "2028-01-20",
        },
        invalid="rejected",
        valid="negotiating",
        duplicate=True,
    )


def test_container_leasing_reports_exact(engine: Engine) -> None:
    agreement = make(
        engine,
        "lease_agreement",
        reference="LA-R1",
        lessee_name="Acme Exports",
        starts_on="2027-03-01",
        units=25,
        monthly_rate_cents=95000,
    )
    make(
        engine,
        "container_lease_unit",
        lease_agreement=agreement["id"],
        code="CLU-R1",
        equipment_type="40hc",
        daily_rate_cents=3200,
    )
    make(
        engine,
        "lease_invoice_run",
        lease_agreement=agreement["id"],
        number="LIR-R1",
        period_on="2027-03-01",
        units=25,
        total_cents=2375000,
    )
    unit = engine.list_rows(ACTOR, "container_lease_unit")[0]
    survey = make(
        engine,
        "damage_survey",
        container_lease_unit=unit["id"],
        reference="DS-R1",
        surveyor="Port Survey Co",
        severity="major",
        survey_fee_cents=22000,
    )
    make(
        engine,
        "repair_estimate",
        damage_survey=survey["id"],
        reference="RE-R1",
        labour_cents=64000,
        parts_cents=91000,
        total_cents=155000,
    )
    assert lease_pipeline(engine, ACTOR) == {
        "agreements_by_state": {"draft": 1},
        "units_by_type": {"40hc": 1},
        "units_by_state": {"reserved": 1},
    }
    assert lease_revenue(engine, ACTOR) == {
        "monthly_cents_by_lessee": {"Acme Exports": 95000},
        "invoiced_total_cents": 2375000,
        "invoiced_known": 1,
    }
    assert lease_damage_costs(engine, ACTOR) == {
        "survey_fee_cents_by_severity": {"major": 22000},
        "repair_totals": {"labour_cents": 64000, "parts_cents": 91000, "total_cents": 155000},
    }
