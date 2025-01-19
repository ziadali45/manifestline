"""Outcome tests for the container_leasing catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_container_leasing import lease_damage_costs, lease_pipeline, lease_revenue

BEHAVIOUR_CASES = (
    (
        "lease_agreement",
        "expired>signed",
        {
            "reference": "LA-2027-05",
            "lessee_name": "Acme Exports",
            "starts_on": "2027-03-01",
            "ends_on": "2028-02-29",
            "units": 25,
            "monthly_rate_cents": 95000,
            "deposit_cents": 500000,
        },
    ),
    (
        "container_lease_unit",
        "damaged>on_hire",
        {
            "code": "CLU-1001",
            "equipment_type": "40hc",
            "daily_rate_cents": 3200,
            "on_hire_on": "2027-03-01",
        },
    ),
    (
        "lease_invoice_run",
        "void>generated",
        {"number": "LIR-2027-03", "period_on": "2027-03-01", "units": 25, "total_cents": 2375000},
    ),
    (
        "damage_survey",
        "disputed>surveyed",
        {
            "reference": "DS-88",
            "surveyor": "Port Survey Co",
            "severity": "major",
            "damage_count": 4,
            "survey_fee_cents": 22000,
            "surveyed_on": "2027-09-14",
        },
    ),
    (
        "repair_estimate",
        "completed>sent",
        {
            "reference": "RE-88",
            "labour_cents": 64000,
            "parts_cents": 91000,
            "total_cents": 155000,
            "repair_days": 5,
            "valid_until": "2027-10-14",
        },
    ),
    (
        "offhire_notice",
        "disputed>acknowledged",
        {
            "reference": "OHN-41",
            "depot": "Alexandria depot",
            "notice_on": "2028-01-15",
            "notice_days": 30,
            "offhire_cents": 96000,
        },
    ),
    (
        "interchange_receipt",
        "closed>signed",
        {
            "number": "EIR-5501",
            "depot": "Alexandria depot",
            "direction": "out",
            "seal_number": "SL-88123",
            "fee_cents": 3500,
            "exchanged_on": "2027-03-01",
        },
    ),
    (
        "lease_renewal",
        "rejected>negotiating",
        {
            "reference": "LRN-05",
            "new_monthly_rate_cents": 102600,
            "term_months": 12,
            "uplift_bp": 800,
            "proposed_on": "2028-01-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_container_leasing_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_container_leasing_reports_exact(engine: Engine, seed) -> None:
    agreement = seed(
        "lease_agreement",
        reference="LA-R1",
        lessee_name="Acme Exports",
        starts_on="2027-03-01",
        units=25,
        monthly_rate_cents=95000,
    )
    seed(
        "container_lease_unit",
        lease_agreement=agreement["id"],
        code="CLU-R1",
        equipment_type="40hc",
        daily_rate_cents=3200,
    )
    seed(
        "lease_invoice_run",
        lease_agreement=agreement["id"],
        number="LIR-R1",
        period_on="2027-03-01",
        units=25,
        total_cents=2375000,
    )
    unit = engine.list_rows(ACTOR, "container_lease_unit")[0]
    survey = seed(
        "damage_survey",
        container_lease_unit=unit["id"],
        reference="DS-R1",
        surveyor="Port Survey Co",
        severity="major",
        survey_fee_cents=22000,
    )
    seed(
        "repair_estimate",
        damage_survey=survey["id"],
        reference="RE-R1",
        labour_cents=64000,
        parts_cents=91000,
        total_cents=155000,
    )
    assert lease_pipeline(engine, ACTOR) == {
        "agreements_by_state": {"draft": 1},
        "units_by_type": {"40hc": 1},
        "units_by_state": {"reserved": 1},
    }
    assert lease_revenue(engine, ACTOR) == {
        "monthly_cents_by_lessee": {"Acme Exports": 95000},
        "invoiced_total_cents": 2375000,
        "invoiced_known": 1,
    }
    assert lease_damage_costs(engine, ACTOR) == {
        "survey_fee_cents_by_severity": {"major": 22000},
        "repair_totals": {"labour_cents": 64000, "parts_cents": 91000, "total_cents": 155000},
    }
