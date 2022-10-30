"""Outcome tests for the construction_logistics catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_construction_logistics import REGISTRY


def test_construction_logistics_plan_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "construction_logistics_plan",
        "completed>active",
        code="CLP-1",
        site_name="New Administrative Capital tower",
        project_type="tower",
        budget_cents=92000000,
        starts_on="2027-02-01",
        ends_on="2028-11-30",
    )


def test_tower_crane_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tower_crane_delivery",
        "erected>permitted",
        code="TCD-6",
        crane_model="flat-top tower crane 280",
        jib_length_mm=75000,
        section_count=38,
        haulage_cents=11800000,
        deliver_on="2027-03-16",
    )


def test_precast_panel_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "precast_panel_delivery",
        "installed>cast",
        code="PPD-22",
        panel_count=146,
        heaviest_panel_grams=8400000,
        freight_cents=9640000,
        deliver_on="2027-04-09",
    )


def test_structural_steel_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "structural_steel_delivery",
        "delivered>fabricated",
        reference="SSD-37",
        tonnes=2850,
        member_count=4120,
        coating="fireproofed",
        freight_cents=17350000,
        eta_on="2027-04-27",
    )


def test_ready_mix_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "ready_mix_delivery",
        "poured>batched",
        code="RMD-91",
        volume_cbm=640,
        truck_count=80,
        slump_mm=120,
        concrete_cents=5120000,
        pour_on="2027-03-22",
    )


def test_scaffold_equipment_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "scaffold_equipment_delivery",
        "erected>picked",
        code="SED-14",
        frame_count=2400,
        board_count=6800,
        hire_cents=3870000,
        deliver_on="2027-03-08",
        inspected=True,
    )


def test_site_material_calloff_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "site_material_calloff",
        "delivered>approved",
        reference="CMO-58",
        material_name="reinforcement bar 16mm",
        tonnes=420,
        order_cents=28900000,
        needed_on="2027-03-29",
    )


def test_construction_waste_collection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "construction_waste_collection",
        "disposed>collected",
        code="CWC-33",
        skip_count=24,
        waste_type="mixed",
        tonnes=360,
        disposal_cents=2140000,
        collect_on="2027-03-25",
    )


def test_construction_logistics_reports_exact(engine: Engine) -> None:
    plan = make(
        engine,
        "construction_logistics_plan",
        code="CLP-R1",
        site_name="New Administrative Capital tower",
        project_type="tower",
        budget_cents=92000000,
    )
    cancelled = make(
        engine,
        "construction_logistics_plan",
        code="CLP-R2",
        site_name="Nile crossing bridge",
        project_type="bridge",
        budget_cents=54000000,
    )
    engine.transition(ACTOR, "construction_logistics_plan", cancelled["id"], "cancelled")
    make(
        engine,
        "tower_crane_delivery",
        construction_logistics_plan=plan["id"],
        code="TCD-R1",
        crane_model="flat-top tower crane 280",
        haulage_cents=11800000,
    )
    steel = make(
        engine,
        "structural_steel_delivery",
        construction_logistics_plan=plan["id"],
        reference="SSD-R1",
        tonnes=2850,
        coating="fireproofed",
        freight_cents=17350000,
    )
    for state in ("fabricated", "shipped", "delivered", "erected"):
        engine.transition(ACTOR, "structural_steel_delivery", steel["id"], state)
    make(
        engine,
        "ready_mix_delivery",
        construction_logistics_plan=plan["id"],
        code="RMD-R1",
        volume_cbm=640,
        concrete_cents=5120000,
    )
    assert REGISTRY["construction-logistics-pipeline"](engine, ACTOR) == {
        "plans_by_state": {"drafted": 1, "cancelled": 1},
        "crane_deliveries_by_state": {"planned": 1},
        "ready_mix_by_state": {"scheduled": 1},
    }
    assert REGISTRY["construction-budget-by-project-type"](engine, ACTOR) == {
        "budget_cents_by_project_type": {"tower": 92000000},
        "budget": 146000000,
        "budget_known": 2,
    }
    assert REGISTRY["construction-delivery-costs"](engine, ACTOR) == {
        "erected_steel_totals": {"freight_cents": 17350000, "tonnes": 2850},
        "crane_haulage_cents_by_state": {"planned": 11800000},
    }
