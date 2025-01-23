"""Outcome tests for the orchestra_touring catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_orchestra_touring import (
    orchestra_touring_by_ensemble,
    orchestra_touring_instrument_costs,
    orchestra_touring_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "orchestra_tour_consignment",
        "returned>packed",
        {
            "reference": "ORC-260",
            "ensemble": "full_orchestra",
            "case_count": 96,
            "freight_cents": 1528000,
            "tour_on": "2027-09-19",
        },
    ),
    (
        "orchestra_instrument_case",
        "checked>packed",
        {
            "code": "OIC-33",
            "instrument": "double bass",
            "case_weight_grams": 28500,
            "case_length_mm": 1950,
            "handling_cents": 86400,
            "packed_on": "2027-09-18",
        },
    ),
    (
        "orchestra_stage_riser",
        "struck>delivered",
        {
            "code": "OSR-47",
            "riser_count": 18,
            "riser_height_mm": 400,
            "hire_cents": 196500,
            "assembled_on": "2027-09-19",
        },
    ),
    (
        "orchestra_sheet_music_set",
        "archived>shipped",
        {
            "code": "OSM-81",
            "work_title": "Symphony No. 9",
            "part_count": 64,
            "page_count": 1120,
            "printing_cents": 58300,
            "distributed_on": "2027-09-18",
        },
    ),
    (
        "orchestra_acoustic_shell",
        "removed>transported",
        {
            "code": "OAS-25",
            "panel_count": 14,
            "panel_height_mm": 6200,
            "install_cents": 428000,
            "installed_on": "2027-09-19",
        },
    ),
    (
        "orchestra_musician_transfer",
        "completed>boarding",
        {
            "code": "OMT-59",
            "hotel_name": "grand hotel",
            "musician_count": 78,
            "coach_count": 2,
            "transfer_cents": 274000,
            "departs_on": "2027-09-19",
        },
    ),
    (
        "orchestra_rehearsal_booking",
        "completed>confirmed",
        {
            "code": "ORB-16",
            "hall_name": "concert hall",
            "session": "dress",
            "chair_count": 92,
            "hall_cents": 315000,
            "rehearsal_on": "2027-09-19",
        },
    ),
    (
        "orchestra_tuning_service",
        "certified>attended",
        {
            "code": "OTS-70",
            "technician": "M. Alvarez",
            "piano_count": 2,
            "deviation_bp": 35,
            "tuning_cents": 42000,
            "tuned_on": "2027-09-19",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_orchestra_touring_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_orchestra_touring_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "orchestra_tour_consignment",
        {"reference": "ORC-R1", "ensemble": "full_orchestra", "freight_cents": 1528000},
        {"reference": "ORC-R2", "ensemble": "chamber", "freight_cents": 918000},
    )
    child = seed(
        "orchestra_instrument_case",
        orchestra_tour_consignment=pid,
        code="OIC-R1",
        instrument="double bass",
        case_weight_grams=28500,
        case_length_mm=1950,
        handling_cents=86400,
        packed_on="2027-09-18",
    )
    engine.transition(ACTOR, "orchestra_instrument_case", child["id"], "packed")
    engine.transition(ACTOR, "orchestra_instrument_case", child["id"], "loaded")
    seed(
        "orchestra_rehearsal_booking",
        orchestra_tour_consignment=pid,
        code="ORB-R1",
        hall_name="concert hall",
        session="dress",
        chair_count=92,
        hall_cents=315000,
        rehearsal_on="2027-09-19",
    )
    seed(
        "orchestra_musician_transfer",
        orchestra_tour_consignment=pid,
        code="OMT-R1",
        hotel_name="grand hotel",
        musician_count=78,
        coach_count=2,
        transfer_cents=274000,
        departs_on="2027-09-19",
    )
    assert orchestra_touring_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "rehearsal_bookings_by_session": {"dress": 1},
        "musician_transfers_by_state": {"scheduled": 1},
    }
    assert orchestra_touring_by_ensemble(engine, ACTOR) == {
        "freight_by_ensemble": {"full_orchestra": 1528000},
        "freight_total_cents": 2446000,
        "freight_known": 2,
    }
    assert orchestra_touring_instrument_costs(engine, ACTOR) == {
        "loaded_instrument_totals": {"handling_cents": 86400, "case_weight_grams": 28500},
        "transfer_cents_by_state": {"scheduled": 274000},
    }
