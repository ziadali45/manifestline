"""Outcome tests for the wine_spirits catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_wine_spirits import REGISTRY

BEHAVIOUR_CASES = (
    (
        "wine_shipment",
        "delivered>packed",
        {
            "reference": "WS-100",
            "producer_name": "Delta Vineyards",
            "beverage_type": "wine",
            "case_count": 900,
            "bottle_count": 10800,
            "freight_cents": 720000,
            "dispatch_on": "2027-04-03",
            "delivery_on": "2027-04-27",
        },
    ),
    (
        "wine_case_lot",
        "picked>stored",
        {
            "code": "WCL-7",
            "wine_name": "cabernet reserve",
            "vintage_year": 2021,
            "case_count": 300,
            "bottle_count": 3600,
            "value_cents": 5400000,
            "received_on": "2027-04-28",
        },
    ),
    (
        "spirits_excise_record",
        "approved>submitted",
        {
            "code": "SER-3",
            "excise_office": "Hamburg excise office",
            "duty_cents": 1620000,
            "bottle_count": 10800,
            "submitted_on": "2027-04-20",
        },
    ),
    (
        "wine_cellar_temperature_check",
        "passed>checking",
        {
            "code": "WCTC-9",
            "cellar_name": "Hamburg bonded cellar",
            "sensor_count": 24,
            "average_celsius": "13.5",
            "fee_cents": 45000,
            "checked_on": "2027-04-29",
        },
    ),
    (
        "bottle_breakage_claim",
        "approved>assessing",
        {"code": "BBC-4", "broken_count": 72, "claim_cents": 108000, "raised_on": "2027-04-28"},
    ),
    (
        "wine_label_approval",
        "approved>submitted",
        {
            "code": "WLA-5",
            "label_name": "cabernet reserve 2021",
            "market_country": "DE",
            "fee_cents": 60000,
            "submitted_on": "2027-03-18",
            "valid_until": "2028-03-17",
        },
    ),
    (
        "spirits_duty_stamp_record",
        "applied>printed",
        {
            "code": "SDSR-2",
            "stamp_series": "DE-2027-A",
            "stamp_count": 10800,
            "cost_cents": 54000,
            "ordered_on": "2027-04-10",
        },
    ),
    (
        "wine_distribution_order",
        "dispatched>allocated",
        {
            "code": "WDO-6",
            "customer_name": "Hamburg wine merchants",
            "case_count": 180,
            "order_value_cents": 3240000,
            "dispatch_on": "2027-05-03",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_wine_spirits_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wine_spirits_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "wine_shipment",
        reference="WS-R1",
        producer_name="Delta Vineyards",
        beverage_type="wine",
        case_count=900,
        freight_cents=700000,
    )
    cancelled = seed(
        "wine_shipment",
        reference="WS-R2",
        producer_name="Delta Vineyards",
        beverage_type="spirits",
        case_count=200,
        freight_cents=300000,
    )
    engine.transition(ACTOR, "wine_shipment", cancelled["id"], "cancelled")
    claim = seed(
        "bottle_breakage_claim",
        wine_shipment=shipment["id"],
        code="BBC-R1",
        broken_count=72,
        claim_cents=108000,
    )
    for state in ("assessing", "approved", "settled"):
        engine.transition(ACTOR, "bottle_breakage_claim", claim["id"], state)
    seed(
        "spirits_excise_record",
        wine_shipment=shipment["id"],
        code="SER-R1",
        excise_office="Hamburg excise office",
        bottle_count=10800,
    )
    seed(
        "wine_case_lot",
        wine_shipment=shipment["id"],
        code="WCL-R1",
        wine_name="cabernet reserve",
        case_count=300,
        value_cents=5400000,
    )
    assert REGISTRY["wine-spirits-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "cancelled": 1},
        "excise_records_by_state": {"drafted": 1},
        "breakage_claims_by_state": {"settled": 1},
    }
    assert REGISTRY["wine-freight-by-beverage-type"](engine, ACTOR) == {
        "freight_cents_by_beverage_type": {"wine": 700000},
        "freight": 1000000,
        "freight_known": 2,
    }
    assert REGISTRY["wine-breakage-costs"](engine, ACTOR) == {
        "settled_breakage_totals": {"claim_cents": 108000, "broken_count": 72},
        "case_lot_value_cents_by_state": {"received": 5400000},
    }
