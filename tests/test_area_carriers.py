"""Outcome tests for the carriers catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_carrier_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carrier",
        {
            "code": "CARRIER-D1",
            "name": "carrier name",
            "mode": "sea",
            "country": "carrier country",
            "contact_email": "carrier contact_email",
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
            "origin": "service_route origin",
            "destination": "service_route destination",
            "transit_days": 5,
            "frequency_per_week": 5,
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
            "vessel_name": "vessel_voyage vessel_name",
            "voyage_no": "vessel_voyage voyage_no",
            "origin": "vessel_voyage origin",
            "destination": "vessel_voyage destination",
            "departs_on": "2027-04-03",
            "arrives_on": "2027-04-03",
        },
        invalid="berthed",
        valid="sailing",
    )


def test_flight_schedule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "flight_schedule",
        {
            "flight_no": "flight_schedule flight_no",
            "origin": "flight_schedule origin",
            "destination": "flight_schedule destination",
            "departs_on": "2027-04-04",
            "capacity_grams": 6452,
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
            "pickup_on": "2027-04-05",
            "delivery_on": "2027-04-05",
            "cost_cents": 168500,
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
            "origin": "carrier_rate origin",
            "destination": "carrier_rate destination",
            "amount_cents": 182200,
            "valid_from": "2027-04-06",
            "valid_until": "2027-04-06",
        },
        invalid="expired",
        valid="active",
    )


def test_capacity_allocation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "capacity_allocation",
        {"containers": 10, "week_start": "2027-04-07"},
        invalid="released",
        valid="confirmed",
    )


def test_equipment_pool_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "equipment_pool",
        {"depot": "equipment_pool depot", "equipment_type": "20gp", "available": 11},
        invalid="active",
        valid="closed",
    )
