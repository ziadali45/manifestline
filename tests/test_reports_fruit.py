"""Exact report outcomes for the fruit commodity areas."""

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_avocado_export_logistics import (
    avocado_export_logistics_by_variety_kind,
    avocado_export_logistics_orchard_lot_costs,
    avocado_export_logistics_pipeline,
)
from manifestline.reports_banana_export_logistics import (
    banana_export_logistics_by_cultivar_kind,
    banana_export_logistics_pipeline,
    banana_export_logistics_plantation_lot_costs,
)
from manifestline.reports_berry_export_logistics import (
    berry_export_logistics_by_berry_kind,
    berry_export_logistics_field_lot_costs,
    berry_export_logistics_pipeline,
)
from manifestline.reports_citrus_export_logistics import (
    citrus_export_logistics_by_variety_kind,
    citrus_export_logistics_grove_lot_costs,
    citrus_export_logistics_pipeline,
)
from manifestline.reports_grape_export_logistics import (
    grape_export_logistics_by_variety_kind,
    grape_export_logistics_pipeline,
    grape_export_logistics_vineyard_lot_costs,
)
from manifestline.reports_mango_export_logistics import (
    mango_export_logistics_by_variety_kind,
    mango_export_logistics_orchard_lot_costs,
    mango_export_logistics_pipeline,
)
from manifestline.reports_pineapple_export_logistics import (
    pineapple_export_logistics_by_variety_kind,
    pineapple_export_logistics_field_lot_costs,
    pineapple_export_logistics_pipeline,
)

CASES = [
    (
        (
            banana_export_logistics_pipeline,
            banana_export_logistics_by_cultivar_kind,
            banana_export_logistics_plantation_lot_costs,
        ),
        "banana_consignment",
        "plantain",
        (
            "banana_plantation_lot",
            {
                "code": "BPL-17-R1",
                "plantation_name": "Riverside banana plantation",
                "carton_count": 2640,
                "bunch_grams": 47520000,
                "fruit_cents": 512000,
                "received_on": "2030-03-08",
            },
            ("graded", "accepted"),
        ),
        (
            "banana_ripeness_assay",
            {
                "code": "BRA-35-R1",
                "starch_bp": 4200,
                "firmness_bp": 6800,
                "sample_count": 44,
                "testing_cents": 58000,
                "tested_on": "2030-03-10",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            citrus_export_logistics_pipeline,
            citrus_export_logistics_by_variety_kind,
            citrus_export_logistics_grove_lot_costs,
        ),
        "citrus_consignment",
        "valencia",
        (
            "citrus_grove_lot",
            {
                "code": "CGL-17-R1",
                "grove_name": "Sunrise citrus grove",
                "carton_count": 1980,
                "fruit_grams": 35640000,
                "fruit_cents": 438000,
                "received_on": "2030-04-09",
            },
            ("graded", "accepted"),
        ),
        (
            "citrus_brix_assay",
            {
                "code": "CBA-35-R1",
                "brix_bp": 1150,
                "acid_bp": 820,
                "sample_count": 40,
                "testing_cents": 52000,
                "tested_on": "2030-04-11",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            avocado_export_logistics_pipeline,
            avocado_export_logistics_by_variety_kind,
            avocado_export_logistics_orchard_lot_costs,
        ),
        "avocado_consignment",
        "fuerte",
        (
            "avocado_orchard_lot",
            {
                "code": "AOL-17-R1",
                "orchard_name": "Hillside avocado orchard",
                "tray_count": 1760,
                "fruit_grams": 7040000,
                "fruit_cents": 604000,
                "received_on": "2030-05-11",
            },
            ("graded", "accepted"),
        ),
        (
            "avocado_dry_matter_assay",
            {
                "code": "ADA-35-R1",
                "dry_matter_bp": 2650,
                "oil_bp": 1480,
                "sample_count": 48,
                "testing_cents": 71000,
                "tested_on": "2030-05-13",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            mango_export_logistics_pipeline,
            mango_export_logistics_by_variety_kind,
            mango_export_logistics_orchard_lot_costs,
        ),
        "mango_consignment",
        "kent",
        (
            "mango_orchard_lot",
            {
                "code": "MOL-17-R1",
                "orchard_name": "Riverbend mango orchard",
                "carton_count": 1540,
                "fruit_grams": 9240000,
                "fruit_cents": 476000,
                "received_on": "2030-06-13",
            },
            ("graded", "accepted"),
        ),
        (
            "mango_brix_assay",
            {
                "code": "MBA-35-R1",
                "brix_bp": 1620,
                "firmness_bp": 5400,
                "sample_count": 36,
                "testing_cents": 49000,
                "tested_on": "2030-06-15",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            pineapple_export_logistics_pipeline,
            pineapple_export_logistics_by_variety_kind,
            pineapple_export_logistics_field_lot_costs,
        ),
        "pineapple_consignment",
        "smooth_cayenne",
        (
            "pineapple_field_lot",
            {
                "code": "PFL-17-R1",
                "field_name": "Coastal pineapple field",
                "carton_count": 2200,
                "fruit_grams": 26400000,
                "fruit_cents": 389000,
                "received_on": "2030-07-15",
            },
            ("graded", "accepted"),
        ),
        (
            "pineapple_brix_assay",
            {
                "code": "PBA-35-R1",
                "brix_bp": 1380,
                "translucency_bp": 2400,
                "sample_count": 42,
                "testing_cents": 46000,
                "tested_on": "2030-07-17",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            grape_export_logistics_pipeline,
            grape_export_logistics_by_variety_kind,
            grape_export_logistics_vineyard_lot_costs,
        ),
        "grape_consignment",
        "crimson",
        (
            "grape_vineyard_lot",
            {
                "code": "GVL-17-R1",
                "vineyard_name": "Terraced grape vineyard",
                "carton_count": 1870,
                "bunch_grams": 15895000,
                "fruit_cents": 558000,
                "received_on": "2030-08-17",
            },
            ("graded", "accepted"),
        ),
        (
            "grape_brix_assay",
            {
                "code": "GBA-35-R1",
                "brix_bp": 1840,
                "acid_bp": 610,
                "sample_count": 38,
                "testing_cents": 54000,
                "tested_on": "2030-08-19",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            berry_export_logistics_pipeline,
            berry_export_logistics_by_berry_kind,
            berry_export_logistics_field_lot_costs,
        ),
        "berry_consignment",
        "blueberry",
        (
            "berry_field_lot",
            {
                "code": "BFL-17-R1",
                "field_name": "Northern berry field",
                "punnet_count": 3520,
                "berry_grams": 1408000,
                "fruit_cents": 342000,
                "received_on": "2030-09-20",
            },
            ("graded", "accepted"),
        ),
        (
            "berry_firmness_assay",
            {
                "code": "BFA-35-R1",
                "firmness_bp": 7200,
                "mould_bp": 180,
                "sample_count": 56,
                "testing_cents": 39000,
                "tested_on": "2030-09-22",
            },
        ),
        "testing_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, FRUIT_ROWS, case)
