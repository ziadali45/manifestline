"""Exact health analytics for the fruit commodity areas."""

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import assayed_health_case
from manifestline import analytics_fruit as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.banana_export_logistics_health,
        "banana_consignment",
        "plantain",
        "banana_ripeness_assay",
        (
            "banana_plantation_lot",
            "accepted",
            "bunch_grams",
            47520000,
            "plantation_name",
            "Riverside banana plantation",
        ),
        ("banana_export_certificate", "BEC-53-H1", "certificate_kind", "phytosanitary"),
    ),
    (
        ana.citrus_export_logistics_health,
        "citrus_consignment",
        "valencia",
        "citrus_brix_assay",
        (
            "citrus_grove_lot",
            "accepted",
            "fruit_grams",
            35640000,
            "grove_name",
            "Sunrise citrus grove",
        ),
        ("citrus_export_certificate", "CEC-53-H1", "certificate_kind", "cold_treatment"),
    ),
    (
        ana.avocado_export_logistics_health,
        "avocado_consignment",
        "fuerte",
        "avocado_dry_matter_assay",
        (
            "avocado_orchard_lot",
            "accepted",
            "fruit_grams",
            7040000,
            "orchard_name",
            "Hillside avocado orchard",
        ),
        ("avocado_export_certificate", "AEC-53-H1", "certificate_kind", "organic"),
    ),
    (
        ana.mango_export_logistics_health,
        "mango_consignment",
        "kent",
        "mango_brix_assay",
        (
            "mango_orchard_lot",
            "accepted",
            "fruit_grams",
            9240000,
            "orchard_name",
            "Riverbend mango orchard",
        ),
        ("mango_export_certificate", "MEC-53-H1", "certificate_kind", "fruit_fly_free"),
    ),
    (
        ana.pineapple_export_logistics_health,
        "pineapple_consignment",
        "smooth_cayenne",
        "pineapple_brix_assay",
        (
            "pineapple_field_lot",
            "accepted",
            "fruit_grams",
            26400000,
            "field_name",
            "Coastal pineapple field",
        ),
        ("pineapple_export_certificate", "PEC-53-H1", "certificate_kind", "fairtrade"),
    ),
    (
        ana.grape_export_logistics_health,
        "grape_consignment",
        "crimson",
        "grape_brix_assay",
        (
            "grape_vineyard_lot",
            "accepted",
            "bunch_grams",
            15895000,
            "vineyard_name",
            "Terraced grape vineyard",
        ),
        ("grape_export_certificate", "GEC-53-H1", "certificate_kind", "organic"),
    ),
    (
        ana.berry_export_logistics_health,
        "berry_consignment",
        "blueberry",
        "berry_firmness_assay",
        (
            "berry_field_lot",
            "accepted",
            "berry_grams",
            1408000,
            "field_name",
            "Northern berry field",
        ),
        ("berry_export_certificate", "BRC-53-H1", "certificate_kind", "pesticide_residue"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, FRUIT_ROWS, case)
