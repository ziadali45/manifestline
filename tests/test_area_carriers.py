"""Outcome tests for the carriers catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_carrier_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "carrier")


def test_carrier_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "carrier")


def test_service_route_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "service_route")


def test_service_route_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "service_route")


def test_vessel_voyage_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "vessel_voyage")


def test_vessel_voyage_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "vessel_voyage")


def test_flight_schedule_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "flight_schedule")


def test_flight_schedule_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "flight_schedule")


def test_haulage_job_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "haulage_job")


def test_haulage_job_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "haulage_job")


def test_carrier_rate_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "carrier_rate")


def test_carrier_rate_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "carrier_rate")


def test_capacity_allocation_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "capacity_allocation")


def test_capacity_allocation_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "capacity_allocation")


def test_equipment_pool_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "equipment_pool")


def test_equipment_pool_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "equipment_pool")
