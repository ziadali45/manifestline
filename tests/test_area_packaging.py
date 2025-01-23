"""Outcome tests for the packaging catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_packaging import crating_pipeline, pack_quality, packaging_material_stock

BEHAVIOUR_CASES = (
    (
        "packing_spec",
        "in_use>approved",
        {
            "code": "SPEC-PUMP-40",
            "product": "Centrifugal pump, 40 kW",
            "material": "plywood",
            "max_gross_grams": 1250000,
            "length_mm": 1800,
            "width_mm": 900,
            "height_mm": 1100,
            "unit_cost_cents": 42000,
        },
    ),
    (
        "crating_order",
        "in_production>quoted",
        {
            "reference": "CRT-314",
            "crate_count": 6,
            "timber_mm": 25,
            "quoted_cents": 252000,
            "needed_on": "2027-02-11",
            "crate_style": "closed",
        },
    ),
    (
        "timber_treatment",
        "certified>treated",
        {
            "reference": "TT-902",
            "method": "heat",
            "treated_on": "2027-02-06",
            "core_temp_c": 56,
            "stamp_code": "EG-HT-118",
            "pieces_count": 144,
            "cost_cents": 36000,
        },
    ),
    (
        "packing_photo",
        "accepted>reviewed",
        {
            "reference": "PHO-5510",
            "stage": "sealed",
            "file_name": "crt314-sealed-03.jpg",
            "captured_on": "2027-02-09",
            "size_bytes": 2840000,
        },
    ),
    (
        "carton_label",
        "applied>printed",
        {
            "code": "LBL-PUMP-40-H",
            "label_kind": "handling",
            "copies": 24,
            "printed_on": "2027-02-08",
            "print_cost_cents": 1200,
        },
    ),
    (
        "pallet_build",
        "built>building",
        {
            "reference": "PAL-778",
            "pallet_type": "eur",
            "carton_count": 48,
            "gross_grams": 720000,
            "height_mm": 1450,
            "wrap_layers": 3,
        },
    ),
    (
        "packaging_material",
        "reordered>low_stock",
        {
            "code": "MAT-PLY-18",
            "material_name": "Plywood sheet 18 mm, ISPM-15 exempt",
            "unit": "sheet",
            "stock_count": 210,
            "reorder_level": 60,
            "unit_cost_cents": 3900,
        },
    ),
    (
        "pack_inspection",
        "passed>inspected",
        {
            "reference": "PIN-207",
            "inspected_on": "2027-02-10",
            "inspector": "R. Farouk",
            "defects_count": 1,
            "drop_test_mm": 600,
            "result_note": "One corner batten re-nailed",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_packaging_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_crating_pipeline_report(engine: Engine, seed) -> None:
    seed("crating_order", crate_count=6, quoted_cents=252_000)
    quoted = seed("crating_order", crate_count=2, quoted_cents=90_000)
    engine.transition(ACTOR, "crating_order", quoted["id"], "quoted")
    assert crating_pipeline(engine, ACTOR) == {
        "orders_by_state": {"requested": 1, "quoted": 1},
        "quoted_by_state_cents": {"requested": 252_000, "quoted": 90_000},
        "crates": {"crate_count": 8},
    }


def test_packaging_material_stock_report(engine: Engine, seed) -> None:
    seed("packaging_material", unit="sheet", stock_count=210)
    low = seed("packaging_material", unit="roll", stock_count=35)
    engine.transition(ACTOR, "packaging_material", low["id"], "low_stock")
    seed("packing_spec", material="plywood")
    assert packaging_material_stock(engine, ACTOR) == {
        "materials_by_state": {"in_stock": 1, "low_stock": 1},
        "stock_by_unit": {"sheet": 210, "roll": 35},
        "specs_by_material": {"plywood": 1},
    }


def test_pack_quality_report(engine: Engine, seed) -> None:
    order = seed("crating_order")
    seed("pack_inspection", crating_order=order["id"], defects_count=1)
    failed = seed("pack_inspection", crating_order=order["id"], defects_count=4)
    for target in ("inspected", "failed"):
        engine.transition(ACTOR, "pack_inspection", failed["id"], target)
    seed("packing_photo", crating_order=order["id"], stage="sealed")
    assert pack_quality(engine, ACTOR) == {
        "inspections_by_state": {"scheduled": 1, "failed": 1},
        "defects": {"defects_count": 5},
        "photos_by_stage": {"sealed": 1},
    }
