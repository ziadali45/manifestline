"""Outcome tests for the energy_projects catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_energy_projects import REGISTRY


def test_energy_project_cargo_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "energy_project_cargo",
        "delivered>booked",
        reference="EP-100",
        sector="wind",
        site_name="Ras Ghareb wind farm",
        component_count=42,
        freight_cents=18450000,
        dispatch_on="2027-05-03",
        install_on="2027-08-19",
    )


def test_wind_turbine_lift_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "wind_turbine_lift",
        "bolted>rigged",
        code="WTL-7",
        turbine_model="V162-6.2 MW turbine",
        blade_length_mm=81000,
        nacelle_grams=68500000,
        crane_capacity_tonnes=800,
        lift_cents=9650000,
        lift_on="2027-06-11",
    )


def test_solar_module_consignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "solar_module_consignment",
        "delivered>packed",
        code="SMC-21",
        panel_count=18432,
        module_wattage=670,
        pallet_count=384,
        breakage_bp=35,
        freight_cents=7620000,
        eta_on="2027-05-28",
    )


def test_transformer_move_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "transformer_move",
        "delivered>permitted",
        reference="TRM-4",
        voltage_kv=220,
        weight_grams=148000000,
        escort_required=True,
        haulage_cents=12400000,
        move_on="2027-07-02",
    )


def test_cable_drum_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cable_drum_delivery",
        "delivered>loaded",
        code="CDD-18",
        drum_count=26,
        cable_metres=52000,
        drum_diameter_mm=3400,
        freight_cents=2980000,
        deliver_on="2027-06-24",
    )


def test_offshore_module_loadout_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "offshore_module_loadout",
        "sailed>ballasted",
        reference="OML-2",
        module_name="topsides process module",
        deck_area_sqm=1450,
        ballast_tonnes=3200,
        loadout_cents=21500000,
        window_on="2027-09-06",
    )


def test_battery_storage_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "battery_storage_delivery",
        "commissioned>prepared",
        code="BSD-9",
        rack_count=96,
        capacity_mwh=192,
        charge_bp=3000,
        hazmat_class="UN3480 class 9",
        freight_cents=8840000,
        eta_on="2027-07-21",
    )


def test_energy_site_delivery_slot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "energy_site_delivery_slot",
        "unloaded>confirmed",
        code="ESD-31",
        gate_name="Gate C laydown",
        vehicle_count=14,
        escort_fee_cents=420000,
        slot_on="2027-06-11",
        induction_complete=True,
    )


def test_energy_projects_reports_exact(engine: Engine) -> None:
    cargo = make(
        engine,
        "energy_project_cargo",
        reference="EP-R1",
        sector="wind",
        site_name="Ras Ghareb wind farm",
        component_count=42,
        freight_cents=18450000,
    )
    cancelled = make(
        engine,
        "energy_project_cargo",
        reference="EP-R2",
        sector="solar",
        site_name="Benban solar park",
        component_count=18,
        freight_cents=9200000,
    )
    engine.transition(ACTOR, "energy_project_cargo", cancelled["id"], "cancelled")
    lift = make(
        engine,
        "wind_turbine_lift",
        energy_project_cargo=cargo["id"],
        code="WTL-R1",
        turbine_model="V162-6.2 MW turbine",
        blade_length_mm=81000,
        nacelle_grams=68500000,
        lift_cents=9650000,
    )
    for state in ("rigged", "lifted", "bolted"):
        engine.transition(ACTOR, "wind_turbine_lift", lift["id"], state)
    make(
        engine,
        "battery_storage_delivery",
        energy_project_cargo=cargo["id"],
        code="BSD-R1",
        rack_count=96,
        freight_cents=8840000,
    )
    make(
        engine,
        "offshore_module_loadout",
        energy_project_cargo=cargo["id"],
        reference="OML-R1",
        module_name="topsides process module",
        loadout_cents=21500000,
    )
    assert REGISTRY["energy-project-pipeline"](engine, ACTOR) == {
        "cargo_by_state": {"planned": 1, "cancelled": 1},
        "turbine_lifts_by_state": {"bolted": 1},
        "battery_deliveries_by_state": {"planned": 1},
    }
    assert REGISTRY["energy-freight-by-sector"](engine, ACTOR) == {
        "freight_cents_by_sector": {"wind": 18450000},
        "freight": 27650000,
        "freight_known": 2,
    }
    assert REGISTRY["energy-lift-and-loadout-costs"](engine, ACTOR) == {
        "bolted_lift_totals": {"lift_cents": 9650000, "nacelle_grams": 68500000},
        "loadout_cents_by_state": {"planned": 21500000},
    }
