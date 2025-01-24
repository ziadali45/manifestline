"""Outcome tests for the shipping_emissions_trading catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_shipping_emissions_trading import (
    shipping_emissions_trading_allowance_purchase_costs,
    shipping_emissions_trading_by_scheme,
    shipping_emissions_trading_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "emissions_voyage_account",
        "surrendered>monitored",
        {
            "reference": "ETS-612",
            "scheme": "eu_ets",
            "vessel_name": "MV Northern Gale",
            "voyage_count": 48,
            "freight_cents": 3120000,
            "opened_on": "2028-11-06",
        },
    ),
    (
        "emissions_allowance_purchase",
        "settled>executed",
        {
            "code": "EAP-19",
            "allowance_kind": "spot",
            "allowance_count": 12400,
            "purchase_cents": 96400000,
            "executed_on": "2028-11-13",
        },
    ),
    (
        "emissions_monitoring_report",
        "corrected>submitted",
        {
            "code": "EMR-28",
            "fuel_grams": 3840000000,
            "co2_grams": 11960000000,
            "report_cents": 84000,
            "submitted_on": "2029-01-20",
        },
    ),
    (
        "emissions_fuel_intensity_pool",
        "dissolved>balanced",
        {
            "code": "EFIP-37",
            "pool_name": "North sea compliance pool",
            "vessel_count": 12,
            "surplus_bp": 340,
            "pooling_cents": 126000,
            "formed_on": "2028-12-04",
        },
    ),
    (
        "emissions_surcharge_invoice",
        "credited>issued",
        {
            "code": "ESI-46",
            "customer_name": "Acme exports",
            "surcharge_bp": 275,
            "invoice_cents": 412000,
            "issued_on": "2028-11-20",
        },
    ),
    (
        "emissions_verifier_engagement",
        "closed>engaged",
        {
            "code": "EVE-55",
            "verifier_name": "Maritime assurance group",
            "audit_day_count": 6,
            "engagement_cents": 218000,
            "engaged_on": "2028-11-27",
        },
    ),
    (
        "emissions_allowance_surrender",
        "rejected>submitted",
        {
            "code": "EAS-64",
            "allowance_count": 11960,
            "shortfall_count": 0,
            "surrender_cents": 46000,
            "submitted_on": "2029-03-18",
        },
    ),
    (
        "emissions_biofuel_claim",
        "credited>evidenced",
        {
            "code": "EBC-73",
            "fuel_kind": "hvo",
            "saving_bp": 8200,
            "claim_cents": 154000,
            "claimed_on": "2028-12-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_shipping_emissions_trading_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_shipping_emissions_trading_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "emissions_voyage_account",
        {
            "reference": "ETS-612-R1",
            "scheme": "eu_ets",
            "freight_cents": 3120000,
        },
        {
            "reference": "ETS-612-R2",
            "scheme": "fuel_eu",
            "freight_cents": 2080000,
        },
    )
    child = seed(
        "emissions_allowance_purchase",
        emissions_voyage_account=pid,
        code="EAP-19-R1",
        allowance_kind="spot",
        allowance_count=12400,
        purchase_cents=96400000,
    )
    engine.transition(ACTOR, "emissions_allowance_purchase", child["id"], "executed")
    engine.transition(ACTOR, "emissions_allowance_purchase", child["id"], "delivered")
    engine.transition(ACTOR, "emissions_allowance_purchase", child["id"], "settled")
    seed(
        "emissions_monitoring_report",
        emissions_voyage_account=pid,
        code="EMR-28-R1",
        report_cents=84000,
    )
    assert shipping_emissions_trading_pipeline(engine, ACTOR) == {
        "accounts_by_state": {"opened": 1, "cancelled": 1},
        "emissions_allowance_purchase_by_allowance_kind": {"spot": 1},
        "emissions_monitoring_report_by_state": {"drafted": 1},
    }
    assert shipping_emissions_trading_by_scheme(engine, ACTOR) == {
        "freight_cents_by_scheme": {"eu_ets": 3120000},
        "freight_total_cents": 5200000,
        "freight_known": 2,
    }
    assert shipping_emissions_trading_allowance_purchase_costs(engine, ACTOR) == {
        "settled_emissions_allowance_purchase_totals": {
            "purchase_cents": 96400000,
            "allowance_count": 12400,
        },
        "report_cents_by_state": {"drafted": 84000},
    }
