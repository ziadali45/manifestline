"""Outcome tests for the steel_products catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_steel_products import REGISTRY


def test_steel_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_shipment",
        "delivered>loaded",
        reference="ST-400",
        product_form="coil",
        grade_name="S355JR",
        weight_grams=2400000000,
        freight_cents=7200000,
        load_on="2027-07-01",
    )


def test_steel_coil_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_coil",
        "delivered>stored",
        code="COIL-8801",
        width_mm=1500,
        thickness_mm=6,
        weight_grams=18500000,
        value_cents=1420000,
        received_on="2027-06-28",
    )


def test_mill_certificate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "mill_certificate",
        "verified>issued",
        reference="MC-61",
        mill_name="Delta Steelworks",
        heat_number="H-99213",
        tensile_mpa=510,
        handling_cents=12000,
        issued_on="2027-06-27",
    )


def test_steel_bundle_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_bundle",
        "delivered>weighed",
        code="BND-22",
        piece_count=48,
        length_mm=12000,
        weight_grams=9600000,
        packing_cents=85000,
    )


def test_rust_damage_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rust_damage_claim",
        "settled>surveyed",
        reference="RDC-7",
        affected_coils=5,
        corrosion_bp=1800,
        claim_cents=640000,
        reported_on="2027-07-06",
    )


def test_steel_storage_lot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_storage_lot",
        "released>stored",
        code="SSL-15",
        warehouse_name="Harbour shed 4",
        bay_count=30,
        storage_cents=275000,
        stored_on="2027-06-29",
    )


def test_steel_quality_test_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_quality_test",
        "passed>testing",
        code="SQT-10",
        test_type="ultrasonic",
        sample_count=12,
        fee_cents=46000,
        tested_on="2027-06-30",
    )


def test_steel_cutting_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "steel_cutting_order",
        "completed>cutting",
        reference="SCO-33",
        target_width_mm=750,
        pieces_produced=2,
        scrap_grams=180000,
        cutting_cents=39000,
        requested_on="2027-07-02",
    )


def test_steel_products_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine,
        "steel_shipment",
        reference="ST-R1",
        product_form="coil",
        grade_name="S355JR",
        weight_grams=2400000000,
        freight_cents=7200000,
    )
    cancelled = make(
        engine,
        "steel_shipment",
        reference="ST-R2",
        product_form="rebar",
        grade_name="B500B",
        weight_grams=900000000,
        freight_cents=1500000,
    )
    engine.transition(ACTOR, "steel_shipment", cancelled["id"], "cancelled")
    make(engine, "steel_coil", steel_shipment=shipment["id"], code="COIL-R1")
    claim = make(
        engine,
        "rust_damage_claim",
        steel_shipment=shipment["id"],
        reference="RDC-R1",
        affected_coils=5,
        claim_cents=640000,
    )
    for state in ("surveyed", "claimed", "settled"):
        engine.transition(ACTOR, "rust_damage_claim", claim["id"], state)
    make(
        engine,
        "steel_storage_lot",
        steel_shipment=shipment["id"],
        code="SSL-R1",
        warehouse_name="Harbour shed 4",
        storage_cents=275000,
    )
    assert REGISTRY["steel-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "coils_by_state": {"received": 1},
        "claims_by_state": {"settled": 1},
    }
    assert REGISTRY["steel-freight-by-product-form"](engine, ACTOR) == {
        "freight_cents_by_product_form": {"coil": 7200000},
        "freight": 8700000,
        "freight_known": 2,
    }
    assert REGISTRY["steel-claim-costs"](engine, ACTOR) == {
        "settled_claim_totals": {"claim_cents": 640000, "affected_coils": 5},
        "storage_cents_by_warehouse": {"Harbour shed 4": 275000},
    }
