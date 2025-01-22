"""Outcome tests for the fumigation catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_fumigation import (
    fumigation_pipeline,
    fumigation_revenue,
    treatment_compliance,
)

BEHAVIOUR_CASES = (
    (
        "treatment_provider",
        "suspended>accredited",
        {
            "code": "FUM-EG-07",
            "provider_name": "Delta Fumigation Services",
            "country": "EG",
            "accreditation_no": "NPPO-EG-447",
            "licence_expires_on": "2027-12-31",
            "crew_count": 5,
            "day_rate_cents": 65000,
        },
    ),
    (
        "fumigation_order",
        "in_treatment>scheduled",
        {
            "reference": "FMO-663",
            "commodity": "Sesame seed, bagged",
            "fumigant": "phosphine",
            "dose_grams": 1200,
            "quoted_cents": 48000,
            "treatment_on": "2027-02-15",
        },
    ),
    (
        "treatment_certificate",
        "amended>issued",
        {
            "number": "TC-2027-091",
            "issued_on": "2027-02-22",
            "standard": "importing_country",
            "exposure_hours": 168,
            "fee_cents": 7500,
        },
    ),
    (
        "gas_reading",
        "cleared>within_range",
        {
            "reference": "GAS-3308",
            "reading_ppm": 850,
            "taken_on": "2027-02-17",
            "location": "Container door, top probe",
            "probe_count": 4,
        },
    ),
    (
        "ventilation_record",
        "cleared>ventilating",
        {
            "reference": "VEN-412",
            "started_on": "2027-02-22",
            "clearance_ppm": 1,
            "fans_count": 2,
            "duration_hours": 9,
        },
    ),
    (
        "phytosanitary_cert",
        "issued>inspected",
        {
            "number": "PC-EG-88120",
            "commodity": "Sesame seed, bagged",
            "origin_country": "EG",
            "inspected_on": "2027-02-23",
            "fee_cents": 12000,
        },
    ),
    (
        "reinspection",
        "passed>scheduled",
        {
            "reference": "REI-057",
            "reason": "certificate_query",
            "requested_on": "2027-02-25",
            "live_pests_count": 0,
            "fee_cents": 15000,
        },
    ),
    (
        "fumigation_invoice",
        "paid>issued",
        {
            "number": "FINV-2291",
            "amount_cents": 55500,
            "due_on": "2027-03-24",
            "gas_cost_cents": 19500,
            "labour_cents": 28500,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_fumigation_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_fumigation_pipeline_report(engine: Engine, seed) -> None:
    seed("fumigation_order", fumigant="phosphine", quoted_cents=48_000)
    scheduled = seed("fumigation_order", fumigant="heat", quoted_cents=62_000)
    engine.transition(ACTOR, "fumigation_order", scheduled["id"], "scheduled")
    assert fumigation_pipeline(engine, ACTOR) == {
        "orders_by_state": {"booked": 1, "scheduled": 1},
        "quoted_by_fumigant_cents": {"phosphine": 48_000, "heat": 62_000},
    }


def test_treatment_compliance_report(engine: Engine, seed) -> None:
    order = seed("fumigation_order")
    seed("treatment_certificate", fumigation_order=order["id"])
    seed("gas_reading", fumigation_order=order["id"], reading_ppm=850)
    seed(
        "reinspection",
        fumigation_order=order["id"],
        reason="certificate_query",
    )
    assert treatment_compliance(engine, ACTOR) == {
        "certificates_by_state": {"draft": 1},
        "readings_by_state": {"recorded": 1},
        "reinspections_by_reason": {"certificate_query": 1},
    }


def test_fumigation_revenue_report(engine: Engine, seed) -> None:
    order = seed("fumigation_order")
    seed(
        "fumigation_invoice",
        fumigation_order=order["id"],
        amount_cents=55_500,
        gas_cost_cents=19_500,
        labour_cents=28_500,
    )
    paid = seed(
        "fumigation_invoice",
        fumigation_order=order["id"],
        amount_cents=30_000,
        gas_cost_cents=10_000,
        labour_cents=15_000,
    )
    for target in ("issued", "paid"):
        engine.transition(ACTOR, "fumigation_invoice", paid["id"], target)
    seed("phytosanitary_cert", fee_cents=12_000)
    assert fumigation_revenue(engine, ACTOR) == {
        "invoiced_by_state_cents": {"draft": 55_500, "paid": 30_000},
        "costs": {"gas_cost_cents": 29_500, "labour_cents": 43_500},
        "phytosanitary_fees_cents": 12_000,
        "phytosanitary_certs_known": 1,
    }
