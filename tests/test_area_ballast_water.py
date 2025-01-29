"""Outcome tests for the ballast_water catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ballast_water import (
    ballast_water_pipeline,
    ballast_water_plan_cost_by_method,
    ballast_water_treatment_costs,
)

BEHAVIOUR_CASES = (
    (
        "ballast_water_plan",
        "superseded>approved",
        {
            "reference": "BWP-400",
            "vessel_name": "MV Nile Star",
            "method": "d2_treatment",
            "tank_count": 12,
            "capacity_cbm": 18400,
            "plan_cents": 260000,
            "approved_on": "2027-07-01",
        },
    ),
    (
        "ballast_treatment_run",
        "completed>treating",
        {
            "code": "BTR-36",
            "system_type": "uv",
            "volume_cbm": 6200,
            "energy_kwh": 1480,
            "treatment_cents": 41500,
            "run_on": "2027-07-09",
        },
    ),
    (
        "ballast_sampling_record",
        "compliant>sampled",
        {
            "code": "BSR-52",
            "tank_name": "No.3 port",
            "organisms_per_cbm": 4,
            "sample_fee_cents": 28900,
            "sampled_on": "2027-07-11",
        },
    ),
    (
        "ballast_discharge_log",
        "completed>discharging",
        {
            "code": "BDL-67",
            "port_name": "Alexandria",
            "volume_cbm": 5400,
            "discharge_cents": 19800,
            "discharged_on": "2027-07-12",
        },
    ),
    (
        "ballast_exemption_request",
        "granted>under_review",
        {
            "code": "BER-8",
            "route_name": "Alexandria to Limassol",
            "risk_score_bp": 1250,
            "application_cents": 64000,
            "submitted_on": "2027-07-05",
        },
    ),
    (
        "ballast_tank_inspection",
        "sound>inspected",
        {
            "code": "BTI-74",
            "tank_name": "forepeak",
            "coating_condition": "fair",
            "defect_count": 3,
            "inspection_cents": 52750,
            "inspected_on": "2027-07-15",
        },
    ),
    (
        "ballast_record_book_entry",
        "verified>signed",
        {
            "code": "BRB-101",
            "officer_name": "Chief Officer R. Amin",
            "entry_count": 26,
            "admin_cents": 2400,
            "entered_on": "2027-07-13",
        },
    ),
    (
        "ballast_uptake_record",
        "completed>uptaking",
        {
            "code": "BUR-29",
            "port_name": "Port Said",
            "volume_cbm": 7100,
            "uptake_cents": 16300,
            "uptake_on": "2027-07-07",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_ballast_water_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ballast_water_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ballast_water_plan",
        {
            "reference": "BWP-R1",
            "vessel_name": "MV Nile Star",
            "method": "d2_treatment",
            "plan_cents": 260000,
        },
        {
            "reference": "BWP-R2",
            "vessel_name": "MV Delta Wave",
            "method": "d1_exchange",
            "plan_cents": 118000,
        },
    )
    child = seed(
        "ballast_treatment_run",
        ballast_water_plan=pid,
        code="BTR-R1",
        system_type="uv",
        energy_kwh=1480,
        treatment_cents=41500,
    )
    engine.transition(ACTOR, "ballast_treatment_run", child["id"], "treating")
    engine.transition(ACTOR, "ballast_treatment_run", child["id"], "completed")
    seed(
        "ballast_sampling_record",
        ballast_water_plan=pid,
        code="BSR-R1",
        tank_name="No.3 port",
        sample_fee_cents=28900,
    )
    assert ballast_water_pipeline(engine, ACTOR) == {
        "plans_by_state": {"drafted": 1, "cancelled": 1},
        "treatment_runs_by_system": {"uv": 1},
        "samples_by_state": {"requested": 1},
    }
    assert ballast_water_plan_cost_by_method(engine, ACTOR) == {
        "plan_cents_by_method": {"d2_treatment": 260000},
        "plan_total_cents": 378000,
        "plan_known": 2,
    }
    assert ballast_water_treatment_costs(engine, ACTOR) == {
        "completed_treatment_totals": {"treatment_cents": 41500, "energy_kwh": 1480},
        "sample_fee_cents_by_state": {"requested": 28900},
    }
