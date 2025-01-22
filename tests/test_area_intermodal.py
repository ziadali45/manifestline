"""Outcome tests for the intermodal catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_intermodal import (
    intermodal_freight_by_mode_sequence,
    intermodal_pipeline,
    intermodal_transfer_costs,
)

BEHAVIOUR_CASES = (
    (
        "intermodal_journey",
        "delivered>booked",
        {
            "reference": "IMJ-401",
            "origin_terminal": "Alexandria rail terminal",
            "destination_terminal": "Munich Riem",
            "mode_sequence": "sea rail road",
            "freight_cents": 3560000,
            "starts_on": "2027-07-05",
        },
    ),
    (
        "mode_transfer_event",
        "transferred>lifting",
        {
            "code": "MTE-33",
            "from_mode": "sea",
            "to_mode": "rail",
            "terminal_name": "Trieste intermodal terminal",
            "handling_minutes": 48,
            "transferred_on": "2027-07-09",
            "lift_cents": 64000,
        },
    ),
    (
        "rail_road_handover",
        "departed>arrived",
        {
            "code": "RRH-17",
            "handover_point": "Verona Quadrante Europa",
            "wagon_number": "WGN-881204",
            "truck_plate": "IT-7742-K",
            "handed_over_on": "2027-07-11",
            "fee_cents": 29500,
        },
    ),
    (
        "intermodal_unit_check",
        "rectified>passed",
        {
            "code": "IUC-52",
            "unit_number": "MSKU-481920-6",
            "check_type": "seal",
            "defect_count": 0,
            "checked_on": "2027-07-09",
            "fee_cents": 8500,
        },
    ),
    (
        "terminal_dwell_record",
        "departed>stored",
        {
            "code": "TDR-24",
            "terminal_name": "Munich Riem",
            "dwell_hours": 39,
            "free_hours": 24,
            "arrived_on": "2027-07-12",
            "storage_cents": 22500,
        },
    ),
    (
        "combined_transport_document",
        "surrendered>issued",
        {
            "code": "CTD-11",
            "document_type": "through_bill",
            "issuer_name": "Nile Intermodal BV",
            "issued_on": "2027-07-05",
            "copies_count": 3,
            "fee_cents": 19000,
        },
    ),
    (
        "intermodal_capacity_reservation",
        "used>confirmed",
        {
            "code": "ICR-38",
            "operator_name": "Alpine Rail Cargo",
            "slots_reserved": 40,
            "slots_used": 37,
            "reserved_on": "2027-07-01",
            "reservation_cents": 520000,
        },
    ),
    (
        "modal_delay_claim",
        "paid>investigating",
        {
            "code": "MDC-7",
            "responsible_mode": "rail",
            "delay_hours": 26,
            "evidence_count": 5,
            "claimed_cents": 187000,
            "filed_on": "2027-07-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_intermodal_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_intermodal_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "intermodal_journey",
        {
            "reference": "IMJ-R1",
            "origin_terminal": "Alexandria rail terminal",
            "destination_terminal": "Munich Riem",
            "mode_sequence": "sea rail road",
            "freight_cents": 3560000,
        },
        {
            "reference": "IMJ-R2",
            "origin_terminal": "Damietta terminal",
            "destination_terminal": "Vienna south",
            "mode_sequence": "sea rail",
            "freight_cents": 1290000,
        },
    )
    child = seed(
        "mode_transfer_event",
        intermodal_journey=pid,
        code="MTE-R1",
        from_mode="sea",
        to_mode="rail",
        terminal_name="Trieste intermodal terminal",
        handling_minutes=48,
        lift_cents=64000,
    )
    engine.transition(ACTOR, "mode_transfer_event", child["id"], "lifting")
    engine.transition(ACTOR, "mode_transfer_event", child["id"], "transferred")
    seed(
        "modal_delay_claim",
        intermodal_journey=pid,
        code="MDC-R1",
        responsible_mode="rail",
        claimed_cents=187000,
    )
    assert intermodal_pipeline(engine, ACTOR) == {
        "journeys_by_state": {
            "planned": 1,
            "cancelled": 1,
        },
        "transfers_by_from_mode": {
            "sea": 1,
        },
        "delay_claims_by_mode": {
            "rail": 1,
        },
    }
    assert intermodal_freight_by_mode_sequence(engine, ACTOR) == {
        "freight_cents_by_mode_sequence": {
            "sea rail road": 3560000,
        },
        "freight_total_cents": 4850000,
        "freight_known": 2,
    }
    assert intermodal_transfer_costs(engine, ACTOR) == {
        "transferred_lift_totals": {
            "lift_cents": 64000,
            "handling_minutes": 48,
        },
        "delay_claim_cents_by_state": {
            "filed": 187000,
        },
    }
