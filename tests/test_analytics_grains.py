"""Exact health analytics for the grains commodity areas."""

import pytest

from commodity_rows import GRAINS_ROWS
from conftest import assayed_health_case
from manifestline import analytics_grains as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.quinoa_export_logistics_health,
        "quinoa_consignment",
        "white",
        "quinoa_moisture_assay",
        (
            "quinoa_harvest_lot",
            "polished",
            "harvest_grams",
            60000000,
            "supplier_name",
            "Altiplano quinoa cooperative",
        ),
        ("quinoa_export_declaration", "QED-55-H1", "declaration_kind", "organic"),
    ),
    (
        ana.lentil_trade_logistics_health,
        "lentil_consignment",
        "red",
        "lentil_moisture_assay",
        (
            "lentil_harvest_lot",
            "polished",
            "harvest_grams",
            90000000,
            "supplier_name",
            "Saskatchewan lentil growers",
        ),
        ("lentil_trade_declaration", "LTD-65-H1", "declaration_kind", "phytosanitary"),
    ),
    (
        ana.chickpea_trade_logistics_health,
        "chickpea_consignment",
        "desi",
        "chickpea_moisture_assay",
        (
            "chickpea_harvest_lot",
            "polished",
            "harvest_grams",
            70000000,
            "supplier_name",
            "Mersin chickpea cooperative",
        ),
        ("chickpea_trade_declaration", "CTD-67-H1", "declaration_kind", "origin"),
    ),
    (
        ana.soybean_trade_logistics_health,
        "soybean_consignment",
        "yellow",
        "soybean_protein_assay",
        (
            "soybean_harvest_lot",
            "graded",
            "harvest_grams",
            130000000,
            "supplier_name",
            "Parana soybean elevator",
        ),
        ("soybean_trade_declaration", "STD-69-H1", "declaration_kind", "non_gmo"),
    ),
    (
        ana.maize_export_logistics_health,
        "maize_export_shipment",
        "white",
        "maize_quality_assay",
        (
            "maize_elevator_lot",
            "loaded",
            "elevator_grams",
            25200000000,
            "elevator_name",
            "Dnipro maize elevator",
        ),
        ("maize_export_declaration", "MED-71-H1", "declaration_kind", "phytosanitary"),
    ),
    (
        ana.sorghum_trade_logistics_health,
        "sorghum_consignment",
        "red",
        "sorghum_tannin_assay",
        (
            "sorghum_harvest_lot",
            "polished",
            "harvest_grams",
            75000000,
            "supplier_name",
            "Kansas sorghum growers",
        ),
        ("sorghum_trade_declaration", "SOD-73-H1", "declaration_kind", "tannin_content"),
    ),
    (
        ana.millet_trade_logistics_health,
        "millet_consignment",
        "finger",
        "millet_moisture_assay",
        (
            "millet_harvest_lot",
            "polished",
            "harvest_grams",
            55000000,
            "supplier_name",
            "Maradi millet cooperative",
        ),
        ("millet_trade_declaration", "MIT-75-H1", "declaration_kind", "gluten_free"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, GRAINS_ROWS, case)
