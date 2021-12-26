"""Outcome tests for the sustainability catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_emission_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "emission_record")


def test_emission_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "emission_record")


def test_carbon_report_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "carbon_report")


def test_carbon_report_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "carbon_report")


def test_fuel_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "fuel_record")


def test_fuel_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "fuel_record")


def test_offset_purchase_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "offset_purchase")


def test_offset_purchase_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "offset_purchase")


def test_efficiency_measure_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "efficiency_measure")


def test_efficiency_measure_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "efficiency_measure")


def test_green_corridor_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "green_corridor")


def test_green_corridor_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "green_corridor")


def test_sustainability_certificate_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "sustainability_certificate")


def test_sustainability_certificate_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "sustainability_certificate")


def test_modal_shift_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "modal_shift")


def test_modal_shift_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "modal_shift")
