"""Outcome tests for the road_freight catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_road_freight import (
    haulage_pipeline,
    haulage_revenue_by_pickup,
    road_costs,
)

BEHAVIOUR_CASES = (
    (
        "haulage_order",
        "delivered>dispatched",
        {
            "reference": "HO-810",
            "pickup_place": "Alexandria port",
            "delivery_place": "6th of October City",
            "pallets": 26,
            "gross_grams": 21000000,
            "haulage_cents": 185000,
            "collect_on": "2027-03-02",
        },
    ),
    (
        "truck_assignment",
        "completed>en_route",
        {
            "registration": "EG-48291",
            "driver_name": "K. Mansour",
            "trailer_type": "curtain",
            "capacity_grams": 24000000,
            "day_rate_cents": 45000,
            "assigned_on": "2027-03-02",
        },
    ),
    (
        "driver_record",
        "expired>active",
        {
            "code": "DRV-114",
            "full_name": "Karim Mansour",
            "licence_number": "LIC-77821",
            "licence_expiry": "2029-05-01",
            "weekly_hours": 48,
            "wage_cents": 320000,
        },
    ),
    (
        "cmr_note",
        "disputed>signed",
        {
            "number": "CMR-2027-091",
            "consignor": "Acme Exports",
            "consignee_name": "Buyer GmbH",
            "packages": 26,
            "gross_grams": 21000000,
            "declared_value_cents": 2400000,
            "issued_on": "2027-03-02",
        },
    ),
    (
        "road_toll",
        "disputed>invoiced",
        {
            "reference": "TOLL-66",
            "toll_road": "Cairo-Alexandria desert road",
            "country": "EG",
            "amount_cents": 12500,
            "distance_km": 220,
            "tolled_on": "2027-03-02",
        },
    ),
    (
        "road_delivery_appointment",
        "completed>confirmed",
        {
            "reference": "RDA-18",
            "warehouse": "October DC",
            "window_on": "2027-03-03",
            "bay_number": "B7",
            "waiting_minutes": 35,
            "detention_cents": 6000,
        },
    ),
    (
        "vehicle_inspection",
        "rectified>passed",
        {
            "code": "VI-209",
            "registration": "EG-48291",
            "inspected_on": "2027-02-20",
            "inspector": "A. Farouk",
            "odometer_km": 412000,
            "defect_count": 1,
            "fee_cents": 15000,
        },
    ),
    (
        "subcontractor_rate",
        "expired>agreed",
        {
            "code": "SCR-ALX-OCT",
            "lane_from": "Alexandria",
            "lane_to": "6th of October City",
            "rate_cents": 170000,
            "fuel_surcharge_bp": 800,
            "min_pallets": 10,
            "valid_until": "2027-06-30",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_road_freight_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_road_freight_reports_exact(engine: Engine, seed) -> None:
    order = seed(
        "haulage_order",
        reference="HO-R1",
        pickup_place="Alexandria port",
        delivery_place="6th of October City",
        pallets=26,
        haulage_cents=185000,
    )
    cancelled = seed(
        "haulage_order",
        reference="HO-R2",
        pickup_place="Cairo depot",
        delivery_place="Giza",
        pallets=8,
        haulage_cents=40000,
    )
    engine.transition(ACTOR, "haulage_order", cancelled["id"], "cancelled")
    seed(
        "road_toll",
        haulage_order=order["id"],
        reference="TOLL-R1",
        toll_road="Desert road",
        country="EG",
        amount_cents=12500,
    )
    seed(
        "road_delivery_appointment",
        haulage_order=order["id"],
        reference="RDA-R1",
        warehouse="October DC",
        window_on="2027-03-03",
        waiting_minutes=35,
        detention_cents=6000,
    )
    assert haulage_pipeline(engine, ACTOR) == {
        "orders_by_state": {"booked": 1, "cancelled": 1},
        "appointments_by_state": {"requested": 1},
        "inspections_by_state": {},
    }
    assert haulage_revenue_by_pickup(engine, ACTOR) == {
        "haulage_cents_by_pickup": {"Alexandria port": 185000},
        "haulage_total_cents": 225000,
        "haulage_known": 2,
    }
    assert road_costs(engine, ACTOR) == {
        "toll_cents_by_country": {"EG": 12500},
        "detention_totals": {"detention_cents": 6000, "waiting_minutes": 35},
    }
