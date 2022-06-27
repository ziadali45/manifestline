"""Outcome tests for the projects catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_project_cargo_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_cargo",
        {
            "reference": "PROJECT_CARGO-D1",
            "client": "project_cargo client",
            "origin": "project_cargo origin",
            "destination": "project_cargo destination",
            "heaviest_grams": 4613,
        },
        invalid="in_transit",
        valid="mobilised",
        duplicate=True,
    )


def test_heavy_lift_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "heavy_lift",
        {
            "description": "heavy_lift description",
            "weight_grams": 5226,
            "crane_capacity_grams": 5226,
        },
        invalid="lifted",
        valid="approved",
    )


def test_charter_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charter",
        {
            "reference": "CHARTER-D1",
            "vessel_name": "charter vessel_name",
            "charterer": "charter charterer",
            "laycan_on": "2027-04-03",
            "hire_cents": 141100,
        },
        invalid="fixed",
        valid="quoted",
        duplicate=True,
    )


def test_rigging_plan_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rigging_plan",
        {"engineer": "rigging_plan engineer", "approved_on": "2027-04-04"},
        invalid="executed",
        valid="approved",
    )


def test_route_survey_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "route_survey",
        {"surveyor_name": "route_survey surveyor_name", "surveyed_on": "2027-04-05"},
        invalid="reported",
        valid="in_progress",
    )


def test_lifting_permit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lifting_permit",
        {"authority": "lifting_permit authority", "expires_on": "2027-04-06"},
        invalid="expired",
        valid="granted",
    )


def test_project_milestone_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_milestone",
        {
            "label": "project_milestone label",
            "expected_on": "2027-04-07",
            "reached_on": "2027-04-07",
        },
        invalid="missed",
        valid="reached",
    )


def test_project_cost_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "project_cost",
        {"kind": "freight", "amount_cents": 209600},
        invalid="invoiced",
        valid="approved",
    )
