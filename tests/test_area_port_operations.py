"""Outcome tests for the port_operations catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_port_operations import (
    port_moves,
    terminal_call_pipeline,
    terminal_charges_by_type,
)

BEHAVIOUR_CASES = (
    (
        "terminal_call",
        "departed>berthed",
        {
            "reference": "TC-2027-118",
            "vessel_name": "MV Nile Star",
            "terminal": "Alexandria T1",
            "eta_on": "2027-03-05",
            "etd_on": "2027-03-07",
            "moves": 640,
            "call_cents": 950000,
        },
    ),
    (
        "berth_window",
        "released>allocated",
        {
            "code": "BW-T1-04",
            "berth_name": "Berth 4",
            "window_on": "2027-03-05",
            "length_mm": 320000,
            "fee_cents": 280000,
        },
    ),
    (
        "stevedore_order",
        "completed>gang_assigned",
        {
            "reference": "STV-77",
            "gang_size": 18,
            "shift": "night",
            "moves": 320,
            "labour_cents": 410000,
            "ordered_on": "2027-03-04",
        },
    ),
    (
        "terminal_charge",
        "disputed>invoiced",
        {
            "reference": "TCH-301",
            "charge_type": "thc",
            "amount_cents": 18500,
            "units": 40,
            "charged_on": "2027-03-06",
        },
    ),
    (
        "gate_pass",
        "issued>used",
        {
            "reference": "GP-9917",
            "terminal": "Alexandria T1",
            "driver_name": "K. Mansour",
            "valid_on": "2027-03-06",
            "visits": 1,
            "fee_cents": 2500,
        },
    ),
    (
        "vessel_arrival",
        "departed>arrived",
        {
            "reference": "VA-118",
            "vessel_name": "MV Nile Star",
            "voyage_number": "V118E",
            "terminal": "Alexandria T1",
            "arrived_on": "2027-03-05",
            "draft_mm": 13500,
            "pilot_cents": 120000,
        },
    ),
    (
        "discharge_list",
        "short_landed>confirmed",
        {
            "reference": "DIS-118",
            "containers": 320,
            "gross_grams": 4800000000,
            "handling_cents": 720000,
            "discharge_on": "2027-03-05",
        },
    ),
    (
        "load_list",
        "rolled>confirmed",
        {
            "reference": "LOD-118",
            "containers": 300,
            "gross_grams": 4500000000,
            "handling_cents": 675000,
            "rolled_count": 0,
            "load_on": "2027-03-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_port_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_port_operations_reports_exact(engine: Engine, seed) -> None:
    call = seed(
        "terminal_call",
        reference="TC-R1",
        vessel_name="MV Nile Star",
        terminal="Alexandria T1",
        moves=640,
        call_cents=950000,
    )
    seed(
        "terminal_charge",
        terminal_call=call["id"],
        reference="TCH-R1",
        charge_type="thc",
        amount_cents=18500,
        units=40,
    )
    seed(
        "terminal_charge",
        terminal_call=call["id"],
        reference="TCH-R2",
        charge_type="storage",
        amount_cents=9000,
        units=12,
    )
    seed(
        "discharge_list",
        terminal_call=call["id"],
        reference="DIS-R1",
        containers=320,
        handling_cents=720000,
    )
    seed(
        "load_list",
        terminal_call=call["id"],
        reference="LOD-R1",
        containers=300,
        handling_cents=675000,
    )
    seed(
        "stevedore_order",
        terminal_call=call["id"],
        reference="STV-R1",
        gang_size=18,
        shift="night",
        moves=320,
        labour_cents=410000,
    )
    assert terminal_call_pipeline(engine, ACTOR) == {
        "calls_by_state": {"scheduled": 1},
        "calls_by_terminal": {"Alexandria T1": 1},
        "gate_passes_by_state": {},
    }
    assert terminal_charges_by_type(engine, ACTOR) == {
        "charge_cents_by_type": {"thc": 18500, "storage": 9000},
        "charge_total_cents": 27500,
        "charge_known": 2,
    }
    assert port_moves(engine, ACTOR) == {
        "discharge_totals": {"containers": 320, "handling_cents": 720000},
        "load_totals": {"containers": 300, "handling_cents": 675000},
        "labour_cents_by_shift": {"night": 410000},
    }
