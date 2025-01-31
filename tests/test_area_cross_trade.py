"""Outcome tests for the cross_trade catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_cross_trade import REGISTRY

BEHAVIOUR_CASES = (
    (
        "cross_trade_booking",
        "in_transit>confirmed",
        {
            "reference": "XT-100",
            "origin_country": "CN",
            "destination_country": "BR",
            "commodity": "solar panels",
            "freight_cents": 620000,
            "load_on": "2027-05-03",
        },
    ),
    (
        "switch_bill_request",
        "issued>approved",
        {
            "reference": "SWB-7",
            "original_shipper": "Shenzhen Solar Ltd",
            "new_shipper": "Meridian Trading FZE",
            "reason": "resale",
            "fee_cents": 15000,
            "requested_on": "2027-05-04",
        },
    ),
    (
        "triangular_trade_leg",
        "paid>invoiced",
        {
            "code": "TTL-2",
            "leg_role": "intermediate_sale",
            "seller": "Meridian Trading FZE",
            "buyer": "Sao Paulo Energia SA",
            "invoice_value_cents": 1450000,
            "margin_bp": 640,
        },
    ),
    (
        "cross_trade_document_pack",
        "dispatched>checked",
        {
            "code": "XDP-11",
            "document_type": "certificate_origin",
            "copies": 3,
            "issued_on": "2027-05-05",
            "courier_cents": 8400,
        },
    ),
    (
        "confidentiality_instruction",
        "applied>approved",
        {
            "reference": "CONF-4",
            "masked_fields": "shipper name and origin port",
            "instruction_type": "hide_shipper",
            "approved_by": "trade desk lead",
            "handling_cents": 6000,
        },
    ),
    (
        "cross_trade_settlement",
        "written_off>part_paid",
        {
            "reference": "XTS-19",
            "settlement_currency": "USD",
            "amount_cents": 620000,
            "exchange_bp": 10000,
            "due_on": "2027-06-02",
        },
    ),
    (
        "third_country_inspection",
        "rectified>passed",
        {
            "code": "TCI-6",
            "inspection_port": "SGSIN",
            "inspector": "A. Rahman",
            "defect_count": 1,
            "fee_cents": 22000,
            "inspected_on": "2027-05-06",
        },
    ),
    (
        "cross_trade_agent_appointment",
        "active>contracted",
        {
            "code": "XTA-3",
            "agent_name": "Pacific Rim Agencies",
            "country": "SG",
            "commission_bp": 250,
            "retainer_cents": 90000,
            "appointed_on": "2027-05-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cross_trade_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cross_trade_reports_exact(engine: Engine, seed) -> None:
    booking = seed(
        "cross_trade_booking",
        reference="XT-R1",
        origin_country="CN",
        destination_country="BR",
        commodity="solar panels",
        freight_cents=620000,
    )
    cancelled = seed(
        "cross_trade_booking",
        reference="XT-R2",
        origin_country="IN",
        destination_country="MX",
        commodity="cotton yarn",
        freight_cents=210000,
    )
    engine.transition(ACTOR, "cross_trade_booking", cancelled["id"], "cancelled")
    switch = seed(
        "switch_bill_request",
        cross_trade_booking=booking["id"],
        reference="SWB-R1",
        original_shipper="Shenzhen Solar Ltd",
        new_shipper="Meridian Trading FZE",
        reason="resale",
        fee_cents=15000,
    )
    engine.transition(ACTOR, "switch_bill_request", switch["id"], "approved")
    engine.transition(ACTOR, "switch_bill_request", switch["id"], "issued")
    seed(
        "cross_trade_settlement",
        cross_trade_booking=booking["id"],
        reference="XTS-R1",
        settlement_currency="USD",
        amount_cents=620000,
    )
    inspection = seed(
        "third_country_inspection",
        cross_trade_booking=booking["id"],
        code="TCI-R1",
        inspection_port="SGSIN",
        inspector="A. Rahman",
        defect_count=1,
        fee_cents=22000,
    )
    engine.transition(ACTOR, "third_country_inspection", inspection["id"], "passed")
    assert REGISTRY["cross-trade-pipeline"](engine, ACTOR) == {
        "bookings_by_state": {"requested": 1, "cancelled": 1},
        "switch_requests_by_state": {"issued": 1},
        "settlements_by_state": {"pending": 1},
    }
    assert REGISTRY["cross-trade-freight-by-origin"](engine, ACTOR) == {
        "freight_cents_by_origin": {"CN": 620000},
        "settlement_cents_by_currency": {"USD": 620000},
        "freight_total": 830000,
        "freight_total_known": 2,
    }
    assert REGISTRY["cross-trade-handling-costs"](engine, ACTOR) == {
        "switch_fee_totals": {"fee_cents": 15000},
        "inspection_totals": {"fee_cents": 22000, "defect_count": 1},
    }
