"""Outcome tests for the projects catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "project_cargo",
        "in_transit>mobilised",
        {
            "reference": "PROJECT_CARGO-D1",
            "client": "project_cargo client",
            "origin": "project_cargo origin",
            "destination": "project_cargo destination",
            "heaviest_grams": 4613,
        },
    ),
    (
        "heavy_lift",
        "lifted>approved",
        {
            "description": "heavy_lift description",
            "weight_grams": 5226,
            "crane_capacity_grams": 5226,
        },
    ),
    (
        "charter",
        "fixed>quoted",
        {
            "reference": "CHARTER-D1",
            "vessel_name": "charter vessel_name",
            "charterer": "charter charterer",
            "laycan_on": "2027-04-03",
            "hire_cents": 141100,
        },
    ),
    (
        "rigging_plan",
        "executed>approved",
        {"engineer": "rigging_plan engineer", "approved_on": "2027-04-04"},
    ),
    (
        "route_survey",
        "reported>in_progress",
        {"surveyor_name": "route_survey surveyor_name", "surveyed_on": "2027-04-05"},
    ),
    (
        "lifting_permit",
        "expired>granted",
        {"authority": "lifting_permit authority", "expires_on": "2027-04-06"},
    ),
    (
        "project_milestone",
        "missed>reached",
        {
            "label": "project_milestone label",
            "expected_on": "2027-04-07",
            "reached_on": "2027-04-07",
        },
    ),
    ("project_cost", "invoiced>approved", {"kind": "freight", "amount_cents": 209600}),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_projects_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
