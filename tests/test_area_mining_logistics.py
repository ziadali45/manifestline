"""Outcome tests for the mining_logistics catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_mining_logistics import REGISTRY


def test_mining_freight_programme_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mining_freight_programme",
        "completed>active",
        code="MFP-1",
        mine_name="Eastern Desert gold mine",
        commodity="gold",
        annual_tonnes=420000,
        contract_cents=385000000,
        starts_on="2027-01-15",
        ends_on="2029-12-31",
    )


def test_ore_export_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "ore_export_shipment",
        "sailed>stockpiled",
        reference="ORE-100",
        load_port="Safaga",
        discharge_port="Rotterdam",
        tonnes=55000,
        moisture_bp=840,
        freight_cents=198000000,
        load_on="2027-04-12",
    )


def test_concentrate_lot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "concentrate_lot",
        "shipped>assayed",
        code="CL-44",
        grade_bp=2850,
        moisture_bp=900,
        weight_grams=24000000000,
        value_cents=264000000,
        sampled_on="2027-04-02",
    )


def test_mining_equipment_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mining_equipment_delivery",
        "delivered>packed",
        code="MED-12",
        equipment_name="large wheel loader",
        unit_count=3,
        weight_grams=580000000,
        freight_cents=14600000,
        eta_on="2027-05-19",
    )


def test_reagent_supply_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "reagent_supply_delivery",
        "delivered>approved",
        code="RSD-8",
        reagent_name="sodium cyanide briquettes",
        drum_count=720,
        hazmat_class="UN1689 class 6.1",
        freight_cents=6350000,
        deliver_on="2027-04-25",
    )


def test_mine_fuel_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mine_fuel_delivery",
        "reconciled>loaded",
        reference="MFD-63",
        fuel_type="diesel",
        litres=180000,
        tanker_count=6,
        cost_cents=16200000,
        deliver_on="2027-04-08",
    )


def test_assay_sample_consignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "assay_sample_consignment",
        "reported>dispatched",
        code="ASC-27",
        sample_count=480,
        lab_name="Alexandria assay laboratory",
        weight_grams=960000,
        courier_cents=285000,
        dispatched_on="2027-04-05",
    )


def test_camp_supply_delivery_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "camp_supply_delivery",
        "delivered>packed",
        code="CSD-15",
        ration_days=30,
        headcount=850,
        pallet_count=64,
        freight_cents=4970000,
        deliver_on="2027-04-18",
    )


def test_mining_logistics_reports_exact(engine: Engine) -> None:
    programme = make(
        engine,
        "mining_freight_programme",
        code="MFP-R1",
        mine_name="Eastern Desert gold mine",
        commodity="gold",
        contract_cents=385000000,
    )
    terminated = make(
        engine,
        "mining_freight_programme",
        code="MFP-R2",
        mine_name="Sinai copper prospect",
        commodity="copper",
        contract_cents=120000000,
    )
    engine.transition(ACTOR, "mining_freight_programme", terminated["id"], "terminated")
    make(
        engine,
        "ore_export_shipment",
        mining_freight_programme=programme["id"],
        reference="ORE-R1",
        load_port="Safaga",
        tonnes=55000,
        freight_cents=198000000,
    )
    lot = make(
        engine,
        "concentrate_lot",
        mining_freight_programme=programme["id"],
        code="CL-R1",
        grade_bp=2850,
        weight_grams=24000000000,
        value_cents=264000000,
    )
    for state in ("assayed", "blended", "shipped"):
        engine.transition(ACTOR, "concentrate_lot", lot["id"], state)
    assert REGISTRY["mining-logistics-pipeline"](engine, ACTOR) == {
        "programmes_by_state": {"drafted": 1, "terminated": 1},
        "ore_shipments_by_state": {"planned": 1},
        "concentrate_lots_by_state": {"shipped": 1},
    }
    assert REGISTRY["mining-freight-by-commodity"](engine, ACTOR) == {
        "contract_cents_by_commodity": {"gold": 385000000},
        "contract": 505000000,
        "contract_known": 2,
    }
    assert REGISTRY["mining-cargo-values"](engine, ACTOR) == {
        "shipped_concentrate_totals": {"value_cents": 264000000, "weight_grams": 24000000000},
        "ore_freight_cents_by_state": {"planned": 198000000},
    }
