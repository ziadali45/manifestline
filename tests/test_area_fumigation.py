"""Outcome tests for the fumigation catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_fumigation import (
    fumigation_pipeline,
    fumigation_revenue,
    treatment_compliance,
)


def test_treatment_provider_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "treatment_provider",
        code="FUM-EG-07",
        provider_name="Delta Fumigation Services",
        country="EG",
        accreditation_no="NPPO-EG-447",
        licence_expires_on="2027-12-31",
        crew_count=5,
        day_rate_cents=65000,
    )
    assert row["state"] == "applied"
    assert row["code"] == "FUM-EG-07"
    assert row["provider_name"] == "Delta Fumigation Services"
    assert row["country"] == "EG"
    assert row["accreditation_no"] == "NPPO-EG-447"
    assert row["licence_expires_on"] == "2027-12-31"
    assert row["crew_count"] == 5
    assert row["day_rate_cents"] == 65000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "treatment_provider", row["id"], "suspended")
    moved = engine.transition(ACTOR, "treatment_provider", row["id"], "accredited")
    assert moved["state"] == "accredited"
    with pytest.raises(DomainError):
        make(
            engine,
            "treatment_provider",
            code="FUM-EG-07",
            provider_name="Delta Fumigation Services",
            country="EG",
            accreditation_no="NPPO-EG-447",
            licence_expires_on="2027-12-31",
            crew_count=5,
            day_rate_cents=65000,
        )


def test_fumigation_order_behaviour(engine: Engine) -> None:
    treatment_provider = make(engine, "treatment_provider")
    row = make(
        engine,
        "fumigation_order",
        reference="FMO-663",
        treatment_provider=treatment_provider["id"],
        commodity="Sesame seed, bagged",
        fumigant="phosphine",
        dose_grams=1200,
        quoted_cents=48000,
        treatment_on="2027-02-15",
    )
    assert row["state"] == "booked"
    assert row["reference"] == "FMO-663"
    assert row["treatment_provider"] == treatment_provider["id"]
    assert row["commodity"] == "Sesame seed, bagged"
    assert row["fumigant"] == "phosphine"
    assert row["dose_grams"] == 1200
    assert row["quoted_cents"] == 48000
    assert row["treatment_on"] == "2027-02-15"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "fumigation_order", row["id"], "in_treatment")
    moved = engine.transition(ACTOR, "fumigation_order", row["id"], "scheduled")
    assert moved["state"] == "scheduled"
    with pytest.raises(DomainError):
        make(
            engine,
            "fumigation_order",
            reference="FMO-663",
            treatment_provider=treatment_provider["id"],
            commodity="Sesame seed, bagged",
            fumigant="phosphine",
            dose_grams=1200,
            quoted_cents=48000,
            treatment_on="2027-02-15",
        )


def test_treatment_certificate_behaviour(engine: Engine) -> None:
    fumigation_order = make(engine, "fumigation_order")
    row = make(
        engine,
        "treatment_certificate",
        number="TC-2027-091",
        fumigation_order=fumigation_order["id"],
        issued_on="2027-02-22",
        standard="importing_country",
        exposure_hours=168,
        fee_cents=7500,
    )
    assert row["state"] == "draft"
    assert row["number"] == "TC-2027-091"
    assert row["fumigation_order"] == fumigation_order["id"]
    assert row["issued_on"] == "2027-02-22"
    assert row["standard"] == "importing_country"
    assert row["exposure_hours"] == 168
    assert row["fee_cents"] == 7500
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "treatment_certificate", row["id"], "amended")
    moved = engine.transition(ACTOR, "treatment_certificate", row["id"], "issued")
    assert moved["state"] == "issued"
    with pytest.raises(DomainError):
        make(
            engine,
            "treatment_certificate",
            number="TC-2027-091",
            fumigation_order=fumigation_order["id"],
            issued_on="2027-02-22",
            standard="importing_country",
            exposure_hours=168,
            fee_cents=7500,
        )


def test_gas_reading_behaviour(engine: Engine) -> None:
    fumigation_order = make(engine, "fumigation_order")
    row = make(
        engine,
        "gas_reading",
        reference="GAS-3308",
        fumigation_order=fumigation_order["id"],
        reading_ppm=850,
        taken_on="2027-02-17",
        location="Container door, top probe",
        probe_count=4,
    )
    assert row["state"] == "recorded"
    assert row["reference"] == "GAS-3308"
    assert row["fumigation_order"] == fumigation_order["id"]
    assert row["reading_ppm"] == 850
    assert row["taken_on"] == "2027-02-17"
    assert row["location"] == "Container door, top probe"
    assert row["probe_count"] == 4
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "gas_reading", row["id"], "cleared")
    moved = engine.transition(ACTOR, "gas_reading", row["id"], "within_range")
    assert moved["state"] == "within_range"
    with pytest.raises(DomainError):
        make(
            engine,
            "gas_reading",
            reference="GAS-3308",
            fumigation_order=fumigation_order["id"],
            reading_ppm=850,
            taken_on="2027-02-17",
            location="Container door, top probe",
            probe_count=4,
        )


def test_ventilation_record_behaviour(engine: Engine) -> None:
    fumigation_order = make(engine, "fumigation_order")
    row = make(
        engine,
        "ventilation_record",
        reference="VEN-412",
        fumigation_order=fumigation_order["id"],
        started_on="2027-02-22",
        clearance_ppm=1,
        fans_count=2,
        duration_hours=9,
    )
    assert row["state"] == "started"
    assert row["reference"] == "VEN-412"
    assert row["fumigation_order"] == fumigation_order["id"]
    assert row["started_on"] == "2027-02-22"
    assert row["clearance_ppm"] == 1
    assert row["fans_count"] == 2
    assert row["duration_hours"] == 9
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "ventilation_record", row["id"], "cleared")
    moved = engine.transition(ACTOR, "ventilation_record", row["id"], "ventilating")
    assert moved["state"] == "ventilating"
    with pytest.raises(DomainError):
        make(
            engine,
            "ventilation_record",
            reference="VEN-412",
            fumigation_order=fumigation_order["id"],
            started_on="2027-02-22",
            clearance_ppm=1,
            fans_count=2,
            duration_hours=9,
        )


def test_phytosanitary_cert_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "phytosanitary_cert",
        number="PC-EG-88120",
        commodity="Sesame seed, bagged",
        origin_country="EG",
        inspected_on="2027-02-23",
        fee_cents=12000,
    )
    assert row["state"] == "applied"
    assert row["number"] == "PC-EG-88120"
    assert row["commodity"] == "Sesame seed, bagged"
    assert row["origin_country"] == "EG"
    assert row["inspected_on"] == "2027-02-23"
    assert row["fee_cents"] == 12000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "phytosanitary_cert", row["id"], "issued")
    moved = engine.transition(ACTOR, "phytosanitary_cert", row["id"], "inspected")
    assert moved["state"] == "inspected"
    with pytest.raises(DomainError):
        make(
            engine,
            "phytosanitary_cert",
            number="PC-EG-88120",
            commodity="Sesame seed, bagged",
            origin_country="EG",
            inspected_on="2027-02-23",
            fee_cents=12000,
        )


def test_reinspection_behaviour(engine: Engine) -> None:
    fumigation_order = make(engine, "fumigation_order")
    row = make(
        engine,
        "reinspection",
        reference="REI-057",
        fumigation_order=fumigation_order["id"],
        reason="certificate_query",
        requested_on="2027-02-25",
        live_pests_count=0,
        fee_cents=15000,
    )
    assert row["state"] == "requested"
    assert row["reference"] == "REI-057"
    assert row["fumigation_order"] == fumigation_order["id"]
    assert row["reason"] == "certificate_query"
    assert row["requested_on"] == "2027-02-25"
    assert row["live_pests_count"] == 0
    assert row["fee_cents"] == 15000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "reinspection", row["id"], "passed")
    moved = engine.transition(ACTOR, "reinspection", row["id"], "scheduled")
    assert moved["state"] == "scheduled"
    with pytest.raises(DomainError):
        make(
            engine,
            "reinspection",
            reference="REI-057",
            fumigation_order=fumigation_order["id"],
            reason="certificate_query",
            requested_on="2027-02-25",
            live_pests_count=0,
            fee_cents=15000,
        )


def test_fumigation_invoice_behaviour(engine: Engine) -> None:
    fumigation_order = make(engine, "fumigation_order")
    row = make(
        engine,
        "fumigation_invoice",
        number="FINV-2291",
        fumigation_order=fumigation_order["id"],
        amount_cents=55500,
        due_on="2027-03-24",
        gas_cost_cents=19500,
        labour_cents=28500,
    )
    assert row["state"] == "draft"
    assert row["number"] == "FINV-2291"
    assert row["fumigation_order"] == fumigation_order["id"]
    assert row["amount_cents"] == 55500
    assert row["due_on"] == "2027-03-24"
    assert row["gas_cost_cents"] == 19500
    assert row["labour_cents"] == 28500
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "fumigation_invoice", row["id"], "paid")
    moved = engine.transition(ACTOR, "fumigation_invoice", row["id"], "issued")
    assert moved["state"] == "issued"
    with pytest.raises(DomainError):
        make(
            engine,
            "fumigation_invoice",
            number="FINV-2291",
            fumigation_order=fumigation_order["id"],
            amount_cents=55500,
            due_on="2027-03-24",
            gas_cost_cents=19500,
            labour_cents=28500,
        )


def test_fumigation_pipeline_report(engine: Engine) -> None:
    make(engine, "fumigation_order", fumigant="phosphine", quoted_cents=48_000)
    scheduled = make(engine, "fumigation_order", fumigant="heat", quoted_cents=62_000)
    engine.transition(ACTOR, "fumigation_order", scheduled["id"], "scheduled")
    assert fumigation_pipeline(engine, ACTOR) == {
        "orders_by_state": {"booked": 1, "scheduled": 1},
        "quoted_by_fumigant_cents": {"phosphine": 48_000, "heat": 62_000},
    }


def test_treatment_compliance_report(engine: Engine) -> None:
    order = make(engine, "fumigation_order")
    make(engine, "treatment_certificate", fumigation_order=order["id"])
    make(engine, "gas_reading", fumigation_order=order["id"], reading_ppm=850)
    make(
        engine,
        "reinspection",
        fumigation_order=order["id"],
        reason="certificate_query",
    )
    assert treatment_compliance(engine, ACTOR) == {
        "certificates_by_state": {"draft": 1},
        "readings_by_state": {"recorded": 1},
        "reinspections_by_reason": {"certificate_query": 1},
    }


def test_fumigation_revenue_report(engine: Engine) -> None:
    order = make(engine, "fumigation_order")
    make(
        engine,
        "fumigation_invoice",
        fumigation_order=order["id"],
        amount_cents=55_500,
        gas_cost_cents=19_500,
        labour_cents=28_500,
    )
    paid = make(
        engine,
        "fumigation_invoice",
        fumigation_order=order["id"],
        amount_cents=30_000,
        gas_cost_cents=10_000,
        labour_cents=15_000,
    )
    for target in ("issued", "paid"):
        engine.transition(ACTOR, "fumigation_invoice", paid["id"], target)
    make(engine, "phytosanitary_cert", fee_cents=12_000)
    assert fumigation_revenue(engine, ACTOR) == {
        "invoiced_by_state_cents": {"draft": 55_500, "paid": 30_000},
        "costs": {"gas_cost_cents": 29_500, "labour_cents": 43_500},
        "phytosanitary_fees_cents": 12_000,
        "phytosanitary_certs_known": 1,
    }
