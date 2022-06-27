"""Outcome tests for the packaging catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_packaging import crating_pipeline, pack_quality, packaging_material_stock


def test_packing_spec_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packing_spec",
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
        invalid="in_use",
        valid="approved",
        duplicate=True,
    )


def test_crating_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "crating_order",
        {
            "reference": "CRT-314",
            "crate_count": 6,
            "timber_mm": 25,
            "quoted_cents": 252000,
            "needed_on": "2027-02-11",
            "crate_style": "closed",
        },
        invalid="in_production",
        valid="quoted",
        duplicate=True,
    )


def test_timber_treatment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "timber_treatment",
        {
            "reference": "TT-902",
            "method": "heat",
            "treated_on": "2027-02-06",
            "core_temp_c": 56,
            "stamp_code": "EG-HT-118",
            "pieces_count": 144,
            "cost_cents": 36000,
        },
        invalid="certified",
        valid="treated",
        duplicate=True,
    )


def test_packing_photo_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packing_photo",
        {
            "reference": "PHO-5510",
            "stage": "sealed",
            "file_name": "crt314-sealed-03.jpg",
            "captured_on": "2027-02-09",
            "size_bytes": 2840000,
        },
        invalid="accepted",
        valid="reviewed",
        duplicate=True,
    )


def test_carton_label_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "carton_label",
        {
            "code": "LBL-PUMP-40-H",
            "label_kind": "handling",
            "copies": 24,
            "printed_on": "2027-02-08",
            "print_cost_cents": 1200,
        },
        invalid="applied",
        valid="printed",
        duplicate=True,
    )


def test_pallet_build_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pallet_build",
        {
            "reference": "PAL-778",
            "pallet_type": "eur",
            "carton_count": 48,
            "gross_grams": 720000,
            "height_mm": 1450,
            "wrap_layers": 3,
        },
        invalid="built",
        valid="building",
        duplicate=True,
    )


def test_packaging_material_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "packaging_material",
        {
            "code": "MAT-PLY-18",
            "material_name": "Plywood sheet 18 mm, ISPM-15 exempt",
            "unit": "sheet",
            "stock_count": 210,
            "reorder_level": 60,
            "unit_cost_cents": 3900,
        },
        invalid="reordered",
        valid="low_stock",
        duplicate=True,
    )


def test_pack_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pack_inspection",
        {
            "reference": "PIN-207",
            "inspected_on": "2027-02-10",
            "inspector": "R. Farouk",
            "defects_count": 1,
            "drop_test_mm": 600,
            "result_note": "One corner batten re-nailed",
        },
        invalid="passed",
        valid="inspected",
        duplicate=True,
    )


def test_crating_pipeline_report(engine: Engine) -> None:
    make(engine, "crating_order", crate_count=6, quoted_cents=252_000)
    quoted = make(engine, "crating_order", crate_count=2, quoted_cents=90_000)
    engine.transition(ACTOR, "crating_order", quoted["id"], "quoted")
    assert crating_pipeline(engine, ACTOR) == {
        "orders_by_state": {"requested": 1, "quoted": 1},
        "quoted_by_state_cents": {"requested": 252_000, "quoted": 90_000},
        "crates": {"crate_count": 8},
    }


def test_packaging_material_stock_report(engine: Engine) -> None:
    make(engine, "packaging_material", unit="sheet", stock_count=210)
    low = make(engine, "packaging_material", unit="roll", stock_count=35)
    engine.transition(ACTOR, "packaging_material", low["id"], "low_stock")
    make(engine, "packing_spec", material="plywood")
    assert packaging_material_stock(engine, ACTOR) == {
        "materials_by_state": {"in_stock": 1, "low_stock": 1},
        "stock_by_unit": {"sheet": 210, "roll": 35},
        "specs_by_material": {"plywood": 1},
    }


def test_pack_quality_report(engine: Engine) -> None:
    order = make(engine, "crating_order")
    make(engine, "pack_inspection", crating_order=order["id"], defects_count=1)
    failed = make(engine, "pack_inspection", crating_order=order["id"], defects_count=4)
    for target in ("inspected", "failed"):
        engine.transition(ACTOR, "pack_inspection", failed["id"], target)
    make(engine, "packing_photo", crating_order=order["id"], stage="sealed")
    assert pack_quality(engine, ACTOR) == {
        "inspections_by_state": {"scheduled": 1, "failed": 1},
        "defects": {"defects_count": 5},
        "photos_by_stage": {"sealed": 1},
    }
