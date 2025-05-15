"""Outcome tests for the wheat_export_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wheat_export_logistics import (
    wheat_export_logistics_by_wheat_kind,
    wheat_export_logistics_lot_costs,
    wheat_export_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "wheat_export_shipment",
        "delivered>received",
        {
            "reference": "WHE-534",
            "wheat_kind": "hard_red_winter",
            "grade_class": "grade_two",
            "wagon_count": 480,
            "freight_cents": 1495000,
            "ship_on": "2029-04-09",
        },
    ),
    (
        "wheat_elevator_lot",
        "shipped>cleaned",
        {
            "code": "WHEL-17",
            "elevator_name": "Gulf coast elevator",
            "wagon_count": 160,
            "lot_weight_grams": 14400000000,
            "handling_cents": 298000,
            "received_on": "2029-04-02",
        },
    ),
    (
        "wheat_quality_certificate",
        "passed>tested",
        {
            "code": "WHQC-26",
            "protein_bp": 1180,
            "moisture_bp": 1240,
            "dockage_bp": 85,
            "sample_count": 28,
            "test_cents": 71000,
            "tested_on": "2029-04-03",
        },
    ),
    (
        "wheat_silo_receipt",
        "released>received",
        {
            "code": "WHSR-35",
            "silo_name": "Export terminal silo",
            "wagon_count": 480,
            "stored_grams": 43200000000,
            "storage_cents": 231000,
            "received_on": "2029-04-05",
        },
    ),
    (
        "wheat_phytosanitary_certificate",
        "certified>inspected",
        {
            "code": "WHPC-44",
            "treatment_kind": "fumigated",
            "hold_count": 6,
            "certificate_cents": 44000,
            "issued_on": "2029-04-04",
        },
    ),
    (
        "wheat_fumigation_treatment",
        "cleared>fumigating",
        {
            "code": "WHFT-53",
            "fumigant_kind": "phosphine",
            "silo_count": 12,
            "treatment_cents": 98000,
            "treated_on": "2029-04-06",
        },
    ),
    (
        "wheat_barge_loading_order",
        "completed>loading",
        {
            "code": "WHBO-62",
            "loader_name": "River barge loader",
            "hold_count": 4,
            "loaded_grams": 7200000000,
            "loading_cents": 164000,
            "ordered_on": "2029-04-07",
        },
    ),
    (
        "wheat_export_licence_declaration",
        "approved>submitted",
        {
            "code": "WHLD-71",
            "quota_kind": "tariff_rate",
            "wagon_count": 480,
            "licence_cents": 39000,
            "declared_on": "2029-04-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_wheat_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wheat_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wheat_export_shipment",
        {
            "reference": "WHE-534-R1",
            "wheat_kind": "hard_red_winter",
            "grade_class": "grade_two",
            "freight_cents": 1495000,
        },
        {
            "reference": "WHE-534-R2",
            "wheat_kind": "soft_red_winter",
            "grade_class": "grade_two",
            "freight_cents": 1032500,
        },
    )
    child = seed(
        "wheat_elevator_lot",
        wheat_export_shipment=pid,
        code="WHEL-17-R1",
        elevator_name="Gulf coast elevator",
        wagon_count=160,
        handling_cents=298000,
    )
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "cleaned")
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "stored")
    engine.transition(ACTOR, "wheat_elevator_lot", child["id"], "shipped")
    seed(
        "wheat_quality_certificate",
        wheat_export_shipment=pid,
        code="WHQC-26-R1",
        test_cents=71000,
    )
    assert wheat_export_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "nominated": 1,
            "cancelled": 1,
        },
        "lots_by_elevator_name": {
            "Gulf coast elevator": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert wheat_export_logistics_by_wheat_kind(engine, ACTOR) == {
        "by_wheat_kind": {
            "hard_red_winter": 1495000,
        },
        "freight_total_cents": 2527500,
        "freight_known": 2,
    }
    assert wheat_export_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "handling_cents": 298000,
            "wagon_count": 160,
        },
        "assay_cents_by_state": {
            "sampled": 71000,
        },
    }
