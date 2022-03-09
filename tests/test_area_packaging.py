"""Outcome tests for the packaging catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_packaging import (
    crating_pipeline,
    pack_quality,
    packaging_material_stock,
)


def test_packing_spec_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "packing_spec",
        code="SPEC-PUMP-40",
        product="Centrifugal pump, 40 kW",
        material="plywood",
        max_gross_grams=1250000,
        length_mm=1800,
        width_mm=900,
        height_mm=1100,
        unit_cost_cents=42000,
    )
    assert row["state"] == "draft"
    assert row["code"] == "SPEC-PUMP-40"
    assert row["product"] == "Centrifugal pump, 40 kW"
    assert row["material"] == "plywood"
    assert row["max_gross_grams"] == 1250000
    assert row["length_mm"] == 1800
    assert row["width_mm"] == 900
    assert row["height_mm"] == 1100
    assert row["unit_cost_cents"] == 42000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "packing_spec", row["id"], "in_use")
    moved = engine.transition(ACTOR, "packing_spec", row["id"], "approved")
    assert moved["state"] == "approved"
    with pytest.raises(DomainError):
        make(
            engine,
            "packing_spec",
            code="SPEC-PUMP-40",
            product="Centrifugal pump, 40 kW",
            material="plywood",
            max_gross_grams=1250000,
            length_mm=1800,
            width_mm=900,
            height_mm=1100,
            unit_cost_cents=42000,
        )


def test_crating_order_behaviour(engine: Engine) -> None:
    packing_spec = make(engine, "packing_spec")
    row = make(
        engine,
        "crating_order",
        reference="CRT-314",
        packing_spec=packing_spec["id"],
        crate_count=6,
        timber_mm=25,
        quoted_cents=252000,
        needed_on="2027-02-11",
        crate_style="closed",
    )
    assert row["state"] == "requested"
    assert row["reference"] == "CRT-314"
    assert row["packing_spec"] == packing_spec["id"]
    assert row["crate_count"] == 6
    assert row["timber_mm"] == 25
    assert row["quoted_cents"] == 252000
    assert row["needed_on"] == "2027-02-11"
    assert row["crate_style"] == "closed"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "crating_order", row["id"], "in_production")
    moved = engine.transition(ACTOR, "crating_order", row["id"], "quoted")
    assert moved["state"] == "quoted"
    with pytest.raises(DomainError):
        make(
            engine,
            "crating_order",
            reference="CRT-314",
            packing_spec=packing_spec["id"],
            crate_count=6,
            timber_mm=25,
            quoted_cents=252000,
            needed_on="2027-02-11",
            crate_style="closed",
        )


def test_timber_treatment_behaviour(engine: Engine) -> None:
    crating_order = make(engine, "crating_order")
    row = make(
        engine,
        "timber_treatment",
        reference="TT-902",
        crating_order=crating_order["id"],
        method="heat",
        treated_on="2027-02-06",
        core_temp_c=56,
        stamp_code="EG-HT-118",
        pieces_count=144,
        cost_cents=36000,
    )
    assert row["state"] == "booked"
    assert row["reference"] == "TT-902"
    assert row["crating_order"] == crating_order["id"]
    assert row["method"] == "heat"
    assert row["treated_on"] == "2027-02-06"
    assert row["core_temp_c"] == 56
    assert row["stamp_code"] == "EG-HT-118"
    assert row["pieces_count"] == 144
    assert row["cost_cents"] == 36000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "timber_treatment", row["id"], "certified")
    moved = engine.transition(ACTOR, "timber_treatment", row["id"], "treated")
    assert moved["state"] == "treated"
    with pytest.raises(DomainError):
        make(
            engine,
            "timber_treatment",
            reference="TT-902",
            crating_order=crating_order["id"],
            method="heat",
            treated_on="2027-02-06",
            core_temp_c=56,
            stamp_code="EG-HT-118",
            pieces_count=144,
            cost_cents=36000,
        )


def test_packing_photo_behaviour(engine: Engine) -> None:
    crating_order = make(engine, "crating_order")
    row = make(
        engine,
        "packing_photo",
        reference="PHO-5510",
        crating_order=crating_order["id"],
        stage="sealed",
        file_name="crt314-sealed-03.jpg",
        captured_on="2027-02-09",
        size_bytes=2840000,
    )
    assert row["state"] == "captured"
    assert row["reference"] == "PHO-5510"
    assert row["crating_order"] == crating_order["id"]
    assert row["stage"] == "sealed"
    assert row["file_name"] == "crt314-sealed-03.jpg"
    assert row["captured_on"] == "2027-02-09"
    assert row["size_bytes"] == 2840000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "packing_photo", row["id"], "accepted")
    moved = engine.transition(ACTOR, "packing_photo", row["id"], "reviewed")
    assert moved["state"] == "reviewed"
    with pytest.raises(DomainError):
        make(
            engine,
            "packing_photo",
            reference="PHO-5510",
            crating_order=crating_order["id"],
            stage="sealed",
            file_name="crt314-sealed-03.jpg",
            captured_on="2027-02-09",
            size_bytes=2840000,
        )


def test_carton_label_behaviour(engine: Engine) -> None:
    packing_spec = make(engine, "packing_spec")
    row = make(
        engine,
        "carton_label",
        code="LBL-PUMP-40-H",
        packing_spec=packing_spec["id"],
        label_kind="handling",
        copies=24,
        printed_on="2027-02-08",
        print_cost_cents=1200,
    )
    assert row["state"] == "designed"
    assert row["code"] == "LBL-PUMP-40-H"
    assert row["packing_spec"] == packing_spec["id"]
    assert row["label_kind"] == "handling"
    assert row["copies"] == 24
    assert row["printed_on"] == "2027-02-08"
    assert row["print_cost_cents"] == 1200
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "carton_label", row["id"], "applied")
    moved = engine.transition(ACTOR, "carton_label", row["id"], "printed")
    assert moved["state"] == "printed"
    with pytest.raises(DomainError):
        make(
            engine,
            "carton_label",
            code="LBL-PUMP-40-H",
            packing_spec=packing_spec["id"],
            label_kind="handling",
            copies=24,
            printed_on="2027-02-08",
            print_cost_cents=1200,
        )


def test_pallet_build_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "pallet_build",
        reference="PAL-778",
        pallet_type="eur",
        carton_count=48,
        gross_grams=720000,
        height_mm=1450,
        wrap_layers=3,
    )
    assert row["state"] == "planned"
    assert row["reference"] == "PAL-778"
    assert row["pallet_type"] == "eur"
    assert row["carton_count"] == 48
    assert row["gross_grams"] == 720000
    assert row["height_mm"] == 1450
    assert row["wrap_layers"] == 3
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "pallet_build", row["id"], "built")
    moved = engine.transition(ACTOR, "pallet_build", row["id"], "building")
    assert moved["state"] == "building"
    with pytest.raises(DomainError):
        make(
            engine,
            "pallet_build",
            reference="PAL-778",
            pallet_type="eur",
            carton_count=48,
            gross_grams=720000,
            height_mm=1450,
            wrap_layers=3,
        )


def test_packaging_material_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "packaging_material",
        code="MAT-PLY-18",
        material_name="Plywood sheet 18 mm, ISPM-15 exempt",
        unit="sheet",
        stock_count=210,
        reorder_level=60,
        unit_cost_cents=3900,
    )
    assert row["state"] == "in_stock"
    assert row["code"] == "MAT-PLY-18"
    assert row["material_name"] == "Plywood sheet 18 mm, ISPM-15 exempt"
    assert row["unit"] == "sheet"
    assert row["stock_count"] == 210
    assert row["reorder_level"] == 60
    assert row["unit_cost_cents"] == 3900
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "packaging_material", row["id"], "reordered")
    moved = engine.transition(ACTOR, "packaging_material", row["id"], "low_stock")
    assert moved["state"] == "low_stock"
    with pytest.raises(DomainError):
        make(
            engine,
            "packaging_material",
            code="MAT-PLY-18",
            material_name="Plywood sheet 18 mm, ISPM-15 exempt",
            unit="sheet",
            stock_count=210,
            reorder_level=60,
            unit_cost_cents=3900,
        )


def test_pack_inspection_behaviour(engine: Engine) -> None:
    crating_order = make(engine, "crating_order")
    row = make(
        engine,
        "pack_inspection",
        reference="PIN-207",
        crating_order=crating_order["id"],
        inspected_on="2027-02-10",
        inspector="R. Farouk",
        defects_count=1,
        drop_test_mm=600,
        result_note="One corner batten re-nailed",
    )
    assert row["state"] == "scheduled"
    assert row["reference"] == "PIN-207"
    assert row["crating_order"] == crating_order["id"]
    assert row["inspected_on"] == "2027-02-10"
    assert row["inspector"] == "R. Farouk"
    assert row["defects_count"] == 1
    assert row["drop_test_mm"] == 600
    assert row["result_note"] == "One corner batten re-nailed"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "pack_inspection", row["id"], "passed")
    moved = engine.transition(ACTOR, "pack_inspection", row["id"], "inspected")
    assert moved["state"] == "inspected"
    with pytest.raises(DomainError):
        make(
            engine,
            "pack_inspection",
            reference="PIN-207",
            crating_order=crating_order["id"],
            inspected_on="2027-02-10",
            inspector="R. Farouk",
            defects_count=1,
            drop_test_mm=600,
            result_note="One corner batten re-nailed",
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
