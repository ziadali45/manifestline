"""Outcome tests for the gypsum_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_gypsum_logistics import (
    gypsum_logistics_by_gypsum_kind,
    gypsum_logistics_pipeline,
    gypsum_logistics_quarry_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "gypsum_consignment",
        "delivered>crushed",
        {
            "reference": "GYP-358",
            "gypsum_kind": "mined_gypsum",
            "end_use_kind": "plasterboard",
            "wagon_count": 84,
            "freight_cents": 1640000,
            "ship_on": "2029-05-09",
        },
    ),
    (
        "gypsum_quarry_lot",
        "loaded>crushed",
        {
            "code": "GQL-16",
            "quarry_name": "Whitecliff gypsum quarry",
            "wagon_count": 42,
            "lot_weight_grams": 3360000000,
            "lot_cents": 296000,
            "blasted_on": "2029-05-02",
        },
    ),
    (
        "gypsum_purity_assay",
        "passed>tested",
        {
            "code": "GPA-27",
            "calcium_sulfate_bp": 9210,
            "free_moisture_bp": 145,
            "sample_count": 20,
            "assay_cents": 43800,
            "tested_on": "2029-05-03",
        },
    ),
    (
        "gypsum_calcining_run",
        "milled>calcining",
        {
            "code": "GCR-38",
            "feed_grams": 1800000000,
            "stucco_grams": 1510000000,
            "calcining_cents": 357000,
            "run_on": "2029-05-06",
        },
    ),
    (
        "gypsum_board_plant_delivery",
        "delivered>loaded",
        {
            "code": "GBPD-49",
            "plant_name": "Meridian board plant",
            "truck_count": 58,
            "delivery_grams": 1740000000,
            "delivery_cents": 189000,
            "delivered_on": "2029-05-10",
        },
    ),
    (
        "gypsum_radioactivity_declaration",
        "cleared>surveyed",
        {
            "code": "GRD-50",
            "source_kind": "mined",
            "survey_count": 14,
            "activity_bp": 18,
            "declaration_cents": 51700,
            "declared_on": "2029-05-01",
        },
    ),
    (
        "gypsum_stockpile_receipt",
        "wet>received",
        {
            "code": "GSR-61",
            "stockyard_name": "Quarryhead stockyard",
            "pile_count": 6,
            "stored_weight_grams": 3360000000,
            "storage_cents": 97000,
            "received_on": "2029-05-07",
        },
    ),
    (
        "gypsum_dust_control_record",
        "completed>spraying",
        {
            "code": "GDCR-72",
            "suppressant_kind": "polymer_crust",
            "spray_count": 23,
            "dust_bp": 64,
            "control_cents": 68400,
            "recorded_on": "2029-05-08",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_gypsum_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_gypsum_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "gypsum_consignment",
        {
            "reference": "GYP-358-R1",
            "gypsum_kind": "mined_gypsum",
            "end_use_kind": "plasterboard",
            "freight_cents": 1640000,
        },
        {
            "reference": "GYP-358-R2",
            "gypsum_kind": "fgd_gypsum",
            "end_use_kind": "plasterboard",
            "freight_cents": 1215000,
        },
    )
    child = seed(
        "gypsum_quarry_lot",
        gypsum_consignment=pid,
        code="GQL-16-R1",
        quarry_name="Whitecliff gypsum quarry",
        wagon_count=42,
        lot_cents=296000,
    )
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "crushed")
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "screened")
    engine.transition(ACTOR, "gypsum_quarry_lot", child["id"], "loaded")
    seed(
        "gypsum_purity_assay",
        gypsum_consignment=pid,
        code="GPA-27-R1",
        assay_cents=43800,
    )
    assert gypsum_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "quarry_lot_by_quarry_name": {"Whitecliff gypsum quarry": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert gypsum_logistics_by_gypsum_kind(engine, ACTOR) == {
        "freight_cents_by_gypsum_kind": {"mined_gypsum": 1640000},
        "freight_total_cents": 2855000,
        "freight_known": 2,
    }
    assert gypsum_logistics_quarry_lot_costs(engine, ACTOR) == {
        "loaded_quarry_lot_totals": {
            "lot_cents": 296000,
            "wagon_count": 42,
        },
        "assay_cents_by_state": {"sampled": 43800},
    }
