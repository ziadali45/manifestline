"""Outcome tests for the port_operations catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_port_operations import (
    port_moves,
    terminal_call_pipeline,
    terminal_charges_by_type,
)


def test_terminal_call_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "terminal_call",
        reference="TC-2027-118",
        vessel_name="MV Nile Star",
        terminal="Alexandria T1",
        eta_on="2027-03-05",
        etd_on="2027-03-07",
        moves=640,
        call_cents=950000,
    )
    assert row["state"] == "scheduled"
    assert row["reference"] == "TC-2027-118"
    assert row["vessel_name"] == "MV Nile Star"
    assert row["terminal"] == "Alexandria T1"
    assert row["eta_on"] == "2027-03-05"
    assert row["etd_on"] == "2027-03-07"
    assert row["moves"] == 640
    assert row["call_cents"] == 950000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "terminal_call", row["id"], "departed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "terminal_call",
            reference="TC-2027-118",
            vessel_name="MV Nile Star",
            terminal="Alexandria T1",
            eta_on="2027-03-05",
            etd_on="2027-03-07",
            moves=640,
            call_cents=950000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "terminal_call", row["id"], "berthed")
    assert moved["state"] == "berthed"
    assert engine.get(ACTOR, "terminal_call", row["id"])["id"] == row["id"]


def test_berth_window_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "berth_window",
        code="BW-T1-04",
        berth_name="Berth 4",
        window_on="2027-03-05",
        length_mm=320000,
        fee_cents=280000,
    )
    assert row["state"] == "requested"
    assert row["code"] == "BW-T1-04"
    assert row["berth_name"] == "Berth 4"
    assert row["window_on"] == "2027-03-05"
    assert row["length_mm"] == 320000
    assert row["fee_cents"] == 280000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "berth_window", row["id"], "released")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "berth_window",
            code="BW-T1-04",
            berth_name="Berth 4",
            window_on="2027-03-05",
            length_mm=320000,
            fee_cents=280000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "berth_window", row["id"], "allocated")
    assert moved["state"] == "allocated"
    assert engine.get(ACTOR, "berth_window", row["id"])["id"] == row["id"]


def test_stevedore_order_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "stevedore_order",
        reference="STV-77",
        gang_size=18,
        shift="night",
        moves=320,
        labour_cents=410000,
        ordered_on="2027-03-04",
    )
    assert row["state"] == "ordered"
    assert row["reference"] == "STV-77"
    assert row["gang_size"] == 18
    assert row["shift"] == "night"
    assert row["moves"] == 320
    assert row["labour_cents"] == 410000
    assert row["ordered_on"] == "2027-03-04"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "stevedore_order", row["id"], "completed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "stevedore_order",
            reference="STV-77",
            gang_size=18,
            shift="night",
            moves=320,
            labour_cents=410000,
            ordered_on="2027-03-04",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "stevedore_order", row["id"], "gang_assigned")
    assert moved["state"] == "gang_assigned"
    assert engine.get(ACTOR, "stevedore_order", row["id"])["id"] == row["id"]


def test_terminal_charge_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "terminal_charge",
        reference="TCH-301",
        charge_type="thc",
        amount_cents=18500,
        units=40,
        charged_on="2027-03-06",
    )
    assert row["state"] == "raised"
    assert row["reference"] == "TCH-301"
    assert row["charge_type"] == "thc"
    assert row["amount_cents"] == 18500
    assert row["units"] == 40
    assert row["charged_on"] == "2027-03-06"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "terminal_charge", row["id"], "disputed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "terminal_charge",
            reference="TCH-301",
            charge_type="thc",
            amount_cents=18500,
            units=40,
            charged_on="2027-03-06",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "terminal_charge", row["id"], "invoiced")
    assert moved["state"] == "invoiced"
    assert engine.get(ACTOR, "terminal_charge", row["id"])["id"] == row["id"]


def test_gate_pass_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "gate_pass",
        reference="GP-9917",
        terminal="Alexandria T1",
        driver_name="K. Mansour",
        valid_on="2027-03-06",
        visits=1,
        fee_cents=2500,
    )
    assert row["state"] == "issued"
    assert row["reference"] == "GP-9917"
    assert row["terminal"] == "Alexandria T1"
    assert row["driver_name"] == "K. Mansour"
    assert row["valid_on"] == "2027-03-06"
    assert row["visits"] == 1
    assert row["fee_cents"] == 2500
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "gate_pass", row["id"], "issued")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "gate_pass",
            reference="GP-9917",
            terminal="Alexandria T1",
            driver_name="K. Mansour",
            valid_on="2027-03-06",
            visits=1,
            fee_cents=2500,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "gate_pass", row["id"], "used")
    assert moved["state"] == "used"
    assert engine.get(ACTOR, "gate_pass", row["id"])["id"] == row["id"]


def test_vessel_arrival_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "vessel_arrival",
        reference="VA-118",
        vessel_name="MV Nile Star",
        voyage_number="V118E",
        terminal="Alexandria T1",
        arrived_on="2027-03-05",
        draft_mm=13500,
        pilot_cents=120000,
    )
    assert row["state"] == "expected"
    assert row["reference"] == "VA-118"
    assert row["vessel_name"] == "MV Nile Star"
    assert row["voyage_number"] == "V118E"
    assert row["terminal"] == "Alexandria T1"
    assert row["arrived_on"] == "2027-03-05"
    assert row["draft_mm"] == 13500
    assert row["pilot_cents"] == 120000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "vessel_arrival", row["id"], "departed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "vessel_arrival",
            reference="VA-118",
            vessel_name="MV Nile Star",
            voyage_number="V118E",
            terminal="Alexandria T1",
            arrived_on="2027-03-05",
            draft_mm=13500,
            pilot_cents=120000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "vessel_arrival", row["id"], "arrived")
    assert moved["state"] == "arrived"
    assert engine.get(ACTOR, "vessel_arrival", row["id"])["id"] == row["id"]


def test_discharge_list_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "discharge_list",
        reference="DIS-118",
        containers=320,
        gross_grams=4800000000,
        handling_cents=720000,
        discharge_on="2027-03-05",
    )
    assert row["state"] == "draft"
    assert row["reference"] == "DIS-118"
    assert row["containers"] == 320
    assert row["gross_grams"] == 4800000000
    assert row["handling_cents"] == 720000
    assert row["discharge_on"] == "2027-03-05"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "discharge_list", row["id"], "short_landed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "discharge_list",
            reference="DIS-118",
            containers=320,
            gross_grams=4800000000,
            handling_cents=720000,
            discharge_on="2027-03-05",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "discharge_list", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "discharge_list", row["id"])["id"] == row["id"]


def test_load_list_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "load_list",
        reference="LOD-118",
        containers=300,
        gross_grams=4500000000,
        handling_cents=675000,
        rolled_count=0,
        load_on="2027-03-06",
    )
    assert row["state"] == "draft"
    assert row["reference"] == "LOD-118"
    assert row["containers"] == 300
    assert row["gross_grams"] == 4500000000
    assert row["handling_cents"] == 675000
    assert row["rolled_count"] == 0
    assert row["load_on"] == "2027-03-06"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "load_list", row["id"], "rolled")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "load_list",
            reference="LOD-118",
            containers=300,
            gross_grams=4500000000,
            handling_cents=675000,
            rolled_count=0,
            load_on="2027-03-06",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "load_list", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "load_list", row["id"])["id"] == row["id"]


def test_port_operations_reports_exact(engine: Engine) -> None:
    call = make(
        engine,
        "terminal_call",
        reference="TC-R1",
        vessel_name="MV Nile Star",
        terminal="Alexandria T1",
        moves=640,
        call_cents=950000,
    )
    make(
        engine,
        "terminal_charge",
        terminal_call=call["id"],
        reference="TCH-R1",
        charge_type="thc",
        amount_cents=18500,
        units=40,
    )
    make(
        engine,
        "terminal_charge",
        terminal_call=call["id"],
        reference="TCH-R2",
        charge_type="storage",
        amount_cents=9000,
        units=12,
    )
    make(
        engine,
        "discharge_list",
        terminal_call=call["id"],
        reference="DIS-R1",
        containers=320,
        handling_cents=720000,
    )
    make(
        engine,
        "load_list",
        terminal_call=call["id"],
        reference="LOD-R1",
        containers=300,
        handling_cents=675000,
    )
    make(
        engine,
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
