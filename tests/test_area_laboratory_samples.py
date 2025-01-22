"""Outcome tests for the laboratory_samples catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_laboratory_samples import (
    laboratory_samples_assay_costs,
    laboratory_samples_by_type,
    laboratory_samples_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "lab_sample_consignment",
        "archived>collected",
        {
            "reference": "LS-315",
            "sample_type": "blood",
            "hazard_class": "biohazard",
            "vial_count": 480,
            "freight_cents": 286000,
            "dispatch_on": "2027-08-23",
        },
    ),
    (
        "lab_accession_record",
        "accessioned>checked",
        {
            "code": "LAR-41",
            "bench_name": "haematology bench 3",
            "aliquot_count": 960,
            "accession_cents": 37400,
            "accessioned_on": "2027-08-24",
        },
    ),
    (
        "lab_assay_run",
        "reported>prepared",
        {
            "code": "LAS-77",
            "assay_type": "pcr",
            "replicate_count": 384,
            "assay_cents": 512600,
            "run_on": "2027-08-25",
        },
    ),
    (
        "lab_cold_chain_log",
        "reviewed>recording",
        {
            "code": "LCL-19",
            "logger_tag": "temperature logger T-08",
            "excursion_minutes": 0,
            "cold_chain_cents": 12800,
            "logged_on": "2027-08-24",
        },
    ),
    (
        "lab_reagent_lot",
        "depleted>received",
        {
            "code": "LRL-52",
            "reagent_name": "extraction buffer kit",
            "lot_grams": 12500,
            "reagent_cents": 243900,
            "expires_on": "2028-02-29",
        },
    ),
    (
        "lab_custody_handover",
        "delivered>signed",
        {
            "code": "LCH-26",
            "courier_name": "Northgate medical couriers",
            "seal_count": 8,
            "handover_cents": 21900,
            "handed_on": "2027-08-23",
        },
    ),
    (
        "lab_retention_disposal",
        "disposed>due",
        {
            "code": "LRD-68",
            "disposal_method": "incineration",
            "retained_days": 90,
            "disposal_cents": 46100,
            "disposed_on": "2027-11-22",
        },
    ),
    (
        "lab_result_report",
        "issued>reviewed",
        {
            "code": "LRR-93",
            "reporting_scientist": "Dr. L. Haddad",
            "finding_count": 17,
            "report_cents": 68500,
            "issued_on": "2027-08-27",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_laboratory_samples_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_laboratory_samples_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lab_sample_consignment",
        {
            "reference": "LS-R1",
            "sample_type": "blood",
            "hazard_class": "biohazard",
            "freight_cents": 286000,
        },
        {
            "reference": "LS-R2",
            "sample_type": "water",
            "hazard_class": "none",
            "freight_cents": 97400,
        },
    )
    child = seed(
        "lab_assay_run",
        lab_sample_consignment=pid,
        code="LAS-R1",
        assay_type="pcr",
        replicate_count=384,
        assay_cents=512600,
    )
    engine.transition(ACTOR, "lab_assay_run", child["id"], "prepared")
    engine.transition(ACTOR, "lab_assay_run", child["id"], "running")
    seed(
        "lab_accession_record",
        lab_sample_consignment=pid,
        code="LAR-R1",
        bench_name="haematology bench 3",
        accession_cents=37400,
    )
    assert laboratory_samples_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "lab_assay_run_by_assay_type": {"pcr": 1},
        "lab_accession_record_by_state": {"received": 1},
    }
    assert laboratory_samples_by_type(engine, ACTOR) == {
        "freight_cents_by_sample_type": {"blood": 286000},
        "freight_total_cents": 383400,
        "freight_known": 2,
    }
    assert laboratory_samples_assay_costs(engine, ACTOR) == {
        "running_lab_assay_run_totals": {"assay_cents": 512600, "replicate_count": 384},
        "accession_cents_by_state": {"received": 37400},
    }
