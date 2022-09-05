"""Outcome tests for the sustainability catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_emission_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "emission_record",
        "corrected",
        "verified",
        co2_grams=4613,
        method="default",
        recorded_on="2027-04-01",
    )


def test_carbon_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carbon_report",
        "superseded",
        "published",
        period_label="carbon_report period_label",
        total_co2_grams=5226,
        published_on="2027-04-02",
    )


def test_fuel_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "fuel_record",
        "corrected",
        "verified",
        fuel_type="vlsfo",
        quantity_grams=5839,
        recorded_on="2027-04-03",
    )


def test_offset_purchase_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "offset_purchase",
        "cancelled",
        "retired",
        True,
        reference="OFFSET_PURCHASE-D1",
        co2_grams=6452,
        cost_cents=154800,
        purchased_on="2027-04-04",
        registry="offset_purchase registry",
    )


def test_efficiency_measure_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "efficiency_measure",
        "measured",
        "adopted",
        title="efficiency_measure title",
        saving_bp=285,
        owner="efficiency_measure owner",
        adopted_on="2027-04-05",
    )


def test_green_corridor_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "green_corridor",
        "closed",
        "active",
        True,
        code="GREEN_CORRIDOR-D1",
        origin="green_corridor origin",
        destination="green_corridor destination",
    )


def test_sustainability_certificate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sustainability_certificate",
        "expired",
        "granted",
        True,
        reference="SUSTAINABILITY_CERTIFICATE-D1",
        scheme="sustainability_certificate scheme",
        issued_on="2027-04-07",
        expires_on="2027-04-07",
    )


def test_modal_shift_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "modal_shift",
        "implemented",
        "approved",
        from_mode="sea",
        to_mode="sea",
        saving_bp=396,
    )
