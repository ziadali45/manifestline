"""Outcome tests for the cork_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cork_logistics import (
    cork_logistics_bark_harvest_lot_costs,
    cork_logistics_by_cork_kind,
    cork_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "cork_consignment",
        "delivered>baled",
        {
            "reference": "CRK-608",
            "cork_kind": "natural_stopper",
            "grade_kind": "premium",
            "bale_count": 380,
            "freight_cents": 1190000,
            "ship_on": "2028-08-23",
        },
    ),
    (
        "cork_bark_harvest_lot",
        "graded>stacked",
        {
            "code": "CBH-15",
            "forest_name": "Montado cork forest",
            "plank_count": 5200,
            "bark_grams": 156000000,
            "lot_cents": 338000,
            "stripped_on": "2028-07-18",
        },
    ),
    (
        "cork_boiling_treatment",
        "flattened>boiling",
        {
            "code": "CBT-24",
            "vat_name": "Cork boiling vat hall",
            "plank_count": 5200,
            "boiled_grams": 148000000,
            "treatment_cents": 127000,
            "treated_on": "2028-07-25",
        },
    ),
    (
        "cork_tca_screening_certificate",
        "retested>tested",
        {
            "code": "CTC-33",
            "contamination_bp": 18,
            "moisture_bp": 620,
            "sample_count": 40,
            "screening_cents": 81000,
            "tested_on": "2028-08-01",
        },
    ),
    (
        "cork_stopper_punching_run",
        "packed>punching",
        {
            "code": "CSP-42",
            "stopper_format": "natural",
            "stopper_count": 250000,
            "punched_grams": 12500000,
            "punching_cents": 198000,
            "punched_on": "2028-08-08",
        },
    ),
    (
        "cork_forest_certification_declaration",
        "verified>declared",
        {
            "code": "CFC-51",
            "scheme_kind": "fsc",
            "forest_count": 9,
            "declaration_cents": 39000,
            "declared_on": "2028-08-05",
        },
    ),
    (
        "cork_warehouse_receipt",
        "released>received",
        {
            "code": "CRW-60",
            "warehouse_name": "Cork bale warehouse",
            "bale_count": 380,
            "stored_weight_grams": 68400000,
            "storage_cents": 84000,
            "received_on": "2028-08-15",
        },
    ),
    (
        "cork_bale_pressing_order",
        "despatched>pressed",
        {
            "code": "CBP-69",
            "bale_count": 380,
            "pressed_grams": 68400000,
            "pressing_cents": 96000,
            "ordered_on": "2028-08-18",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cork_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cork_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cork_consignment",
        {
            "reference": "CRK-608-R1",
            "cork_kind": "natural_stopper",
            "grade_kind": "premium",
            "freight_cents": 1190000,
        },
        {
            "reference": "CRK-608-R2",
            "cork_kind": "agglomerated",
            "grade_kind": "premium",
            "freight_cents": 760000,
        },
    )
    child = seed(
        "cork_bark_harvest_lot",
        cork_consignment=pid,
        code="CBH-15-R1",
        forest_name="Montado cork forest",
        plank_count=5200,
        bark_grams=156000000,
        lot_cents=338000,
    )
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "stacked")
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "dried")
    engine.transition(ACTOR, "cork_bark_harvest_lot", child["id"], "graded")
    seed(
        "cork_tca_screening_certificate",
        cork_consignment=pid,
        code="CTC-33-R1",
        screening_cents=81000,
    )
    assert cork_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "cork_bark_harvest_lot_by_forest_name": {"Montado cork forest": 1},
        "cork_tca_screening_certificate_by_state": {"sampled": 1},
    }
    assert cork_logistics_by_cork_kind(engine, ACTOR) == {
        "freight_cents_by_cork_kind": {"natural_stopper": 1190000},
        "freight_total_cents": 1950000,
        "freight_known": 2,
    }
    assert cork_logistics_bark_harvest_lot_costs(engine, ACTOR) == {
        "graded_cork_bark_harvest_lot_totals": {
            "lot_cents": 338000,
            "plank_count": 5200,
        },
        "screening_cents_by_state": {"sampled": 81000},
    }
