"""Outcome tests for the tank_containers catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_tank_containers import REGISTRY


def test_tank_unit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_unit",
        "in_service>leased",
        code="TCLU-1001",
        capacity_litres=26000,
        lining="stainless",
        tare_grams=3850000,
        purchase_cents=4200000,
        built_on="2024-06-15",
    )


def test_tank_booking_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_booking",
        "discharged>confirmed",
        reference="TB-300",
        cargo_name="caustic soda solution",
        hazard_class="8",
        freight_cents=540000,
        load_on="2027-06-01",
    )


def test_tank_cleaning_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_cleaning_record",
        "certified>cleaning",
        code="TC-18",
        previous_cargo="palm oil",
        wash_type="steam",
        residue_ppm=12,
        cost_cents=95000,
        cleaned_on="2027-05-28",
    )


def test_tank_heating_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_heating_record",
        "completed>heating",
        code="TH-9",
        target_celsius="60.0",
        steam_hours=14,
        heating_cents=72000,
        started_on="2027-06-02",
    )


def test_tank_periodic_test_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_periodic_test",
        "passed>testing",
        code="TPT-5",
        test_type="hydraulic",
        pressure_bar=6,
        fee_cents=110000,
        tested_on="2027-05-20",
        next_due_on="2032-05-20",
    )


def test_tank_repair_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_repair_order",
        "completed>quoted",
        reference="TRO-12",
        defect="valve seat corrosion",
        labour_minutes=360,
        repair_cents=230000,
        raised_on="2027-05-22",
    )


def test_tank_lease_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tank_lease",
        "closed>active",
        reference="TL-40",
        lessee_name="Chembulk Trading",
        daily_rate_cents=1850,
        deposit_cents=500000,
        start_on="2027-06-01",
        end_on="2028-05-31",
    )


def test_cargo_residue_disposal_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cargo_residue_disposal",
        "certified>manifested",
        code="CRD-3",
        waste_type="oily_water",
        quantity_grams=820000,
        disposal_cents=64000,
        disposed_on="2027-05-29",
    )


def test_tank_containers_reports_exact(engine: Engine) -> None:
    unit = make(engine, "tank_unit", code="TCLU-R1", capacity_litres=26000, lining="stainless")
    make(
        engine,
        "tank_booking",
        reference="TB-R1",
        tank_unit=unit["id"],
        cargo_name="caustic soda solution",
        freight_cents=540000,
    )
    cancelled = make(
        engine,
        "tank_booking",
        reference="TB-R2",
        tank_unit=unit["id"],
        cargo_name="palm oil",
        freight_cents=180000,
    )
    engine.transition(ACTOR, "tank_booking", cancelled["id"], "cancelled")
    repair = make(
        engine,
        "tank_repair_order",
        tank_unit=unit["id"],
        reference="TRO-R1",
        defect="valve seat corrosion",
        labour_minutes=360,
        repair_cents=230000,
    )
    for state in ("quoted", "approved", "in_repair", "completed"):
        engine.transition(ACTOR, "tank_repair_order", repair["id"], state)
    make(
        engine,
        "tank_cleaning_record",
        tank_unit=unit["id"],
        code="TC-R1",
        previous_cargo="palm oil",
        wash_type="steam",
        cost_cents=95000,
    )
    assert REGISTRY["tank-pipeline"](engine, ACTOR) == {
        "units_by_state": {"available": 1},
        "bookings_by_state": {"requested": 1, "cancelled": 1},
        "cleanings_by_wash_type": {"steam": 1},
    }
    assert REGISTRY["tank-freight-by-cargo"](engine, ACTOR) == {
        "freight_cents_by_cargo": {"caustic soda solution": 540000},
        "freight": 720000,
        "freight_known": 2,
    }
    assert REGISTRY["tank-maintenance-costs"](engine, ACTOR) == {
        "completed_repair_totals": {"repair_cents": 230000, "labour_minutes": 360},
        "cleaning_cost_cents_by_wash_type": {"steam": 95000},
    }
