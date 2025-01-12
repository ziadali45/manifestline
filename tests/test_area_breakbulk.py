"""Outcome tests for the breakbulk catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_breakbulk import REGISTRY

BEHAVIOUR_CASES = (
    (
        "breakbulk_booking",
        "loaded>confirmed",
        {
            "reference": "BB-100",
            "commodity": "steel coils",
            "pieces": 48,
            "weight_grams": 960000000,
            "load_port": "EGALY",
            "discharge_port": "DEHAM",
            "freight_cents": 850000,
            "load_on": "2027-03-10",
        },
    ),
    (
        "stowage_plan",
        "executed>approved",
        {
            "code": "STW-3",
            "hold_name": "hold 2",
            "planned_pieces": 48,
            "planned_weight_grams": 940000000,
            "utilisation_bp": 8200,
            "prepared_on": "2027-03-08",
        },
    ),
    (
        "lift_plan",
        "landed>rigged",
        {
            "code": "LFT-9",
            "piece_description": "transformer unit",
            "weight_grams": 42000000,
            "crane_capacity_grams": 60000000,
            "rigging_type": "spreader",
            "lift_on": "2027-03-10",
            "cost_cents": 180000,
        },
    ),
    (
        "dunnage_record",
        "installed>delivered",
        {
            "code": "DUN-14",
            "material": "timber",
            "quantity": 240,
            "cost_cents": 36000,
            "placed_on": "2027-03-10",
        },
    ),
    (
        "lashing_certificate",
        "expired>signed",
        {
            "reference": "LASH-21",
            "surveyor": "R. Okafor",
            "lashing_points": 96,
            "tension_kn": 45,
            "issued_on": "2027-03-11",
            "fee_cents": 27500,
        },
    ),
    (
        "breakbulk_tally",
        "closed>reconciled",
        {
            "code": "TLY-6",
            "tally_clerk": "S. Mansour",
            "counted_pieces": 120,
            "damaged_pieces": 2,
            "tally_on": "2027-03-12",
        },
    ),
    (
        "hold_cleaning_order",
        "inspected>in_progress",
        {
            "code": "HCO-4",
            "hold_name": "hold 1",
            "cleaning_type": "wash",
            "cost_cents": 52000,
            "scheduled_on": "2027-03-06",
        },
    ),
    (
        "breakbulk_claim",
        "settled>investigating",
        {
            "reference": "BBC-2",
            "claim_type": "damage",
            "claimed_cents": 75000,
            "filed_on": "2027-03-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_breakbulk_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_breakbulk_reports_exact(engine: Engine, seed) -> None:
    booking = seed(
        "breakbulk_booking",
        reference="BB-R1",
        commodity="steel coils",
        pieces=48,
        load_port="EGALY",
        discharge_port="DEHAM",
        freight_cents=850000,
    )
    cancelled = seed(
        "breakbulk_booking",
        reference="BB-R2",
        commodity="timber packs",
        pieces=30,
        load_port="EGALY",
        discharge_port="NLRTM",
        freight_cents=300000,
    )
    engine.transition(ACTOR, "breakbulk_booking", cancelled["id"], "cancelled")
    seed(
        "breakbulk_tally",
        breakbulk_booking=booking["id"],
        code="TLY-R1",
        counted_pieces=120,
        damaged_pieces=2,
        tally_on="2027-03-12",
    )
    seed(
        "breakbulk_claim",
        breakbulk_booking=booking["id"],
        reference="BBC-R1",
        claim_type="damage",
        claimed_cents=75000,
    )
    lift = seed(
        "lift_plan",
        breakbulk_booking=booking["id"],
        code="LFT-R1",
        piece_description="transformer unit",
        weight_grams=42000000,
        cost_cents=180000,
    )
    for state in ("rigged", "lifted", "landed"):
        engine.transition(ACTOR, "lift_plan", lift["id"], state)
    dunnage = seed(
        "dunnage_record",
        breakbulk_booking=booking["id"],
        code="DUN-R1",
        material="timber",
        quantity=240,
        cost_cents=36000,
    )
    engine.transition(ACTOR, "dunnage_record", dunnage["id"], "delivered")
    engine.transition(ACTOR, "dunnage_record", dunnage["id"], "installed")
    assert REGISTRY["breakbulk-pipeline"](engine, ACTOR) == {
        "bookings_by_state": {"requested": 1, "cancelled": 1},
        "tallies_by_state": {"open": 1},
        "claims_by_type": {"damage": 1},
    }
    assert REGISTRY["breakbulk-freight-by-commodity"](engine, ACTOR) == {
        "freight_cents_by_commodity": {"steel coils": 850000},
        "claim_cents_by_type": {"damage": 75000},
        "freight_total": 1150000,
        "freight_total_known": 2,
    }
    assert REGISTRY["breakbulk-handling-costs"](engine, ACTOR) == {
        "lift_totals": {"cost_cents": 180000, "weight_grams": 42000000},
        "dunnage_totals": {"cost_cents": 36000, "quantity": 240},
    }
