"""Outcome tests for the treasury_fx catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline import reports_treasury_fx
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, record_id, target)
    assert caught.value.code == "invalid_transition"


def test_fx_deal_forward_booked_then_settled(engine: Engine) -> None:
    deal = make(
        engine,
        "fx_deal",
        reference="FX-1",
        deal_kind="forward",
        buy_currency="EUR",
        sell_currency="USD",
        buy_cents=1_000_000,
        sell_cents=1_080_000,
        rate_bp=10_800,
        value_on="2027-03-01",
        counterparty_name="Example Bank",
    )
    assert deal["sell_cents"] > deal["buy_cents"]
    _refused(engine, "fx_deal", deal["id"], "settled")
    engine.transition(ACTOR, "fx_deal", deal["id"], "booked")
    settled = engine.transition(ACTOR, "fx_deal", deal["id"], "settled")
    assert settled["buy_currency"] == "EUR"
    with pytest.raises(DomainError) as caught:
        make(engine, "fx_deal", reference="FX-1")
    assert caught.value.code == "unique_violation"


def test_currency_position_hedged_then_closed(engine: Engine) -> None:
    position = make(
        engine,
        "currency_position",
        code="POS-EUR",
        currency="EUR",
        position_cents=750_000,
        receivable_cents=900_000,
        payable_cents=150_000,
        as_of_on="2027-01-31",
        hedge_bp=6_000,
    )
    assert position["receivable_cents"] - position["payable_cents"] == 750_000
    engine.transition(ACTOR, "currency_position", position["id"], "revalued")
    engine.transition(ACTOR, "currency_position", position["id"], "hedged")
    closed = engine.transition(ACTOR, "currency_position", position["id"], "closed")
    assert closed["hedge_bp"] == 6_000
    _refused(engine, "currency_position", position["id"], "open")
    with pytest.raises(DomainError):
        make(engine, "currency_position", code="POS-EUR")


def test_fx_revaluation_negative_gain_posted(engine: Engine) -> None:
    revaluation = make(
        engine,
        "fx_revaluation",
        reference="REV-FX-1",
        period_label="2027-01",
        gain_cents=-42_000,
        rate_movement_bp=180,
        valued_on="2027-01-31",
    )
    assert revaluation["gain_cents"] < 0
    _refused(engine, "fx_revaluation", revaluation["id"], "posted")
    engine.transition(ACTOR, "fx_revaluation", revaluation["id"], "calculated")
    posted = engine.transition(ACTOR, "fx_revaluation", revaluation["id"], "posted")
    assert posted["gain_cents"] == -42_000
    with pytest.raises(DomainError):
        make(engine, "fx_revaluation", reference="REV-FX-1")


def test_bank_account_record_frozen_then_reactivated(engine: Engine) -> None:
    account = make(
        engine,
        "bank_account_record",
        code="BANK-USD-1",
        bank_name="Example Bank",
        currency="USD",
        balance_cents=4_200_000,
        signatories_count=3,
    )
    engine.transition(ACTOR, "bank_account_record", account["id"], "frozen")
    back = engine.transition(ACTOR, "bank_account_record", account["id"], "active")
    assert back["balance_cents"] == 4_200_000
    _refused(engine, "bank_account_record", account["id"], "active")
    with pytest.raises(DomainError):
        make(engine, "bank_account_record", code="BANK-USD-1")


def test_payment_run_failed_returns_to_draft(engine: Engine) -> None:
    run = make(
        engine,
        "payment_run",
        reference="PAY-1",
        currency="USD",
        total_cents=1_250_000,
        payments_count=18,
        scheduled_on="2027-02-05",
    )
    _refused(engine, "payment_run", run["id"], "executed")
    engine.transition(ACTOR, "payment_run", run["id"], "approved")
    engine.transition(ACTOR, "payment_run", run["id"], "failed")
    redrafted = engine.transition(ACTOR, "payment_run", run["id"], "drafted")
    assert redrafted["payments_count"] == 18
    with pytest.raises(DomainError):
        make(engine, "payment_run", reference="PAY-1")


def test_fx_rate_table_published_then_superseded(engine: Engine) -> None:
    table = make(
        engine,
        "fx_rate_table",
        code="FXT-2027-01-31",
        base_currency="USD",
        quote_currency="EUR",
        rate_bp=9_260,
        effective_on="2027-01-31",
        source_name="Example Bank",
        pairs_count=12,
    )
    _refused(engine, "fx_rate_table", table["id"], "superseded")
    engine.transition(ACTOR, "fx_rate_table", table["id"], "published")
    superseded = engine.transition(ACTOR, "fx_rate_table", table["id"], "superseded")
    assert superseded["rate_bp"] == 9_260
    with pytest.raises(DomainError):
        make(engine, "fx_rate_table", code="FXT-2027-01-31")


def test_hedging_contract_collar_matures(engine: Engine) -> None:
    contract = make(
        engine,
        "hedging_contract",
        reference="HDG-1",
        hedge_kind="collar",
        notional_cents=750_000,
        premium_cents=9_000,
        cover_bp=8_000,
        matures_on="2027-06-30",
    )
    _refused(engine, "hedging_contract", contract["id"], "matured")
    engine.transition(ACTOR, "hedging_contract", contract["id"], "active")
    matured = engine.transition(ACTOR, "hedging_contract", contract["id"], "matured")
    assert matured["cover_bp"] == 8_000
    with pytest.raises(DomainError):
        make(engine, "hedging_contract", reference="HDG-1")


def test_treasury_cash_forecast_published_net_inflow(engine: Engine) -> None:
    forecast = make(
        engine,
        "treasury_cash_forecast",
        reference="FCST-2027-02",
        period_label="2027-02",
        currency="USD",
        inflow_cents=3_000_000,
        outflow_cents=2_400_000,
        opening_balance_cents=4_200_000,
        confidence_bp=7_500,
    )
    assert forecast["inflow_cents"] - forecast["outflow_cents"] == 600_000
    _refused(engine, "treasury_cash_forecast", forecast["id"], "superseded")
    published = engine.transition(ACTOR, "treasury_cash_forecast", forecast["id"], "published")
    assert published["confidence_bp"] == 7_500
    with pytest.raises(DomainError):
        make(engine, "treasury_cash_forecast", reference="FCST-2027-02")


def test_fx_deal_book_report(engine: Engine) -> None:
    make(engine, "fx_deal", deal_kind="spot", buy_cents=500_000, sell_cents=540_000)
    make(engine, "fx_deal", deal_kind="forward", buy_cents=1_000_000, sell_cents=1_080_000)
    cancelled = make(engine, "fx_deal", deal_kind="spot", buy_cents=99_000, sell_cents=99_000)
    engine.transition(ACTOR, "fx_deal", cancelled["id"], "cancelled")
    result = reports_treasury_fx.fx_deal_book(engine, ACTOR)
    assert result["deals_by_kind"] == {"spot": 2, "forward": 1}
    assert result["buy_by_kind_cents"] == {"spot": 500_000, "forward": 1_000_000}
    # money_totals covers every deal, including the cancelled one.
    assert result["sell_cents"] == 1_719_000
    assert result["sell_known"] == 3


def test_currency_exposure_report(engine: Engine) -> None:
    make(
        engine,
        "currency_position",
        currency="EUR",
        position_cents=750_000,
        receivable_cents=900_000,
        payable_cents=150_000,
    )
    closed = make(
        engine,
        "currency_position",
        currency="GBP",
        position_cents=10_000,
        receivable_cents=10_000,
        payable_cents=0,
    )
    engine.transition(ACTOR, "currency_position", closed["id"], "closed")
    make(engine, "fx_revaluation", gain_cents=-42_000)
    make(engine, "fx_revaluation", gain_cents=12_000)
    result = reports_treasury_fx.currency_exposure(engine, ACTOR)
    assert result["position_by_currency_cents"] == {"EUR": 750_000}
    assert result["receivable_cents"] == 900_000
    assert result["payable_cents"] == 150_000
    assert result["revaluation_gain_cents"] == -30_000
    assert result["revaluation_gain_known"] == 2


def test_treasury_liquidity_report(engine: Engine) -> None:
    usd = make(engine, "bank_account_record", currency="USD", balance_cents=4_200_000)
    make(engine, "bank_account_record", currency="EUR", balance_cents=800_000)
    frozen = make(engine, "bank_account_record", currency="USD", balance_cents=99_000)
    engine.transition(ACTOR, "bank_account_record", frozen["id"], "frozen")
    run = make(
        engine,
        "payment_run",
        bank_account_record=usd["id"],
        total_cents=1_250_000,
        payments_count=18,
    )
    engine.transition(ACTOR, "payment_run", run["id"], "approved")
    forecast = make(
        engine,
        "treasury_cash_forecast",
        inflow_cents=3_000_000,
        outflow_cents=2_400_000,
    )
    make(engine, "treasury_cash_forecast", inflow_cents=1, outflow_cents=1)
    engine.transition(ACTOR, "treasury_cash_forecast", forecast["id"], "published")
    result = reports_treasury_fx.treasury_liquidity(engine, ACTOR)
    assert result["balance_by_currency_cents"] == {"USD": 4_200_000, "EUR": 800_000}
    assert result["balance_total"] == "50000.00"
    assert result["payment_runs_by_state"] == {"approved": 1}
    assert result["forecast_inflow_cents"] == 3_000_000
    assert result["forecast_net_cents"] == 600_000
