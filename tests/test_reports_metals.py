"""Exact report outcomes for the metals commodity areas."""

import pytest

from commodity_rows import METALS_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_cobalt_logistics import (
    cobalt_logistics_by_product_kind,
    cobalt_logistics_feed_lot_costs,
    cobalt_logistics_pipeline,
)
from manifestline.reports_lead_concentrate_logistics import (
    lead_concentrate_logistics_by_concentrate_kind,
    lead_concentrate_logistics_pipeline,
    lead_concentrate_logistics_stockpile_lot_costs,
)
from manifestline.reports_molybdenum_logistics import (
    molybdenum_logistics_by_product_kind,
    molybdenum_logistics_concentrate_lot_costs,
    molybdenum_logistics_pipeline,
)
from manifestline.reports_tin_concentrate_logistics import (
    tin_concentrate_logistics_by_concentrate_kind,
    tin_concentrate_logistics_drum_lot_costs,
    tin_concentrate_logistics_pipeline,
)
from manifestline.reports_tungsten_logistics import (
    tungsten_logistics_by_concentrate_kind,
    tungsten_logistics_concentrate_lot_costs,
    tungsten_logistics_pipeline,
)
from manifestline.reports_vanadium_logistics import (
    vanadium_logistics_by_product_kind,
    vanadium_logistics_pipeline,
    vanadium_logistics_slag_lot_costs,
)
from manifestline.reports_zinc_concentrate_logistics import (
    zinc_concentrate_logistics_by_concentrate_kind,
    zinc_concentrate_logistics_pipeline,
    zinc_concentrate_logistics_stockpile_lot_costs,
)

CASES = [
    (
        (
            zinc_concentrate_logistics_pipeline,
            zinc_concentrate_logistics_by_concentrate_kind,
            zinc_concentrate_logistics_stockpile_lot_costs,
        ),
        "zinc_concentrate_consignment",
        "marmatite",
        (
            "zinc_concentrate_stockpile_lot",
            {
                "code": "ZSL-17-R1",
                "terminal_name": "North concentrate terminal",
                "bag_count": 1440,
                "concentrate_grams": 1440000000,
                "lot_cents": 392000,
                "received_on": "2029-08-21",
            },
            ("blended", "stockpiled", "loaded"),
        ),
        (
            "zinc_concentrate_assay_certificate",
            {
                "code": "ZAC-35-R1",
                "zinc_grade_bp": 5200,
                "moisture_bp": 820,
                "sample_count": 42,
                "assay_cents": 64000,
                "assayed_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            lead_concentrate_logistics_pipeline,
            lead_concentrate_logistics_by_concentrate_kind,
            lead_concentrate_logistics_stockpile_lot_costs,
        ),
        "lead_concentrate_consignment",
        "galena",
        (
            "lead_concentrate_stockpile_lot",
            {
                "code": "PSL-17-R1",
                "terminal_name": "Sealed concentrate terminal",
                "bag_count": 1080,
                "concentrate_grams": 1188000000,
                "lot_cents": 341000,
                "received_on": "2029-09-18",
            },
            ("blended", "stockpiled", "loaded"),
        ),
        (
            "lead_concentrate_assay_certificate",
            {
                "code": "PAC-35-R1",
                "lead_grade_bp": 6400,
                "moisture_bp": 610,
                "sample_count": 40,
                "assay_cents": 68000,
                "assayed_on": "2029-09-26",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            tin_concentrate_logistics_pipeline,
            tin_concentrate_logistics_by_concentrate_kind,
            tin_concentrate_logistics_drum_lot_costs,
        ),
        "tin_concentrate_consignment",
        "stannite_bearing",
        (
            "tin_concentrate_drum_lot",
            {
                "code": "SDL-17-R1",
                "mine_name": "Alluvial tin mine",
                "drum_count": 720,
                "concentrate_grams": 180000000,
                "lot_cents": 287000,
                "received_on": "2029-07-23",
            },
            ("sorted", "drummed", "loaded"),
        ),
        (
            "tin_concentrate_assay_certificate",
            {
                "code": "SAC-35-R1",
                "tin_grade_bp": 6800,
                "moisture_bp": 290,
                "sample_count": 38,
                "assay_cents": 59000,
                "assayed_on": "2029-07-31",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            cobalt_logistics_pipeline,
            cobalt_logistics_by_product_kind,
            cobalt_logistics_feed_lot_costs,
        ),
        "cobalt_consignment",
        "cobalt_sulfate",
        (
            "cobalt_feed_lot",
            {
                "code": "CFL-17-R1",
                "plant_name": "Copperbelt cobalt plant",
                "drum_count": 640,
                "feed_grams": 160000000,
                "lot_cents": 418000,
                "received_on": "2029-10-21",
            },
            ("filtered", "dried", "loaded"),
        ),
        (
            "cobalt_assay_certificate",
            {
                "code": "CAC-35-R1",
                "laboratory_name": "Metals assay laboratory",
                "cobalt_grade_bp": 3800,
                "moisture_bp": 1240,
                "sample_count": 46,
                "assay_cents": 72000,
                "sampled_on": "2029-10-29",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            tungsten_logistics_pipeline,
            tungsten_logistics_by_concentrate_kind,
            tungsten_logistics_concentrate_lot_costs,
        ),
        "tungsten_consignment",
        "wolframite",
        (
            "tungsten_concentrate_lot",
            {
                "code": "WCL-17-R1",
                "mine_name": "Scheelite tungsten mine",
                "drum_count": 480,
                "concentrate_grams": 120000000,
                "lot_cents": 364000,
                "received_on": "2029-08-26",
            },
            ("upgraded", "drummed", "loaded"),
        ),
        (
            "tungsten_assay_certificate",
            {
                "code": "WAC-35-R1",
                "wo3_grade_bp": 6500,
                "phosphorus_bp": 42,
                "sample_count": 34,
                "assay_cents": 61000,
                "assayed_on": "2029-09-03",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            molybdenum_logistics_pipeline,
            molybdenum_logistics_by_product_kind,
            molybdenum_logistics_concentrate_lot_costs,
        ),
        "molybdenum_consignment",
        "molybdenum_oxide",
        (
            "molybdenite_concentrate_lot",
            {
                "code": "MCL-17-R1",
                "mine_name": "Porphyry molybdenum mine",
                "drum_count": 560,
                "concentrate_grams": 140000000,
                "lot_cents": 331000,
                "received_on": "2029-09-23",
            },
            ("floated", "dried", "loaded"),
        ),
        (
            "molybdenum_assay_certificate",
            {
                "code": "MAC-35-R1",
                "molybdenum_grade_bp": 5400,
                "rhenium_bp": 18,
                "sample_count": 36,
                "assay_cents": 66000,
                "assayed_on": "2029-10-01",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            vanadium_logistics_pipeline,
            vanadium_logistics_by_product_kind,
            vanadium_logistics_slag_lot_costs,
        ),
        "vanadium_consignment",
        "vanadium_pentoxide",
        (
            "vanadium_slag_lot",
            {
                "code": "VSL-17-R1",
                "steelworks_name": "Integrated steelworks",
                "drum_count": 600,
                "slag_grams": 150000000,
                "lot_cents": 298000,
                "received_on": "2029-10-26",
            },
            ("crushed", "roasted", "loaded"),
        ),
        (
            "vanadium_assay_certificate",
            {
                "code": "VAC-35-R1",
                "v2o5_grade_bp": 9800,
                "phosphorus_bp": 24,
                "sample_count": 32,
                "assay_cents": 63000,
                "assayed_on": "2029-11-03",
            },
        ),
        "assay_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, METALS_ROWS, case)
