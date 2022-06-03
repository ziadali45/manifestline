"""Outcome tests for the sustainability catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_emission_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "emission_record",
        {"co2_grams": 5000, "method": "default", "recorded_on": "2027-04-01"},
        invalid="corrected",
        valid="verified",
    )


def test_carbon_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carbon_report",
        {
            "period_label": "period_label value",
            "total_co2_grams": 5000,
            "published_on": "2027-04-01",
        },
        invalid="superseded",
        valid="published",
    )


def test_fuel_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "fuel_record",
        {"fuel_type": "vlsfo", "quantity_grams": 5000, "recorded_on": "2027-04-01"},
        invalid="corrected",
        valid="verified",
    )


def test_offset_purchase_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "offset_purchase",
        {
            "reference": "OFFSET_PURCHASE-D1",
            "co2_grams": 5000,
            "cost_cents": 123400,
            "purchased_on": "2027-04-01",
            "registry": "registry value",
        },
        invalid="cancelled",
        valid="retired",
        duplicate=True,
    )


def test_efficiency_measure_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "efficiency_measure",
        {
            "title": "title value",
            "saving_bp": 250,
            "owner": "owner value",
            "adopted_on": "2027-04-01",
        },
        invalid="measured",
        valid="adopted",
    )


def test_green_corridor_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "green_corridor",
        {"code": "GREEN_CORRIDOR-D1", "origin": "origin value", "destination": "destination value"},
        invalid="closed",
        valid="active",
        duplicate=True,
    )


def test_sustainability_certificate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sustainability_certificate",
        {
            "reference": "SUSTAINABILITY_CERTIFICATE-D1",
            "scheme": "scheme value",
            "issued_on": "2027-04-01",
            "expires_on": "2027-04-01",
        },
        invalid="expired",
        valid="granted",
        duplicate=True,
    )


def test_modal_shift_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "modal_shift",
        {"from_mode": "sea", "to_mode": "sea", "saving_bp": 250},
        invalid="implemented",
        valid="approved",
    )
