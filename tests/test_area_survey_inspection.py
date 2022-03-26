"""Outcome tests for the survey inspection catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_survey_inspection import (
    survey_damage_mix,
    survey_fees,
    survey_pipeline,
)


def test_cargo_survey_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "cargo_survey",
        reference="SUR-1044",
        survey_kind="loading",
        location="Alexandria port, berth 42",
        instructed_on="2027-02-18",
        fee_cents=95000,
    )
    assert row["state"] == "instructed"
    assert row["reference"] == "SUR-1044"
    assert row["survey_kind"] == "loading"
    assert row["location"] == "Alexandria port, berth 42"
    assert row["instructed_on"] == "2027-02-18"
    assert row["fee_cents"] == 95000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "cargo_survey", row["id"], "attended")
    moved = engine.transition(ACTOR, "cargo_survey", row["id"], "scheduled")
    assert moved["state"] == "scheduled"
    with pytest.raises(DomainError):
        make(
            engine,
            "cargo_survey",
            reference="SUR-1044",
            survey_kind="loading",
            location="Alexandria port, berth 42",
            instructed_on="2027-02-18",
            fee_cents=95000,
        )


def test_survey_instruction_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "survey_instruction",
        reference="INS-1044-A",
        cargo_survey=cargo_survey["id"],
        instructions="Tally all bags; photograph hold before loading",
        sent_on="2027-02-18",
        attend_by_on="2027-02-20",
        contact="Duty surveyor",
    )
    assert row["state"] == "drafted"
    assert row["reference"] == "INS-1044-A"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["instructions"] == "Tally all bags; photograph hold before loading"
    assert row["sent_on"] == "2027-02-18"
    assert row["attend_by_on"] == "2027-02-20"
    assert row["contact"] == "Duty surveyor"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "survey_instruction", row["id"], "acknowledged")
    moved = engine.transition(ACTOR, "survey_instruction", row["id"], "sent")
    assert moved["state"] == "sent"
    with pytest.raises(DomainError):
        make(
            engine,
            "survey_instruction",
            reference="INS-1044-A",
            cargo_survey=cargo_survey["id"],
            instructions="Tally all bags; photograph hold before loading",
            sent_on="2027-02-18",
            attend_by_on="2027-02-20",
            contact="Duty surveyor",
        )


def test_cargo_survey_report_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "cargo_survey_report",
        number="SRPT-1044",
        cargo_survey=cargo_survey["id"],
        issued_on="2027-02-24",
        findings_count=4,
        recommendation="accept_with_remarks",
    )
    assert row["state"] == "drafted"
    assert row["number"] == "SRPT-1044"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["issued_on"] == "2027-02-24"
    assert row["findings_count"] == 4
    assert row["recommendation"] == "accept_with_remarks"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "cargo_survey_report", row["id"], "issued")
    moved = engine.transition(ACTOR, "cargo_survey_report", row["id"], "in_review")
    assert moved["state"] == "in_review"
    with pytest.raises(DomainError):
        make(
            engine,
            "cargo_survey_report",
            number="SRPT-1044",
            cargo_survey=cargo_survey["id"],
            issued_on="2027-02-24",
            findings_count=4,
            recommendation="accept_with_remarks",
        )


def test_damage_photo_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "damage_photo",
        reference="DPH-7712",
        cargo_survey=cargo_survey["id"],
        damage_kind="torn",
        file_name="sur1044-torn-bags-02.jpg",
        captured_on="2027-02-20",
        severity_bp=1200,
    )
    assert row["state"] == "captured"
    assert row["reference"] == "DPH-7712"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["damage_kind"] == "torn"
    assert row["file_name"] == "sur1044-torn-bags-02.jpg"
    assert row["captured_on"] == "2027-02-20"
    assert row["severity_bp"] == 1200
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "damage_photo", row["id"], "attached")
    moved = engine.transition(ACTOR, "damage_photo", row["id"], "reviewed")
    assert moved["state"] == "reviewed"
    with pytest.raises(DomainError):
        make(
            engine,
            "damage_photo",
            reference="DPH-7712",
            cargo_survey=cargo_survey["id"],
            damage_kind="torn",
            file_name="sur1044-torn-bags-02.jpg",
            captured_on="2027-02-20",
            severity_bp=1200,
        )


def test_quantity_survey_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "quantity_survey",
        reference="QTY-1044",
        cargo_survey=cargo_survey["id"],
        expected_count=1200,
        counted_count=1194,
        shortfall_count=6,
        unit="bags",
    )
    assert row["state"] == "instructed"
    assert row["reference"] == "QTY-1044"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["expected_count"] == 1200
    assert row["counted_count"] == 1194
    assert row["shortfall_count"] == 6
    assert row["unit"] == "bags"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "quantity_survey", row["id"], "completed")
    moved = engine.transition(ACTOR, "quantity_survey", row["id"], "counting")
    assert moved["state"] == "counting"
    with pytest.raises(DomainError):
        make(
            engine,
            "quantity_survey",
            reference="QTY-1044",
            cargo_survey=cargo_survey["id"],
            expected_count=1200,
            counted_count=1194,
            shortfall_count=6,
            unit="bags",
        )


def test_draft_survey_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "draft_survey",
        reference="DRS-208",
        vessel_name="MV Example Star",
        initial_displacement_grams=12500000000,
        final_displacement_grams=18340000000,
        cargo_grams=5840000000,
        surveyed_on="2027-02-21",
        fee_cents=140000,
    )
    assert row["state"] == "instructed"
    assert row["reference"] == "DRS-208"
    assert row["vessel_name"] == "MV Example Star"
    assert row["initial_displacement_grams"] == 12500000000
    assert row["final_displacement_grams"] == 18340000000
    assert row["cargo_grams"] == 5840000000
    assert row["surveyed_on"] == "2027-02-21"
    assert row["fee_cents"] == 140000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "draft_survey", row["id"], "final_reading")
    moved = engine.transition(ACTOR, "draft_survey", row["id"], "initial_reading")
    assert moved["state"] == "initial_reading"
    with pytest.raises(DomainError):
        make(
            engine,
            "draft_survey",
            reference="DRS-208",
            vessel_name="MV Example Star",
            initial_displacement_grams=12500000000,
            final_displacement_grams=18340000000,
            cargo_grams=5840000000,
            surveyed_on="2027-02-21",
            fee_cents=140000,
        )


def test_survey_fee_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "survey_fee",
        reference="FEE-1044",
        cargo_survey=cargo_survey["id"],
        basis="fixed",
        amount_cents=95000,
        hours_count=11,
        travel_cents=8000,
    )
    assert row["state"] == "quoted"
    assert row["reference"] == "FEE-1044"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["basis"] == "fixed"
    assert row["amount_cents"] == 95000
    assert row["hours_count"] == 11
    assert row["travel_cents"] == 8000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "survey_fee", row["id"], "invoiced")
    moved = engine.transition(ACTOR, "survey_fee", row["id"], "agreed")
    assert moved["state"] == "agreed"
    with pytest.raises(DomainError):
        make(
            engine,
            "survey_fee",
            reference="FEE-1044",
            cargo_survey=cargo_survey["id"],
            basis="fixed",
            amount_cents=95000,
            hours_count=11,
            travel_cents=8000,
        )


def test_condition_report_behaviour(engine: Engine) -> None:
    cargo_survey = make(engine, "cargo_survey")
    row = make(
        engine,
        "condition_report",
        reference="CR-5519",
        cargo_survey=cargo_survey["id"],
        condition="worn",
        defects_count=2,
        reported_on="2027-02-20",
        repair_estimate_cents=22000,
    )
    assert row["state"] == "drafted"
    assert row["reference"] == "CR-5519"
    assert row["cargo_survey"] == cargo_survey["id"]
    assert row["condition"] == "worn"
    assert row["defects_count"] == 2
    assert row["reported_on"] == "2027-02-20"
    assert row["repair_estimate_cents"] == 22000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "condition_report", row["id"], "acknowledged")
    moved = engine.transition(ACTOR, "condition_report", row["id"], "issued")
    assert moved["state"] == "issued"
    with pytest.raises(DomainError):
        make(
            engine,
            "condition_report",
            reference="CR-5519",
            cargo_survey=cargo_survey["id"],
            condition="worn",
            defects_count=2,
            reported_on="2027-02-20",
            repair_estimate_cents=22000,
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
