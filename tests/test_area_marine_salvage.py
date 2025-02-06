"""Outcome tests for the marine_salvage catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_marine_salvage import (
    salvage_costs,
    salvage_pipeline,
    salvage_value_by_casualty,
)

BEHAVIOUR_CASES = (
    (
        "salvage_case",
        "settled>contracted",
        {
            "reference": "SALV-101",
            "vessel_name": "MV Coral Trader",
            "casualty_kind": "grounding",
            "location": "Ras Gharib reef",
            "salved_value_cents": 1850000000,
            "award_bp": 1250,
            "reported_on": "2027-04-02",
        },
    ),
    (
        "salvage_tug_deployment",
        "demobilised>sailing",
        {
            "code": "STD-21",
            "tug_name": "Ocean Guardian",
            "bollard_pull_tonnes": 185,
            "day_rate_cents": 4200000,
            "deployed_on": "2027-04-03",
        },
    ),
    (
        "wreck_survey",
        "accepted>diving",
        {
            "code": "WS-8",
            "surveyor": "L. Mansour",
            "depth_mm": 18400,
            "visibility_mm": 6500,
            "surveyed_on": "2027-04-04",
            "fee_cents": 975000,
        },
    ),
    (
        "refloat_plan",
        "executed>approved",
        {
            "reference": "RFP-3",
            "method": "lightering",
            "tide_window_hours": 7,
            "planned_on": "2027-04-06",
            "estimated_cents": 64000000,
        },
    ),
    (
        "salvage_security",
        "released>posted",
        {
            "reference": "SEC-44",
            "security_kind": "club_letter",
            "amount_cents": 231250000,
            "posted_on": "2027-04-05",
            "expires_on": "2027-10-05",
        },
    ),
    (
        "pollution_containment",
        "stood_down>booming",
        {
            "code": "POL-6",
            "boom_length_mm": 850000,
            "recovered_grams": 4200000,
            "deployed_on": "2027-04-03",
            "cost_cents": 18800000,
        },
    ),
    (
        "salvage_award_assessment",
        "final>heard",
        {
            "reference": "SAA-2",
            "claimed_cents": 231250000,
            "awarded_cents": 198400000,
            "hearing_on": "2027-09-14",
            "arbitrator": "J. Whitcombe",
        },
    ),
    (
        "casualty_cargo_discharge",
        "cleared>stripping",
        {
            "code": "CCD-17",
            "packages_count": 640,
            "discharged_on": "2027-04-09",
            "handling_cents": 12750000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_marine_salvage_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_marine_salvage_reports_exact(engine: Engine, seed) -> None:
    case = seed(
        "salvage_case",
        reference="SALV-R1",
        vessel_name="MV Coral Trader",
        casualty_kind="grounding",
        location="Ras Gharib reef",
        salved_value_cents=1850000000,
    )
    cancelled = seed(
        "salvage_case",
        reference="SALV-R2",
        vessel_name="MV North Petrel",
        casualty_kind="collision",
        location="Suez roads",
        salved_value_cents=240000000,
    )
    engine.transition(ACTOR, "salvage_case", cancelled["id"], "cancelled")
    tug = seed(
        "salvage_tug_deployment",
        salvage_case=case["id"],
        code="STD-R1",
        tug_name="Ocean Guardian",
        bollard_pull_tonnes=185,
        day_rate_cents=4200000,
    )
    engine.transition(ACTOR, "salvage_tug_deployment", tug["id"], "sailing")
    engine.transition(ACTOR, "salvage_tug_deployment", tug["id"], "on_station")
    security = seed(
        "salvage_security",
        salvage_case=case["id"],
        reference="SEC-R1",
        security_kind="club_letter",
        amount_cents=231250000,
    )
    engine.transition(ACTOR, "salvage_security", security["id"], "posted")
    assert salvage_pipeline(engine, ACTOR) == {
        "cases_by_state": {"reported": 1, "cancelled": 1},
        "tugs_by_state": {"on_station": 1},
        "containments_by_state": {},
    }
    assert salvage_value_by_casualty(engine, ACTOR) == {
        "salved_cents_by_casualty": {"grounding": 1850000000},
        "salved_total_cents": 2090000000,
        "salved_known": 2,
    }
    assert salvage_costs(engine, ACTOR) == {
        "on_station_tug_totals": {
            "day_rate_cents": 4200000,
            "bollard_pull_tonnes": 185,
        },
        "security_cents_by_state": {"posted": 231250000},
    }
