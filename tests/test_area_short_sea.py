"""Outcome tests for the short_sea catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_short_sea import (
    short_sea_call_costs,
    short_sea_freight_by_route,
    short_sea_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "short_sea_sailing",
        "berthed>loading",
        {
            "reference": "SSS-201",
            "route_name": "Alexandria Limassol",
            "vessel_name": "MV Levant Trader",
            "teu_capacity": 850,
            "freight_cents": 4120000,
            "sails_on": "2027-05-03",
        },
    ),
    (
        "short_sea_slot",
        "loaded>confirmed",
        {
            "code": "SSL-44",
            "shipper_name": "Delta Textiles",
            "teu_count": 24,
            "slot_rate_cents": 68500,
            "booked_on": "2027-04-28",
        },
    ),
    (
        "port_rotation_call",
        "departed>confirmed",
        {
            "code": "PRC-12",
            "port_name": "Limassol",
            "call_sequence": 2,
            "eta_on": "2027-05-05",
            "dwell_hours": 14,
            "call_cost_cents": 392000,
        },
    ),
    (
        "short_sea_manifest",
        "accepted>filed",
        {
            "code": "SSM-8",
            "manifest_type": "export",
            "line_count": 137,
            "gross_grams": 486000000,
            "filed_on": "2027-05-02",
            "filing_fee_cents": 18000,
        },
    ),
    (
        "cabotage_permit",
        "granted>under_review",
        {
            "code": "CBP-3",
            "flag_state": "Cyprus",
            "permit_type": "coastal",
            "valid_from": "2027-05-01",
            "valid_to": "2027-10-31",
            "fee_cents": 95000,
        },
    ),
    (
        "weather_routing_advice",
        "closed>acknowledged",
        {
            "code": "WRA-19",
            "sea_area": "Eastern Mediterranean",
            "wave_height_mm": 2800,
            "delay_hours": 6,
            "issued_on": "2027-05-04",
            "advisory_cents": 12500,
        },
    ),
    (
        "short_sea_rate_filing",
        "effective>filed",
        {
            "code": "SRF-51",
            "trade_lane": "Egypt Cyprus",
            "base_rate_cents": 54000,
            "bunker_surcharge_cents": 8200,
            "effective_on": "2027-05-01",
            "teu_minimum": 10,
        },
    ),
    (
        "short_sea_connection",
        "connected>protected",
        {
            "code": "SSC-26",
            "connecting_vessel": "MV Aegean Bridge",
            "connection_port": "Piraeus",
            "buffer_hours": 18,
            "guaranteed_on": "2027-05-06",
            "penalty_cents": 150000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_short_sea_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_short_sea_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "short_sea_sailing",
        {
            "reference": "SSS-R1",
            "route_name": "Alexandria Limassol",
            "vessel_name": "MV Levant Trader",
            "freight_cents": 4120000,
        },
        {
            "reference": "SSS-R2",
            "route_name": "Port Said Beirut",
            "vessel_name": "MV Cedar Wave",
            "freight_cents": 1180000,
        },
    )
    child = seed(
        "port_rotation_call",
        short_sea_sailing=pid,
        code="PRC-R1",
        port_name="Limassol",
        dwell_hours=14,
        call_cost_cents=392000,
    )
    engine.transition(ACTOR, "port_rotation_call", child["id"], "confirmed")
    engine.transition(ACTOR, "port_rotation_call", child["id"], "arrived")
    engine.transition(ACTOR, "port_rotation_call", child["id"], "departed")
    seed(
        "short_sea_connection",
        short_sea_sailing=pid,
        code="SSC-R1",
        connecting_vessel="MV Aegean Bridge",
        connection_port="Piraeus",
        penalty_cents=150000,
    )
    assert short_sea_pipeline(engine, ACTOR) == {
        "sailings_by_state": {
            "scheduled": 1,
            "cancelled": 1,
        },
        "slots_by_state": {},
        "manifests_by_type": {},
    }
    assert short_sea_freight_by_route(engine, ACTOR) == {
        "freight_cents_by_route": {
            "Alexandria Limassol": 4120000,
        },
        "freight_total_cents": 5300000,
        "freight_known": 2,
    }
    assert short_sea_call_costs(engine, ACTOR) == {
        "departed_call_totals": {
            "call_cost_cents": 392000,
            "dwell_hours": 14,
        },
        "connection_penalty_cents_by_state": {
            "planned": 150000,
        },
    }
