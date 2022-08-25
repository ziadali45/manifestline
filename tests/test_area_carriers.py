"""Outcome tests for the carriers catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_carrier_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier",
        "closed",
        "suspended",
        True,
        code="CARRIER-D1",
        name="carrier name",
        mode="sea",
        country="carrier country",
        contact_email="carrier contact_email",
    )


def test_service_route_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "service_route",
        "closed",
        "suspended",
        True,
        code="SERVICE_ROUTE-D1",
        origin="service_route origin",
        destination="service_route destination",
        transit_days=5,
        frequency_per_week=5,
    )


def test_vessel_voyage_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vessel_voyage",
        "berthed",
        "sailing",
        vessel_name="vessel_voyage vessel_name",
        voyage_no="vessel_voyage voyage_no",
        origin="vessel_voyage origin",
        destination="vessel_voyage destination",
        departs_on="2027-04-03",
        arrives_on="2027-04-03",
    )


def test_flight_schedule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "flight_schedule",
        "landed",
        "departed",
        flight_no="flight_schedule flight_no",
        origin="flight_schedule origin",
        destination="flight_schedule destination",
        departs_on="2027-04-04",
        capacity_grams=6452,
    )


def test_haulage_job_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "haulage_job",
        "in_transit",
        "collected",
        True,
        reference="HAULAGE_JOB-D1",
        pickup_on="2027-04-05",
        delivery_on="2027-04-05",
        cost_cents=168500,
    )


def test_carrier_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier_rate",
        "expired",
        "active",
        origin="carrier_rate origin",
        destination="carrier_rate destination",
        amount_cents=182200,
        valid_from="2027-04-06",
        valid_until="2027-04-06",
    )


def test_capacity_allocation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "capacity_allocation",
        "released",
        "confirmed",
        containers=10,
        week_start="2027-04-07",
    )


def test_equipment_pool_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "equipment_pool",
        "active",
        "closed",
        depot="equipment_pool depot",
        equipment_type="20gp",
        available=11,
    )
