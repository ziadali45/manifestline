"""Outcome tests for the container_leasing catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_container_leasing import lease_damage_costs, lease_pipeline, lease_revenue


def test_lease_agreement_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "lease_agreement",
        reference="LA-2027-05",
        lessee_name="Acme Exports",
        starts_on="2027-03-01",
        ends_on="2028-02-29",
        units=25,
        monthly_rate_cents=95000,
        deposit_cents=500000,
    )
    assert row["state"] == "draft"
    assert row["reference"] == "LA-2027-05"
    assert row["lessee_name"] == "Acme Exports"
    assert row["starts_on"] == "2027-03-01"
    assert row["ends_on"] == "2028-02-29"
    assert row["units"] == 25
    assert row["monthly_rate_cents"] == 95000
    assert row["deposit_cents"] == 500000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "lease_agreement", row["id"], "expired")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "lease_agreement",
            reference="LA-2027-05",
            lessee_name="Acme Exports",
            starts_on="2027-03-01",
            ends_on="2028-02-29",
            units=25,
            monthly_rate_cents=95000,
            deposit_cents=500000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "lease_agreement", row["id"], "signed")
    assert moved["state"] == "signed"
    assert engine.get(ACTOR, "lease_agreement", row["id"])["id"] == row["id"]


def test_container_lease_unit_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "container_lease_unit",
        code="CLU-1001",
        equipment_type="40hc",
        daily_rate_cents=3200,
        on_hire_on="2027-03-01",
    )
    assert row["state"] == "reserved"
    assert row["code"] == "CLU-1001"
    assert row["equipment_type"] == "40hc"
    assert row["daily_rate_cents"] == 3200
    assert row["on_hire_on"] == "2027-03-01"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "container_lease_unit", row["id"], "damaged")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "container_lease_unit",
            code="CLU-1001",
            equipment_type="40hc",
            daily_rate_cents=3200,
            on_hire_on="2027-03-01",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "container_lease_unit", row["id"], "on_hire")
    assert moved["state"] == "on_hire"
    assert engine.get(ACTOR, "container_lease_unit", row["id"])["id"] == row["id"]


def test_lease_invoice_run_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "lease_invoice_run",
        number="LIR-2027-03",
        period_on="2027-03-01",
        units=25,
        total_cents=2375000,
    )
    assert row["state"] == "draft"
    assert row["number"] == "LIR-2027-03"
    assert row["period_on"] == "2027-03-01"
    assert row["units"] == 25
    assert row["total_cents"] == 2375000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "lease_invoice_run", row["id"], "void")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "lease_invoice_run",
            number="LIR-2027-03",
            period_on="2027-03-01",
            units=25,
            total_cents=2375000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "lease_invoice_run", row["id"], "generated")
    assert moved["state"] == "generated"
    assert engine.get(ACTOR, "lease_invoice_run", row["id"])["id"] == row["id"]


def test_damage_survey_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "damage_survey",
        reference="DS-88",
        surveyor="Port Survey Co",
        severity="major",
        damage_count=4,
        survey_fee_cents=22000,
        surveyed_on="2027-09-14",
    )
    assert row["state"] == "booked"
    assert row["reference"] == "DS-88"
    assert row["surveyor"] == "Port Survey Co"
    assert row["severity"] == "major"
    assert row["damage_count"] == 4
    assert row["survey_fee_cents"] == 22000
    assert row["surveyed_on"] == "2027-09-14"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "damage_survey", row["id"], "disputed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "damage_survey",
            reference="DS-88",
            surveyor="Port Survey Co",
            severity="major",
            damage_count=4,
            survey_fee_cents=22000,
            surveyed_on="2027-09-14",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "damage_survey", row["id"], "surveyed")
    assert moved["state"] == "surveyed"
    assert engine.get(ACTOR, "damage_survey", row["id"])["id"] == row["id"]


def test_repair_estimate_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "repair_estimate",
        reference="RE-88",
        labour_cents=64000,
        parts_cents=91000,
        total_cents=155000,
        repair_days=5,
        valid_until="2027-10-14",
    )
    assert row["state"] == "drafted"
    assert row["reference"] == "RE-88"
    assert row["labour_cents"] == 64000
    assert row["parts_cents"] == 91000
    assert row["total_cents"] == 155000
    assert row["repair_days"] == 5
    assert row["valid_until"] == "2027-10-14"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "repair_estimate", row["id"], "completed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "repair_estimate",
            reference="RE-88",
            labour_cents=64000,
            parts_cents=91000,
            total_cents=155000,
            repair_days=5,
            valid_until="2027-10-14",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "repair_estimate", row["id"], "sent")
    assert moved["state"] == "sent"
    assert engine.get(ACTOR, "repair_estimate", row["id"])["id"] == row["id"]


def test_offhire_notice_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "offhire_notice",
        reference="OHN-41",
        depot="Alexandria depot",
        notice_on="2028-01-15",
        notice_days=30,
        offhire_cents=96000,
    )
    assert row["state"] == "issued"
    assert row["reference"] == "OHN-41"
    assert row["depot"] == "Alexandria depot"
    assert row["notice_on"] == "2028-01-15"
    assert row["notice_days"] == 30
    assert row["offhire_cents"] == 96000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "offhire_notice", row["id"], "disputed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "offhire_notice",
            reference="OHN-41",
            depot="Alexandria depot",
            notice_on="2028-01-15",
            notice_days=30,
            offhire_cents=96000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "offhire_notice", row["id"], "acknowledged")
    assert moved["state"] == "acknowledged"
    assert engine.get(ACTOR, "offhire_notice", row["id"])["id"] == row["id"]


def test_interchange_receipt_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "interchange_receipt",
        number="EIR-5501",
        depot="Alexandria depot",
        direction="out",
        seal_number="SL-88123",
        fee_cents=3500,
        exchanged_on="2027-03-01",
    )
    assert row["state"] == "issued"
    assert row["number"] == "EIR-5501"
    assert row["depot"] == "Alexandria depot"
    assert row["direction"] == "out"
    assert row["seal_number"] == "SL-88123"
    assert row["fee_cents"] == 3500
    assert row["exchanged_on"] == "2027-03-01"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "interchange_receipt", row["id"], "closed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "interchange_receipt",
            number="EIR-5501",
            depot="Alexandria depot",
            direction="out",
            seal_number="SL-88123",
            fee_cents=3500,
            exchanged_on="2027-03-01",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "interchange_receipt", row["id"], "signed")
    assert moved["state"] == "signed"
    assert engine.get(ACTOR, "interchange_receipt", row["id"])["id"] == row["id"]


def test_lease_renewal_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "lease_renewal",
        reference="LRN-05",
        new_monthly_rate_cents=102600,
        term_months=12,
        uplift_bp=800,
        proposed_on="2028-01-20",
    )
    assert row["state"] == "proposed"
    assert row["reference"] == "LRN-05"
    assert row["new_monthly_rate_cents"] == 102600
    assert row["term_months"] == 12
    assert row["uplift_bp"] == 800
    assert row["proposed_on"] == "2028-01-20"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "lease_renewal", row["id"], "rejected")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "lease_renewal",
            reference="LRN-05",
            new_monthly_rate_cents=102600,
            term_months=12,
            uplift_bp=800,
            proposed_on="2028-01-20",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "lease_renewal", row["id"], "negotiating")
    assert moved["state"] == "negotiating"
    assert engine.get(ACTOR, "lease_renewal", row["id"])["id"] == row["id"]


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
