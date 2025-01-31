"""Outcome tests for the dangerous_goods catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_dangerous_goods import (
    dangerous_goods_freight_by_hazard_class,
    dangerous_goods_incident_costs,
    dangerous_goods_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "hazmat_consignment",
        "delivered>accepted",
        {
            "reference": "DG-100",
            "hazard_class": "flammable",
            "un_number": "UN1203",
            "packing_group": "II",
            "net_mass_grams": 18400000,
            "freight_cents": 365000,
            "load_on": "2027-04-06",
        },
    ),
    (
        "dg_classification_review",
        "confirmed>under_review",
        {
            "code": "DGC-11",
            "substance_name": "acetone solution",
            "subsidiary_risk": "none recorded",
            "review_fee_cents": 18500,
            "reviewed_on": "2027-04-01",
            "flashpoint_celsius": "-18",
        },
    ),
    (
        "hazmat_package_check",
        "passed>inspected",
        {
            "code": "HPC-22",
            "package_type": "drum",
            "package_count": 48,
            "defect_count": 2,
            "check_fee_cents": 12400,
            "checked_on": "2027-04-02",
        },
    ),
    (
        "dg_segregation_plan",
        "applied>approved",
        {
            "code": "DSP-5",
            "stowage_category": "b",
            "separation_metres": 6,
            "incompatible_count": 3,
            "planning_cents": 9800,
            "planned_on": "2027-04-03",
        },
    ),
    (
        "dg_placard_record",
        "affixed>printed",
        {
            "code": "DPL-8",
            "placard_class": "class 3",
            "placard_count": 4,
            "label_cents": 3600,
            "affixed_on": "2027-04-04",
        },
    ),
    (
        "dg_emergency_response",
        "closed>responding",
        {
            "code": "DER-3",
            "incident_type": "leak",
            "response_minutes": 55,
            "cleanup_cents": 142000,
            "raised_on": "2027-04-07",
        },
    ),
    (
        "dg_competency_record",
        "certified>trained",
        {
            "code": "DCT-19",
            "trainee_name": "L. Farouk",
            "course_hours": 16,
            "score_bp": 9200,
            "course_cents": 27500,
            "assessed_on": "2027-03-20",
        },
    ),
    (
        "dg_acceptance_check",
        "accepted>checked",
        {
            "code": "DAC-41",
            "document_count": 6,
            "discrepancy_count": 0,
            "acceptance_cents": 7300,
            "checked_on": "2027-04-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_dangerous_goods_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_dangerous_goods_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "hazmat_consignment",
        {
            "reference": "DG-R1",
            "hazard_class": "flammable",
            "un_number": "UN1203",
            "freight_cents": 365000,
        },
        {
            "reference": "DG-R2",
            "hazard_class": "toxic",
            "un_number": "UN2811",
            "freight_cents": 140000,
        },
    )
    child = seed(
        "hazmat_package_check",
        hazmat_consignment=pid,
        code="HPC-R1",
        package_type="drum",
        defect_count=2,
        check_fee_cents=12400,
    )
    engine.transition(ACTOR, "hazmat_package_check", child["id"], "inspected")
    engine.transition(ACTOR, "hazmat_package_check", child["id"], "passed")
    seed(
        "dg_classification_review",
        hazmat_consignment=pid,
        code="DGC-R1",
        substance_name="acetone solution",
        review_fee_cents=18500,
    )
    assert dangerous_goods_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"declared": 1, "cancelled": 1},
        "package_checks_by_type": {"drum": 1},
        "classification_reviews_by_state": {"requested": 1},
    }
    assert dangerous_goods_freight_by_hazard_class(engine, ACTOR) == {
        "freight_cents_by_hazard_class": {"flammable": 365000},
        "freight_total_cents": 505000,
        "freight_known": 2,
    }
    assert dangerous_goods_incident_costs(engine, ACTOR) == {
        "passed_package_check_totals": {"check_fee_cents": 12400, "defect_count": 2},
        "review_fee_cents_by_state": {"requested": 18500},
    }
