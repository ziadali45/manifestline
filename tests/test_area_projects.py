"""Outcome tests for the projects catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_project_cargo_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_cargo",
        {
            "reference": "PROJECT_CARGO-D1",
            "client": "client value",
            "origin": "origin value",
            "destination": "destination value",
            "heaviest_grams": 5000,
        },
        invalid="in_transit",
        valid="mobilised",
        duplicate=True,
    )


def test_heavy_lift_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "heavy_lift",
        {"description": "description value", "weight_grams": 5000, "crane_capacity_grams": 5000},
        invalid="lifted",
        valid="approved",
    )


def test_charter_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charter",
        {
            "reference": "CHARTER-D1",
            "vessel_name": "vessel_name value",
            "charterer": "charterer value",
            "laycan_on": "2027-04-01",
            "hire_cents": 123400,
        },
        invalid="fixed",
        valid="quoted",
        duplicate=True,
    )


def test_rigging_plan_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rigging_plan",
        {"engineer": "engineer value", "approved_on": "2027-04-01"},
        invalid="executed",
        valid="approved",
    )


def test_route_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "route_survey",
        {"surveyor_name": "surveyor_name value", "surveyed_on": "2027-04-01"},
        invalid="reported",
        valid="in_progress",
    )


def test_lifting_permit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lifting_permit",
        {"authority": "authority value", "expires_on": "2027-04-01"},
        invalid="expired",
        valid="granted",
    )


def test_project_milestone_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_milestone",
        {"label": "label value", "expected_on": "2027-04-01", "reached_on": "2027-04-01"},
        invalid="missed",
        valid="reached",
    )


def test_project_cost_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_cost",
        {"kind": "freight", "amount_cents": 123400},
        invalid="invoiced",
        valid="approved",
    )
