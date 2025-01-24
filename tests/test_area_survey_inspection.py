"""Outcome tests for the survey_inspection catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_survey_inspection import survey_damage_mix, survey_fees, survey_pipeline

BEHAVIOUR_CASES = (
    (
        "cargo_survey",
        "attended>scheduled",
        {
            "reference": "SUR-1044",
            "survey_kind": "loading",
            "location": "Alexandria port, berth 42",
            "instructed_on": "2027-02-18",
            "fee_cents": 95000,
        },
    ),
    (
        "survey_instruction",
        "acknowledged>sent",
        {
            "reference": "INS-1044-A",
            "instructions": "Tally all bags; photograph hold before loading",
            "sent_on": "2027-02-18",
            "attend_by_on": "2027-02-20",
            "contact": "Duty surveyor",
        },
    ),
    (
        "cargo_survey_report",
        "issued>in_review",
        {
            "number": "SRPT-1044",
            "issued_on": "2027-02-24",
            "findings_count": 4,
            "recommendation": "accept_with_remarks",
        },
    ),
    (
        "damage_photo",
        "attached>reviewed",
        {
            "reference": "DPH-7712",
            "damage_kind": "torn",
            "file_name": "sur1044-torn-bags-02.jpg",
            "captured_on": "2027-02-20",
            "severity_bp": 1200,
        },
    ),
    (
        "quantity_survey",
        "completed>counting",
        {
            "reference": "QTY-1044",
            "expected_count": 1200,
            "counted_count": 1194,
            "shortfall_count": 6,
            "unit": "bags",
        },
    ),
    (
        "draft_survey",
        "final_reading>initial_reading",
        {
            "reference": "DRS-208",
            "vessel_name": "MV Example Star",
            "initial_displacement_grams": 12500000000,
            "final_displacement_grams": 18340000000,
            "cargo_grams": 5840000000,
            "surveyed_on": "2027-02-21",
            "fee_cents": 140000,
        },
    ),
    (
        "survey_fee",
        "invoiced>agreed",
        {
            "reference": "FEE-1044",
            "basis": "fixed",
            "amount_cents": 95000,
            "hours_count": 11,
            "travel_cents": 8000,
        },
    ),
    (
        "condition_report",
        "acknowledged>issued",
        {
            "reference": "CR-5519",
            "condition": "worn",
            "defects_count": 2,
            "reported_on": "2027-02-20",
            "repair_estimate_cents": 22000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_survey_inspection_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_survey_pipeline_report(engine: Engine, seed) -> None:
    instructed = seed("cargo_survey")
    scheduled = seed("cargo_survey")
    engine.transition(ACTOR, "cargo_survey", scheduled["id"], "scheduled")
    seed(
        "survey_fee",
        cargo_survey=instructed["id"],
        basis="fixed",
        amount_cents=95_000,
    )
    assert survey_pipeline(engine, ACTOR) == {
        "surveys_by_state": {"instructed": 1, "scheduled": 1},
        "fees_by_basis_cents": {"fixed": 95_000},
    }


def test_survey_damage_mix_report(engine: Engine, seed) -> None:
    survey = seed("cargo_survey")
    seed("damage_photo", cargo_survey=survey["id"], damage_kind="torn")
    seed("damage_photo", cargo_survey=survey["id"], damage_kind="wet")
    seed(
        "cargo_survey_report",
        cargo_survey=survey["id"],
        recommendation="accept_with_remarks",
    )
    seed(
        "quantity_survey",
        cargo_survey=survey["id"],
        expected_count=1_200,
        counted_count=1_194,
        shortfall_count=6,
    )
    assert survey_damage_mix(engine, ACTOR) == {
        "photos_by_damage_kind": {"torn": 1, "wet": 1},
        "reports_by_recommendation": {"accept_with_remarks": 1},
        "tally": {
            "expected_count": 1_200,
            "counted_count": 1_194,
            "shortfall_count": 6,
        },
    }


def test_survey_fees_report(engine: Engine, seed) -> None:
    survey = seed("cargo_survey")
    seed("survey_fee", cargo_survey=survey["id"], amount_cents=95_000)
    paid = seed("survey_fee", cargo_survey=survey["id"], amount_cents=40_000)
    for target in ("agreed", "invoiced", "paid"):
        engine.transition(ACTOR, "survey_fee", paid["id"], target)
    seed("draft_survey", fee_cents=140_000)
    seed("condition_report", cargo_survey=survey["id"], condition="worn")
    assert survey_fees(engine, ACTOR) == {
        "fees_by_state_cents": {"quoted": 95_000, "paid": 40_000},
        "draft_survey_fees_cents": 140_000,
        "draft_surveys_known": 1,
        "condition_reports_by_condition": {"worn": 1},
    }
