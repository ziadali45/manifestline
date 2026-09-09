"""Exact report outcomes for the bulk_cargo commodity areas."""

import pytest

from commodity_rows import BULK_CARGO_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_alumina_logistics import (
    alumina_logistics_by_grade_kind,
    alumina_logistics_pipeline,
    alumina_logistics_refinery_lot_costs,
)
from manifestline.reports_bauxite_logistics import (
    bauxite_logistics_by_ore_kind,
    bauxite_logistics_mine_lot_costs,
    bauxite_logistics_pipeline,
)
from manifestline.reports_bitumen_logistics import (
    bitumen_logistics_by_grade_kind,
    bitumen_logistics_pipeline,
    bitumen_logistics_refinery_lot_costs,
)
from manifestline.reports_ethanol_logistics import (
    ethanol_logistics_by_grade_kind,
    ethanol_logistics_distillery_lot_costs,
    ethanol_logistics_pipeline,
)
from manifestline.reports_sulphur_logistics import (
    sulphur_logistics_by_form_kind,
    sulphur_logistics_pipeline,
    sulphur_logistics_recovery_lot_costs,
)
from manifestline.reports_urea_logistics import (
    urea_logistics_by_grade_kind,
    urea_logistics_pipeline,
    urea_logistics_plant_lot_costs,
)

CASES = [
    (
        (
            bauxite_logistics_pipeline,
            bauxite_logistics_by_ore_kind,
            bauxite_logistics_mine_lot_costs,
        ),
        "bauxite_consignment",
        "boehmitic",
        (
            "bauxite_mine_lot",
            {
                "code": "BXML-17-R1",
                "pit_name": "Laterite bauxite pit",
                "barge_count": 80,
                "ore_grams": 24000000000,
                "ore_cents": 412000,
                "received_on": "2029-07-21",
            },
            ("graded", "accepted"),
        ),
        (
            "bauxite_alumina_assay",
            {
                "code": "BXAA-35-R1",
                "available_alumina_bp": 4800,
                "reactive_silica_bp": 420,
                "sample_count": 44,
                "assay_cents": 67000,
                "assayed_on": "2029-07-29",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            alumina_logistics_pipeline,
            alumina_logistics_by_grade_kind,
            alumina_logistics_refinery_lot_costs,
        ),
        "alumina_consignment",
        "calcined",
        (
            "alumina_refinery_lot",
            {
                "code": "ALRL-17-R1",
                "refinery_name": "Calcined alumina refinery",
                "bag_count": 1600,
                "alumina_grams": 2400000000,
                "lot_cents": 386000,
                "received_on": "2029-08-23",
            },
            ("graded", "accepted"),
        ),
        (
            "alumina_purity_assay",
            {
                "code": "ALPA-35-R1",
                "alumina_purity_bp": 9850,
                "soda_bp": 320,
                "sample_count": 40,
                "assay_cents": 62000,
                "assayed_on": "2029-08-31",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (urea_logistics_pipeline, urea_logistics_by_grade_kind, urea_logistics_plant_lot_costs),
        "urea_consignment",
        "prilled",
        (
            "urea_plant_lot",
            {
                "code": "URPL-17-R1",
                "plant_name": "Granular urea plant",
                "pallet_count": 1000,
                "urea_grams": 1000000000,
                "lot_cents": 358000,
                "received_on": "2029-09-25",
            },
            ("graded", "accepted"),
        ),
        (
            "urea_nitrogen_assay",
            {
                "code": "URNA-35-R1",
                "nitrogen_bp": 4600,
                "biuret_bp": 90,
                "sample_count": 36,
                "assay_cents": 54000,
                "assayed_on": "2029-10-03",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            sulphur_logistics_pipeline,
            sulphur_logistics_by_form_kind,
            sulphur_logistics_recovery_lot_costs,
        ),
        "sulphur_consignment",
        "granular",
        (
            "sulphur_recovery_lot",
            {
                "code": "SURL-17-R1",
                "recovery_unit_name": "Sulphur recovery unit",
                "hopper_count": 240,
                "sulphur_grams": 14400000000,
                "lot_cents": 429000,
                "received_on": "2029-10-27",
            },
            ("graded", "accepted"),
        ),
        (
            "sulphur_purity_assay",
            {
                "code": "SUPA-35-R1",
                "sulphur_purity_bp": 9950,
                "ash_bp": 40,
                "sample_count": 32,
                "assay_cents": 58000,
                "assayed_on": "2029-11-04",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            bitumen_logistics_pipeline,
            bitumen_logistics_by_grade_kind,
            bitumen_logistics_refinery_lot_costs,
        ),
        "bitumen_consignment",
        "penetration_80_100",
        (
            "bitumen_refinery_lot",
            {
                "code": "BTRL-17-R1",
                "refinery_name": "Bitumen refinery",
                "drum_count": 2000,
                "bitumen_grams": 400000000,
                "lot_cents": 474000,
                "received_on": "2029-11-29",
            },
            ("graded", "accepted"),
        ),
        (
            "bitumen_penetration_assay",
            {
                "code": "BTPA-35-R1",
                "penetration_index_bp": 6500,
                "polymer_content_bp": 300,
                "sample_count": 34,
                "assay_cents": 69000,
                "assayed_on": "2029-12-07",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            ethanol_logistics_pipeline,
            ethanol_logistics_by_grade_kind,
            ethanol_logistics_distillery_lot_costs,
        ),
        "ethanol_consignment",
        "anhydrous",
        (
            "ethanol_distillery_lot",
            {
                "code": "ETDL-17-R1",
                "distillery_name": "Fuel ethanol distillery",
                "tank_count": 120,
                "ethanol_grams": 2400000000,
                "lot_cents": 398000,
                "received_on": "2030-01-01",
            },
            ("graded", "accepted"),
        ),
        (
            "ethanol_purity_assay",
            {
                "code": "ETPA-35-R1",
                "ethanol_purity_bp": 9950,
                "water_bp": 300,
                "sample_count": 38,
                "assay_cents": 61000,
                "assayed_on": "2030-01-09",
            },
        ),
        "assay_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, BULK_CARGO_ROWS, case)
