"""Outcome tests for the sports_event catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_sports_event import (
    sports_event_by_discipline,
    sports_event_pipeline,
    sports_event_timing_costs,
)

BEHAVIOUR_CASES = (
    (
        "sports_event_consignment",
        "returned>packed",
        {
            "reference": "SPT-540",
            "discipline": "athletics",
            "crate_count": 58,
            "freight_cents": 1342000,
            "event_on": "2027-08-15",
        },
    ),
    (
        "sports_timing_system",
        "removed>installed",
        {
            "code": "STS-21",
            "system_type": "photo_finish",
            "lane_count": 9,
            "sensor_count": 36,
            "timing_cents": 692000,
            "installed_on": "2027-08-14",
        },
    ),
    (
        "sports_broadcast_compound",
        "struck>built",
        {
            "code": "SBC-44",
            "camera_positions": 27,
            "cable_length_mm": 240000,
            "compound_cents": 918000,
            "build_on": "2027-08-12",
        },
    ),
    (
        "sports_anti_doping_kit",
        "analysed>collected",
        {
            "code": "SAD-68",
            "sample_type": "both",
            "sample_count": 42,
            "kit_weight_grams": 18500,
            "courier_cents": 67400,
            "collected_on": "2027-08-15",
        },
    ),
    (
        "sports_medal_ceremony",
        "completed>rehearsed",
        {
            "code": "SMC-15",
            "medal_count": 36,
            "podium_width_mm": 3600,
            "ceremony_cents": 158500,
            "ceremony_on": "2027-08-16",
        },
    ),
    (
        "sports_ticket_scanner_batch",
        "returned>distributed",
        {
            "code": "STB-73",
            "scanner_count": 84,
            "gate_count": 12,
            "scanner_cents": 441000,
            "deployed_on": "2027-08-15",
        },
    ),
    (
        "sports_pitch_preparation",
        "match_ready>mown",
        {
            "code": "SPP-29",
            "surface": "hybrid",
            "grass_height_mm": 24,
            "line_count": 18,
            "preparation_cents": 229000,
            "prepared_on": "2027-08-14",
        },
    ),
    (
        "sports_athlete_transport",
        "completed>boarding",
        {
            "code": "SAT-57",
            "route_name": "village to stadium",
            "athlete_count": 64,
            "vehicle_count": 4,
            "transport_cents": 318000,
            "departs_on": "2027-08-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_sports_event_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_sports_event_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sports_event_consignment",
        {"reference": "SPT-R1", "discipline": "athletics", "freight_cents": 1342000},
        {"reference": "SPT-R2", "discipline": "football", "freight_cents": 732000},
    )
    child = seed(
        "sports_timing_system",
        sports_event_consignment=pid,
        code="STS-R1",
        system_type="photo_finish",
        lane_count=9,
        sensor_count=36,
        timing_cents=692000,
        installed_on="2027-08-14",
    )
    engine.transition(ACTOR, "sports_timing_system", child["id"], "installed")
    engine.transition(ACTOR, "sports_timing_system", child["id"], "calibrated")
    engine.transition(ACTOR, "sports_timing_system", child["id"], "live")
    seed(
        "sports_athlete_transport",
        sports_event_consignment=pid,
        code="SAT-R1",
        route_name="village to stadium",
        athlete_count=64,
        vehicle_count=4,
        transport_cents=318000,
        departs_on="2027-08-15",
    )
    assert sports_event_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "timing_systems_by_type": {"photo_finish": 1},
        "athlete_transports_by_state": {"scheduled": 1},
    }
    assert sports_event_by_discipline(engine, ACTOR) == {
        "freight_by_discipline": {"athletics": 1342000},
        "freight_total_cents": 2074000,
        "freight_known": 2,
    }
    assert sports_event_timing_costs(engine, ACTOR) == {
        "live_timing_totals": {"timing_cents": 692000, "sensor_count": 36},
        "transport_cents_by_state": {"scheduled": 318000},
    }
