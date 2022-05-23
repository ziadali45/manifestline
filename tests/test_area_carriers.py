"""Outcome tests for the carriers catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_carrier_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier",
        {
            "code": "CARRIER-D1",
            "name": "name value",
            "mode": "sea",
            "country": "country value",
            "contact_email": "contact_email value",
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_service_route_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "service_route",
        {
            "code": "SERVICE_ROUTE-D1",
            "origin": "origin value",
            "destination": "destination value",
            "transit_days": 7,
            "frequency_per_week": 7,
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_vessel_voyage_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vessel_voyage",
        {
            "vessel_name": "vessel_name value",
            "voyage_no": "voyage_no value",
            "origin": "origin value",
            "destination": "destination value",
            "departs_on": "2027-04-01",
            "arrives_on": "2027-04-01",
        },
        invalid="berthed",
        valid="sailing",
    )


def test_flight_schedule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "flight_schedule",
        {
            "flight_no": "flight_no value",
            "origin": "origin value",
            "destination": "destination value",
            "departs_on": "2027-04-01",
            "capacity_grams": 5000,
        },
        invalid="landed",
        valid="departed",
    )


def test_haulage_job_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "haulage_job",
        {
            "reference": "HAULAGE_JOB-D1",
            "pickup_on": "2027-04-01",
            "delivery_on": "2027-04-01",
            "cost_cents": 123400,
        },
        invalid="in_transit",
        valid="collected",
        duplicate=True,
    )


def test_carrier_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier_rate",
        {
            "origin": "origin value",
            "destination": "destination value",
            "amount_cents": 123400,
            "valid_from": "2027-04-01",
            "valid_until": "2027-04-01",
        },
        invalid="expired",
        valid="active",
    )


def test_capacity_allocation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "capacity_allocation",
        {"containers": 7, "week_start": "2027-04-01"},
        invalid="released",
        valid="confirmed",
    )


def test_equipment_pool_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "equipment_pool",
        {"depot": "depot value", "equipment_type": "20gp", "available": 7},
        invalid="active",
        valid="closed",
    )
