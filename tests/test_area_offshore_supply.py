"""Outcome tests for the offshore_supply catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_offshore_supply import (
    offshore_charter_by_platform,
    offshore_costs,
    offshore_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "offshore_supply_run",
        "discharged>loading",
        {
            "reference": "OSR-301",
            "platform_name": "Zohr jacket A",
            "supply_vessel": "PSV Nile Wave",
            "deck_cargo_grams": 486000000,
            "charter_cents": 38500000,
            "sailing_on": "2027-05-11",
        },
    ),
    (
        "platform_cargo_item",
        "delivered>loaded",
        {
            "code": "PCI-88",
            "description": "drill pipe bundle",
            "weight_grams": 18400000,
            "lift_count": 4,
            "manifested_on": "2027-05-10",
            "value_cents": 9200000,
        },
    ),
    (
        "offshore_crew_transfer",
        "completed>briefed",
        {
            "reference": "OCT-19",
            "passenger_count": 14,
            "transfer_kind": "helicopter",
            "transfer_on": "2027-05-12",
            "fare_cents": 1960000,
        },
    ),
    (
        "deck_container_stow",
        "released>lashed",
        {
            "code": "DCS-42",
            "bay": "deck bay 3",
            "lashing_count": 16,
            "stowed_on": "2027-05-10",
            "handling_cents": 640000,
        },
    ),
    (
        "rig_fuel_delivery",
        "invoiced>pumped",
        {
            "reference": "RFD-7",
            "fuel_kind": "marine_gas_oil",
            "litres_count": 92000,
            "delivered_on": "2027-05-12",
            "amount_cents": 7820000,
        },
    ),
    (
        "offshore_waste_backload",
        "disposed>contained",
        {
            "code": "OWB-23",
            "waste_kind": "drill_cuttings",
            "weight_grams": 26500000,
            "declared_on": "2027-05-13",
            "disposal_cents": 1430000,
        },
    ),
    (
        "platform_standby_charge",
        "invoiced>approved",
        {
            "reference": "PSC-5",
            "standby_hours": 11,
            "weather_kind": "swell",
            "accrued_on": "2027-05-12",
            "amount_cents": 2475000,
        },
    ),
    (
        "supply_vessel_inspection",
        "rectified>passed",
        {
            "code": "SVI-31",
            "inspector": "R. Adeyemi",
            "inspected_on": "2027-05-09",
            "defect_count": 2,
            "fee_cents": 510000,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_offshore_supply_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_offshore_supply_reports_exact(engine: Engine, seed) -> None:
    run = seed(
        "offshore_supply_run",
        reference="OSR-R1",
        platform_name="Zohr jacket A",
        supply_vessel="PSV Nile Wave",
        charter_cents=38500000,
    )
    cancelled = seed(
        "offshore_supply_run",
        reference="OSR-R2",
        platform_name="Baltim South",
        supply_vessel="PSV Delta Star",
        charter_cents=12000000,
    )
    engine.transition(ACTOR, "offshore_supply_run", cancelled["id"], "cancelled")
    fuel = seed(
        "rig_fuel_delivery",
        offshore_supply_run=run["id"],
        reference="RFD-R1",
        fuel_kind="marine_gas_oil",
        litres_count=92000,
        amount_cents=7820000,
    )
    engine.transition(ACTOR, "rig_fuel_delivery", fuel["id"], "pumped")
    engine.transition(ACTOR, "rig_fuel_delivery", fuel["id"], "metered")
    engine.transition(ACTOR, "rig_fuel_delivery", fuel["id"], "invoiced")
    standby = seed(
        "platform_standby_charge",
        offshore_supply_run=run["id"],
        reference="PSC-R1",
        standby_hours=11,
        weather_kind="swell",
        amount_cents=2475000,
    )
    engine.transition(ACTOR, "platform_standby_charge", standby["id"], "approved")
    assert offshore_pipeline(engine, ACTOR) == {
        "runs_by_state": {"planned": 1, "cancelled": 1},
        "crew_transfers_by_kind": {},
        "backloads_by_state": {},
    }
    assert offshore_charter_by_platform(engine, ACTOR) == {
        "charter_cents_by_platform": {"Zohr jacket A": 38500000},
        "charter_total_cents": 50500000,
        "charter_known": 2,
    }
    assert offshore_costs(engine, ACTOR) == {
        "invoiced_fuel_totals": {"amount_cents": 7820000, "litres_count": 92000},
        "standby_cents_by_state": {"approved": 2475000},
    }
