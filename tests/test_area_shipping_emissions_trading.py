"""Outcome tests for the shipping_emissions_trading catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_shipping_emissions_trading import (
    shipping_emissions_trading_allowance_purchase_costs,
    shipping_emissions_trading_by_scheme,
    shipping_emissions_trading_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("shipping_emissions_trading")


@area_cases(BEHAVIOUR_CASES)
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
