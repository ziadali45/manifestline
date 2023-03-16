"""Lane analytics: exact aggregates over seeded practice rows."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import analytics_lanes
from manifestline.engine import Engine


def test_pharma_lane_health(engine: Engine, seed) -> None:
    seed(
        "pharma_shipment",
        reference="PH-1",
        product_name="insulin",
        batch_number="B-1",
        storage_class="chilled",
    )
    held = seed(
        "pharma_shipment",
        reference="PH-2",
        product_name="plasma",
        batch_number="B-2",
        storage_class="frozen",
    )
    for state in ("qualified", "in_transit", "quarantined"):
        engine.transition(ACTOR, "pharma_shipment", held["id"], state)
    seed("excursion_assessment", pharma_shipment=held["id"], reference="EX-1", excursion_minutes=90)
    health = analytics_lanes.pharma_lane_health(engine, ACTOR)
    assert health["shipments_by_storage_class"] == {"chilled": 1, "frozen": 1}
    assert health["quarantined"] == 1
    assert health["quarantine_rate_bp"] == 5000
    assert health["open_excursions"] == {"raised": 1}


def test_tank_fleet_health(engine: Engine, seed) -> None:
    unit = seed("tank_unit", code="TU-1", capacity_litres=26000, lining="rubber")
    repair = seed(
        "tank_repair_order",
        tank_unit=unit["id"],
        reference="TRO-9",
        defect="gasket",
        labour_minutes=60,
        repair_cents=9000,
    )
    for state in ("quoted", "approved", "in_repair", "completed"):
        engine.transition(ACTOR, "tank_repair_order", repair["id"], state)
    test = seed("tank_periodic_test", tank_unit=unit["id"], code="TPT-9", test_type="visual")
    engine.transition(ACTOR, "tank_periodic_test", test["id"], "testing")
    engine.transition(ACTOR, "tank_periodic_test", test["id"], "passed")
    health = analytics_lanes.tank_fleet_health(engine, ACTOR)
    assert health["units_by_lining"] == {"rubber": 1}
    assert health["completed_repair_cents"] == 9000
    assert health["completed_labour_minutes"] == 60
    assert health["test_pass_rate_bp"] == 10000


def test_bonded_duty_exposure(engine: Engine, seed) -> None:
    warehouse = seed("bonded_warehouse", code="BW-9", name="South bond")
    lot = seed(
        "bonded_stock_lot",
        bonded_warehouse=warehouse["id"],
        reference="BSL-9",
        commodity="wine",
        quantity=40,
        duty_suspended_cents=320000,
    )
    engine.transition(ACTOR, "bonded_stock_lot", lot["id"], "in_bond")
    release = seed(
        "bonded_release_order",
        bonded_stock_lot=lot["id"],
        reference="BRO-9",
        release_quantity=10,
        duty_paid_cents=80000,
    )
    engine.transition(ACTOR, "bonded_release_order", release["id"], "approved")
    engine.transition(ACTOR, "bonded_release_order", release["id"], "released")
    exposure = analytics_lanes.bonded_duty_exposure(engine, ACTOR)
    assert exposure["suspended_duty_cents"] == 320000
    assert exposure["quantity_in_bond"] == 40
    assert exposure["duty_paid_cents"] == 80000
    assert exposure["released_quantity"] == 10


def test_feeder_network_load(engine: Engine, seed) -> None:
    service = seed(
        "feeder_service",
        code="FS-1",
        name="East loop",
        rotation="SIN-PKG",
        frequency="twice_weekly",
    )
    voyage = seed(
        "feeder_voyage",
        feeder_service=service["id"],
        reference="FV-9",
        vessel_name="Coral",
        teu_loaded=210,
        teu_discharged=190,
    )
    for state in ("departed", "arrived", "completed"):
        engine.transition(ACTOR, "feeder_voyage", voyage["id"], state)
    load = analytics_lanes.feeder_network_load(engine, ACTOR)
    assert load["services_by_frequency"] == {"twice_weekly": 1}
    assert load["teu_balance"] == 20
    assert load["voyage_completion_bp"] == 10000
