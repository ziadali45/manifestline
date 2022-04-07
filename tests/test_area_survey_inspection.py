"""Outcome tests for the survey_inspection catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_survey_inspection import survey_damage_mix, survey_fees, survey_pipeline


def test_cargo_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cargo_survey",
        {
            "reference": "SUR-1044",
            "survey_kind": "loading",
            "location": "Alexandria port, berth 42",
            "instructed_on": "2027-02-18",
            "fee_cents": 95000,
        },
        invalid="attended",
        valid="scheduled",
        duplicate=True,
    )


def test_survey_instruction_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "survey_instruction",
        {
            "reference": "INS-1044-A",
            "instructions": "Tally all bags; photograph hold before loading",
            "sent_on": "2027-02-18",
            "attend_by_on": "2027-02-20",
            "contact": "Duty surveyor",
        },
        invalid="acknowledged",
        valid="sent",
        duplicate=True,
    )


def test_cargo_survey_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cargo_survey_report",
        {
            "number": "SRPT-1044",
            "issued_on": "2027-02-24",
            "findings_count": 4,
            "recommendation": "accept_with_remarks",
        },
        invalid="issued",
        valid="in_review",
        duplicate=True,
    )


def test_damage_photo_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "damage_photo",
        {
            "reference": "DPH-7712",
            "damage_kind": "torn",
            "file_name": "sur1044-torn-bags-02.jpg",
            "captured_on": "2027-02-20",
            "severity_bp": 1200,
        },
        invalid="attached",
        valid="reviewed",
        duplicate=True,
    )


def test_quantity_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "quantity_survey",
        {
            "reference": "QTY-1044",
            "expected_count": 1200,
            "counted_count": 1194,
            "shortfall_count": 6,
            "unit": "bags",
        },
        invalid="completed",
        valid="counting",
        duplicate=True,
    )


def test_draft_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "draft_survey",
        {
            "reference": "DRS-208",
            "vessel_name": "MV Example Star",
            "initial_displacement_grams": 12500000000,
            "final_displacement_grams": 18340000000,
            "cargo_grams": 5840000000,
            "surveyed_on": "2027-02-21",
            "fee_cents": 140000,
        },
        invalid="final_reading",
        valid="initial_reading",
        duplicate=True,
    )


def test_survey_fee_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "survey_fee",
        {
            "reference": "FEE-1044",
            "basis": "fixed",
            "amount_cents": 95000,
            "hours_count": 11,
            "travel_cents": 8000,
        },
        invalid="invoiced",
        valid="agreed",
        duplicate=True,
    )


def test_condition_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "condition_report",
        {
            "reference": "CR-5519",
            "condition": "worn",
            "defects_count": 2,
            "reported_on": "2027-02-20",
            "repair_estimate_cents": 22000,
        },
        invalid="acknowledged",
        valid="issued",
        duplicate=True,
    )


def test_survey_pipeline_report(engine: Engine) -> None:
    instructed = make(engine, "cargo_survey")
    scheduled = make(engine, "cargo_survey")
    engine.transition(ACTOR, "cargo_survey", scheduled["id"], "scheduled")
    make(
        engine,
        "survey_fee",
        cargo_survey=instructed["id"],
        basis="fixed",
        amount_cents=95_000,
    )
    assert survey_pipeline(engine, ACTOR) == {
        "surveys_by_state": {"instructed": 1, "scheduled": 1},
        "fees_by_basis_cents": {"fixed": 95_000},
    }


def test_survey_damage_mix_report(engine: Engine) -> None:
    survey = make(engine, "cargo_survey")
    make(engine, "damage_photo", cargo_survey=survey["id"], damage_kind="torn")
    make(engine, "damage_photo", cargo_survey=survey["id"], damage_kind="wet")
    make(
        engine,
        "cargo_survey_report",
        cargo_survey=survey["id"],
        recommendation="accept_with_remarks",
    )
    make(
        engine,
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


def test_survey_fees_report(engine: Engine) -> None:
    survey = make(engine, "cargo_survey")
    make(engine, "survey_fee", cargo_survey=survey["id"], amount_cents=95_000)
    paid = make(engine, "survey_fee", cargo_survey=survey["id"], amount_cents=40_000)
    for target in ("agreed", "invoiced", "paid"):
        engine.transition(ACTOR, "survey_fee", paid["id"], target)
    make(engine, "draft_survey", fee_cents=140_000)
    make(engine, "condition_report", cargo_survey=survey["id"], condition="worn")
    assert survey_fees(engine, ACTOR) == {
        "fees_by_state_cents": {"quoted": 95_000, "paid": 40_000},
        "draft_survey_fees_cents": 140_000,
        "draft_surveys_known": 1,
        "condition_reports_by_condition": {"worn": 1},
    }
