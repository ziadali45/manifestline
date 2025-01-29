"""Outcome tests for the carriers catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "carrier",
        "closed>suspended",
        {
            "code": "CARRIER-D1",
            "name": "carrier name",
            "mode": "sea",
            "country": "carrier country",
            "contact_email": "carrier contact_email",
        },
    ),
    (
        "service_route",
        "closed>suspended",
        {
            "code": "SERVICE_ROUTE-D1",
            "origin": "service_route origin",
            "destination": "service_route destination",
            "transit_days": 5,
            "frequency_per_week": 5,
        },
    ),
    (
        "vessel_voyage",
        "berthed>sailing",
        {
            "vessel_name": "vessel_voyage vessel_name",
            "voyage_no": "vessel_voyage voyage_no",
            "origin": "vessel_voyage origin",
            "destination": "vessel_voyage destination",
            "departs_on": "2027-04-03",
            "arrives_on": "2027-04-03",
        },
    ),
    (
        "flight_schedule",
        "landed>departed",
        {
            "flight_no": "flight_schedule flight_no",
            "origin": "flight_schedule origin",
            "destination": "flight_schedule destination",
            "departs_on": "2027-04-04",
            "capacity_grams": 6452,
        },
    ),
    (
        "haulage_job",
        "in_transit>collected",
        {
            "reference": "HAULAGE_JOB-D1",
            "pickup_on": "2027-04-05",
            "delivery_on": "2027-04-05",
            "cost_cents": 168500,
        },
    ),
    (
        "carrier_rate",
        "expired>active",
        {
            "origin": "carrier_rate origin",
            "destination": "carrier_rate destination",
            "amount_cents": 182200,
            "valid_from": "2027-04-06",
            "valid_until": "2027-04-06",
        },
    ),
    ("capacity_allocation", "released>confirmed", {"containers": 10, "week_start": "2027-04-07"}),
    (
        "equipment_pool",
        "active>closed",
        {"depot": "equipment_pool depot", "equipment_type": "20gp", "available": 11},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_carriers_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
