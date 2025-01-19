"""Outcome tests for the dry_bulk catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_dry_bulk import REGISTRY

BEHAVIOUR_CASES = (
    (
        "dry_bulk_voyage",
        "loaded>loading",
        {
            "reference": "DB-100",
            "vessel_name": "MV Nile Star",
            "load_port": "EGDAM",
            "discharge_port": "ROCND",
            "cargo_type": "grain",
            "freight_cents": 3200000,
            "laycan_on": "2027-05-08",
        },
    ),
    (
        "dry_bulk_cargo_lot",
        "loading>stockpiled",
        {
            "code": "DL-31",
            "commodity": "milling wheat",
            "quantity_grams": 45000000000,
            "moisture_bp": 1250,
            "value_cents": 18000000,
        },
    ),
    (
        "dry_bulk_hold_inspection",
        "passed>inspecting",
        {
            "code": "DH-4",
            "hold_number": 3,
            "inspector": "Capt. R. Aziz",
            "finding_count": 1,
            "fee_cents": 85000,
            "inspected_on": "2027-05-07",
        },
    ),
    (
        "dry_bulk_loading_record",
        "completed>loading",
        {
            "code": "DO-8",
            "loader_name": "Damietta Grain Terminal",
            "berth": "B-4",
            "loaded_grams": 44800000000,
            "cost_cents": 410000,
            "loaded_on": "2027-05-10",
        },
    ),
    (
        "dry_bulk_discharge_record",
        "completed>discharging",
        {
            "code": "DD-6",
            "receiver": "Constanta Silos",
            "discharged_grams": 44800000000,
            "shortage_bp": 44,
            "cost_cents": 260000,
            "discharged_on": "2027-05-18",
        },
    ),
    (
        "dry_bulk_draft_reading",
        "verified>calculated",
        {
            "code": "DR-2",
            "draft_forward_mm": 9200,
            "draft_aft_mm": 9600,
            "displacement_grams": 52000000000,
            "surveyor": "Capt. R. Aziz",
            "read_on": "2027-05-10",
        },
    ),
    (
        "dry_bulk_stockpile",
        "ready>building",
        {
            "code": "DS-11",
            "yard_name": "Damietta yard 2",
            "pile_grams": 45000000000,
            "stored_on": "2027-05-05",
        },
    ),
    (
        "dry_bulk_sample_analysis",
        "reported>analysing",
        {
            "code": "DA-9",
            "laboratory": "Alexandria Grain Lab",
            "moisture_bp": 1250,
            "protein_bp": 1180,
            "fee_cents": 62000,
            "sampled_on": "2027-05-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_dry_bulk_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_dry_bulk_reports_exact(engine: Engine, seed) -> None:
    voyage = seed(
        "dry_bulk_voyage",
        reference="DB-R1",
        vessel_name="MV Nile Star",
        load_port="EGDAM",
        discharge_port="ROCND",
        cargo_type="grain",
        freight_cents=3200000,
    )
    cancelled = seed(
        "dry_bulk_voyage",
        reference="DB-R2",
        vessel_name="MV Delta",
        load_port="EGALY",
        discharge_port="TRMER",
        cargo_type="coal",
        freight_cents=2100000,
    )
    engine.transition(ACTOR, "dry_bulk_voyage", cancelled["id"], "cancelled")
    lot = seed(
        "dry_bulk_cargo_lot",
        dry_bulk_voyage=voyage["id"],
        code="DL-R1",
        commodity="milling wheat",
        quantity_grams=45000000000,
        value_cents=18000000,
    )
    seed(
        "dry_bulk_hold_inspection",
        dry_bulk_voyage=voyage["id"],
        code="DH-R1",
        hold_number=3,
    )
    discharge = seed(
        "dry_bulk_discharge_record",
        dry_bulk_cargo_lot=lot["id"],
        code="DD-R1",
        receiver="Constanta Silos",
        discharged_grams=44800000000,
        cost_cents=260000,
    )
    for state in ("discharging", "completed"):
        engine.transition(ACTOR, "dry_bulk_discharge_record", discharge["id"], state)
    assert REGISTRY["dry-bulk-pipeline"](engine, ACTOR) == {
        "voyages_by_state": {"planned": 1, "cancelled": 1},
        "cargo_lots_by_state": {"booked": 1},
        "hold_inspections_by_state": {"scheduled": 1},
    }
    assert REGISTRY["dry-bulk-freight-by-cargo"](engine, ACTOR) == {
        "freight_cents_by_cargo_type": {"grain": 3200000},
        "freight": 5300000,
        "freight_known": 2,
    }
    assert REGISTRY["dry-bulk-discharge-and-lots"](engine, ACTOR) == {
        "completed_discharge_totals": {"discharged_grams": 44800000000, "cost_cents": 260000},
        "lot_value_cents_by_state": {"booked": 18000000},
    }
