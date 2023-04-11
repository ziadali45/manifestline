"""Outcome tests for the ro_ro_ferry catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_ro_ro_ferry import (
    ro_ro_ferry_deck_costs,
    ro_ro_ferry_fares_by_route,
    ro_ro_ferry_pipeline,
)


def test_ferry_sailing_behaviour(behaviour) -> None:
    behaviour(
        "ferry_sailing",
        "arrived>boarding",
        reference="FS-301",
        route_name="Safaga Duba",
        vessel_name="MV Red Sea Star",
        lane_metres=1450,
        freight_cents=2980000,
        sails_on="2027-06-11",
    )


def test_vehicle_deck_booking_behaviour(behaviour) -> None:
    behaviour(
        "vehicle_deck_booking",
        "landed>checked_in",
        code="VDB-77",
        vehicle_type="truck",
        plate_number="EGY-4821",
        lane_metres=17,
        fare_cents=92000,
        checkin_on="2027-06-11",
    )


def test_driver_accompaniment_behaviour(behaviour) -> None:
    behaviour(
        "driver_accompaniment",
        "disembarked>confirmed",
        code="DAC-15",
        driver_name="K. Mansour",
        cabin_type="shared",
        meal_count=3,
        supplement_cents=14500,
        travels_on="2027-06-11",
    )


def test_ferry_lane_allocation_behaviour(behaviour) -> None:
    behaviour(
        "ferry_lane_allocation",
        "closed>allocated",
        code="FLA-4",
        deck_name="Main deck",
        allocated_metres=620,
        used_metres=588,
        allocated_on="2027-06-10",
        allocation_cents=465000,
    )


def test_ramp_operation_behaviour(behaviour) -> None:
    behaviour(
        "ramp_operation",
        "completed>loading",
        code="RMP-21",
        ramp_name="Stern ramp",
        vehicles_loaded=96,
        loading_minutes=135,
        operated_on="2027-06-11",
        service_cents=78000,
    )


def test_ferry_delay_notice_behaviour(behaviour) -> None:
    behaviour(
        "ferry_delay_notice",
        "closed>acknowledged",
        code="FDN-9",
        cause="weather",
        delay_minutes=210,
        passenger_count=340,
        notified_on="2027-06-11",
        compensation_cents=265000,
    )


def test_unaccompanied_trailer_behaviour(behaviour) -> None:
    behaviour(
        "unaccompanied_trailer",
        "collected>stored",
        code="UAT-63",
        trailer_number="TRL-90417",
        drop_terminal="Safaga freight yard",
        pickup_terminal="Duba trailer park",
        storage_days=2,
        handling_cents=31000,
        dropped_on="2027-06-09",
    )


def test_ferry_port_dues_behaviour(behaviour) -> None:
    behaviour(
        "ferry_port_dues",
        "paid>confirmed",
        code="FPD-28",
        port_name="Safaga",
        vehicle_count=118,
        dues_cents=214000,
        rebate_cents=16000,
        assessed_on="2027-06-12",
    )


def test_ro_ro_ferry_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "ferry_sailing",
        reference="FS-R1",
        route_name="Safaga Duba",
        vessel_name="MV Red Sea Star",
        freight_cents=2980000,
    )
    cancelled = seed(
        "ferry_sailing",
        reference="FS-R2",
        route_name="Nuweiba Aqaba",
        vessel_name="MV Sinai Bridge",
        freight_cents=1740000,
    )
    engine.transition(ACTOR, "ferry_sailing", cancelled["id"], "cancelled")
    child = seed(
        "ramp_operation",
        ferry_sailing=parent["id"],
        code="RMP-R1",
        ramp_name="Stern ramp",
        vehicles_loaded=96,
        service_cents=78000,
    )
    engine.transition(ACTOR, "ramp_operation", child["id"], "loading")
    engine.transition(ACTOR, "ramp_operation", child["id"], "secured")
    engine.transition(ACTOR, "ramp_operation", child["id"], "completed")
    seed(
        "ferry_delay_notice",
        ferry_sailing=parent["id"],
        code="FDN-R1",
        cause="weather",
        compensation_cents=265000,
    )
    assert ro_ro_ferry_pipeline(engine, ACTOR) == {
        "sailings_by_state": {
            "scheduled": 1,
            "cancelled": 1,
        },
        "vehicle_bookings_by_type": {},
        "delay_notices_by_cause": {
            "weather": 1,
        },
    }
    assert ro_ro_ferry_fares_by_route(engine, ACTOR) == {
        "freight_cents_by_route": {
            "Safaga Duba": 2980000,
        },
        "freight_total_cents": 4720000,
        "freight_known": 2,
    }
    assert ro_ro_ferry_deck_costs(engine, ACTOR) == {
        "completed_ramp_totals": {
            "service_cents": 78000,
            "vehicles_loaded": 96,
        },
        "delay_compensation_cents_by_state": {
            "issued": 265000,
        },
    }
