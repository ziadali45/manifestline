"""Exact report outcomes for the grains commodity areas."""

import pytest

from commodity_rows import GRAINS_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_chickpea_trade_logistics import (
    chickpea_trade_logistics_by_chickpea_kind,
    chickpea_trade_logistics_harvest_lot_costs,
    chickpea_trade_logistics_pipeline,
)
from manifestline.reports_lentil_trade_logistics import (
    lentil_trade_logistics_by_lentil_kind,
    lentil_trade_logistics_harvest_lot_costs,
    lentil_trade_logistics_pipeline,
)
from manifestline.reports_maize_export_logistics import (
    maize_export_logistics_by_maize_kind,
    maize_export_logistics_elevator_lot_costs,
    maize_export_logistics_pipeline,
)
from manifestline.reports_millet_trade_logistics import (
    millet_trade_logistics_by_millet_kind,
    millet_trade_logistics_harvest_lot_costs,
    millet_trade_logistics_pipeline,
)
from manifestline.reports_quinoa_export_logistics import (
    quinoa_export_logistics_by_seed_kind,
    quinoa_export_logistics_harvest_lot_costs,
    quinoa_export_logistics_pipeline,
)
from manifestline.reports_sorghum_trade_logistics import (
    sorghum_trade_logistics_by_sorghum_kind,
    sorghum_trade_logistics_harvest_lot_costs,
    sorghum_trade_logistics_pipeline,
)
from manifestline.reports_soybean_trade_logistics import (
    soybean_trade_logistics_by_soybean_kind,
    soybean_trade_logistics_harvest_lot_costs,
    soybean_trade_logistics_pipeline,
)

CASES = [
    (
        (
            quinoa_export_logistics_pipeline,
            quinoa_export_logistics_by_seed_kind,
            quinoa_export_logistics_harvest_lot_costs,
        ),
        "quinoa_consignment",
        "white",
        (
            "quinoa_harvest_lot",
            {
                "code": "QHL-19-R1",
                "supplier_name": "Altiplano quinoa cooperative",
                "bag_count": 2400,
                "harvest_grams": 60000000,
                "lot_cents": 642000,
                "received_on": "2030-03-02",
            },
            ("cleaned", "desaponified", "polished"),
        ),
        (
            "quinoa_moisture_assay",
            {
                "code": "QMA-37-R1",
                "moisture_bp": 1120,
                "saponin_bp": 85,
                "sample_count": 32,
                "assay_cents": 52000,
                "tested_on": "2030-03-16",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            lentil_trade_logistics_pipeline,
            lentil_trade_logistics_by_lentil_kind,
            lentil_trade_logistics_harvest_lot_costs,
        ),
        "lentil_consignment",
        "red",
        (
            "lentil_harvest_lot",
            {
                "code": "LHL-21-R1",
                "supplier_name": "Saskatchewan lentil growers",
                "bag_count": 3600,
                "harvest_grams": 90000000,
                "lot_cents": 738000,
                "received_on": "2030-04-03",
            },
            ("cleaned", "split", "polished"),
        ),
        (
            "lentil_moisture_assay",
            {
                "code": "LMA-43-R1",
                "moisture_bp": 1080,
                "foreign_matter_bp": 140,
                "sample_count": 36,
                "assay_cents": 46000,
                "tested_on": "2030-04-19",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            chickpea_trade_logistics_pipeline,
            chickpea_trade_logistics_by_chickpea_kind,
            chickpea_trade_logistics_harvest_lot_costs,
        ),
        "chickpea_consignment",
        "desi",
        (
            "chickpea_harvest_lot",
            {
                "code": "CHL-23-R1",
                "supplier_name": "Mersin chickpea cooperative",
                "bag_count": 2800,
                "harvest_grams": 70000000,
                "lot_cents": 588000,
                "received_on": "2030-04-28",
            },
            ("cleaned", "graded", "polished"),
        ),
        (
            "chickpea_moisture_assay",
            {
                "code": "CMA-45-R1",
                "moisture_bp": 1040,
                "damaged_seed_bp": 210,
                "sample_count": 30,
                "assay_cents": 44000,
                "tested_on": "2030-05-15",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            soybean_trade_logistics_pipeline,
            soybean_trade_logistics_by_soybean_kind,
            soybean_trade_logistics_harvest_lot_costs,
        ),
        "soybean_consignment",
        "yellow",
        (
            "soybean_harvest_lot",
            {
                "code": "SHL-25-R1",
                "supplier_name": "Parana soybean elevator",
                "bag_count": 5200,
                "harvest_grams": 130000000,
                "lot_cents": 1040000,
                "received_on": "2030-05-20",
            },
            ("cleaned", "dried", "graded"),
        ),
        (
            "soybean_protein_assay",
            {
                "code": "SPA-47-R1",
                "protein_bp": 3680,
                "moisture_bp": 1240,
                "sample_count": 44,
                "assay_cents": 61000,
                "tested_on": "2030-06-08",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            maize_export_logistics_pipeline,
            maize_export_logistics_by_maize_kind,
            maize_export_logistics_elevator_lot_costs,
        ),
        "maize_export_shipment",
        "white",
        (
            "maize_elevator_lot",
            {
                "code": "MEL-27-R1",
                "elevator_name": "Dnipro maize elevator",
                "wagon_count": 420,
                "elevator_grams": 25200000000,
                "lot_cents": 1260000,
                "received_on": "2030-07-02",
            },
            ("cleaned", "dried", "loaded"),
        ),
        (
            "maize_quality_assay",
            {
                "code": "MQA-49-R1",
                "moisture_bp": 1380,
                "damaged_kernel_bp": 320,
                "sample_count": 52,
                "assay_cents": 69000,
                "tested_on": "2030-07-20",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            sorghum_trade_logistics_pipeline,
            sorghum_trade_logistics_by_sorghum_kind,
            sorghum_trade_logistics_harvest_lot_costs,
        ),
        "sorghum_consignment",
        "red",
        (
            "sorghum_harvest_lot",
            {
                "code": "SOH-29-R1",
                "supplier_name": "Kansas sorghum growers",
                "bag_count": 3000,
                "harvest_grams": 75000000,
                "lot_cents": 495000,
                "received_on": "2030-07-30",
            },
            ("cleaned", "graded", "polished"),
        ),
        (
            "sorghum_tannin_assay",
            {
                "code": "SOT-51-R1",
                "tannin_bp": 42,
                "moisture_bp": 1190,
                "sample_count": 34,
                "assay_cents": 49500,
                "tested_on": "2030-08-16",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            millet_trade_logistics_pipeline,
            millet_trade_logistics_by_millet_kind,
            millet_trade_logistics_harvest_lot_costs,
        ),
        "millet_consignment",
        "finger",
        (
            "millet_harvest_lot",
            {
                "code": "MIH-31-R1",
                "supplier_name": "Maradi millet cooperative",
                "bag_count": 2200,
                "harvest_grams": 55000000,
                "lot_cents": 418000,
                "received_on": "2030-08-27",
            },
            ("cleaned", "dehulled", "polished"),
        ),
        (
            "millet_moisture_assay",
            {
                "code": "MIM-53-R1",
                "moisture_bp": 1010,
                "foreign_matter_bp": 180,
                "sample_count": 28,
                "assay_cents": 42000,
                "tested_on": "2030-09-13",
            },
        ),
        "assay_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, GRAINS_ROWS, case)
