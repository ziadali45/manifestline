"""Exact report outcomes for the fibres commodity areas."""

import pytest

from commodity_rows import FIBRES_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_coir_fibre_logistics import (
    coir_fibre_logistics_by_coir_kind,
    coir_fibre_logistics_husk_lot_costs,
    coir_fibre_logistics_pipeline,
)
from manifestline.reports_flax_fibre_logistics import (
    flax_fibre_logistics_by_retting_kind,
    flax_fibre_logistics_pipeline,
    flax_fibre_logistics_straw_lot_costs,
)
from manifestline.reports_hemp_fibre_logistics import (
    hemp_fibre_logistics_by_cultivar_kind,
    hemp_fibre_logistics_pipeline,
    hemp_fibre_logistics_stalk_lot_costs,
)
from manifestline.reports_ramie_fibre_logistics import (
    ramie_fibre_logistics_by_cultivar_kind,
    ramie_fibre_logistics_pipeline,
    ramie_fibre_logistics_ribbon_lot_costs,
)
from manifestline.reports_sesame_seed_logistics import (
    sesame_seed_logistics_by_seed_kind,
    sesame_seed_logistics_harvest_lot_costs,
    sesame_seed_logistics_pipeline,
)
from manifestline.reports_sisal_fibre_logistics import (
    sisal_fibre_logistics_by_grade_kind,
    sisal_fibre_logistics_leaf_lot_costs,
    sisal_fibre_logistics_pipeline,
)
from manifestline.reports_tea_export_logistics import (
    tea_export_logistics_by_leaf_kind,
    tea_export_logistics_garden_lot_costs,
    tea_export_logistics_pipeline,
)

CASES = [
    (
        (
            tea_export_logistics_pipeline,
            tea_export_logistics_by_leaf_kind,
            tea_export_logistics_garden_lot_costs,
        ),
        "tea_consignment",
        "darjeeling",
        (
            "tea_garden_lot",
            {
                "code": "TGL-17-R1",
                "garden_name": "Assam valley garden",
                "chest_count": 640,
                "leaf_grams": 30720000,
                "leaf_cents": 196000,
                "received_on": "2029-03-22",
            },
            ("graded", "accepted"),
        ),
        (
            "tea_tasting_assay",
            {
                "code": "TTA-35-R1",
                "liquor_strength_bp": 6840,
                "astringency_bp": 2150,
                "sample_count": 32,
                "tasting_cents": 41000,
                "tasted_on": "2029-04-02",
            },
        ),
        "tasting_cents_by_state",
    ),
    (
        (
            sesame_seed_logistics_pipeline,
            sesame_seed_logistics_by_seed_kind,
            sesame_seed_logistics_harvest_lot_costs,
        ),
        "sesame_consignment",
        "natural_white",
        (
            "sesame_harvest_lot",
            {
                "code": "SHL-17-R1",
                "farm_name": "Gedaref sesame farm",
                "bag_count": 880,
                "seed_grams": 22000000,
                "seed_cents": 241000,
                "received_on": "2029-04-24",
            },
            ("cleaned", "accepted"),
        ),
        (
            "sesame_purity_assay",
            {
                "code": "SPA-35-R1",
                "purity_bp": 9975,
                "foreign_matter_bp": 18,
                "sample_count": 40,
                "testing_cents": 36500,
                "tested_on": "2029-05-03",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            flax_fibre_logistics_pipeline,
            flax_fibre_logistics_by_retting_kind,
            flax_fibre_logistics_straw_lot_costs,
        ),
        "flax_consignment",
        "water_retted",
        (
            "flax_straw_lot",
            {
                "code": "FSL-17-R1",
                "grower_name": "Normandy flax grower",
                "bale_count": 520,
                "straw_grams": 62400000,
                "straw_cents": 173000,
                "received_on": "2029-07-26",
            },
            ("retted", "scotched"),
        ),
        (
            "flax_fineness_assay",
            {
                "code": "FFA-35-R1",
                "fibre_fineness_bp": 7250,
                "shive_bp": 420,
                "sample_count": 30,
                "fineness_cents": 39500,
                "measured_on": "2029-08-07",
            },
        ),
        "fineness_cents_by_state",
    ),
    (
        (
            hemp_fibre_logistics_pipeline,
            hemp_fibre_logistics_by_cultivar_kind,
            hemp_fibre_logistics_stalk_lot_costs,
        ),
        "hemp_consignment",
        "finola",
        (
            "hemp_stalk_lot",
            {
                "code": "HSL-17-R1",
                "grower_name": "Champagne hemp grower",
                "bale_count": 460,
                "stalk_grams": 55200000,
                "stalk_cents": 158500,
                "received_on": "2029-08-29",
            },
            ("dried", "decorticated"),
        ),
        (
            "hemp_thc_assay",
            {
                "code": "HTA-35-R1",
                "thc_bp": 12,
                "cbd_bp": 310,
                "sample_count": 36,
                "lab_cents": 52000,
                "tested_on": "2029-09-09",
            },
        ),
        "lab_cents_by_state",
    ),
    (
        (
            sisal_fibre_logistics_pipeline,
            sisal_fibre_logistics_by_grade_kind,
            sisal_fibre_logistics_leaf_lot_costs,
        ),
        "sisal_consignment",
        "ssug",
        (
            "sisal_leaf_lot",
            {
                "code": "SLL-17-R1",
                "estate_name": "Tanga sisal estate",
                "bale_count": 610,
                "leaf_grams": 76250000,
                "leaf_cents": 189000,
                "received_on": "2029-09-30",
            },
            ("decorticated", "brushed"),
        ),
        (
            "sisal_tensile_assay",
            {
                "code": "STA-35-R1",
                "elongation_bp": 480,
                "moisture_bp": 1150,
                "sample_count": 28,
                "tensile_cents": 38000,
                "tested_on": "2029-10-10",
            },
        ),
        "tensile_cents_by_state",
    ),
    (
        (
            coir_fibre_logistics_pipeline,
            coir_fibre_logistics_by_coir_kind,
            coir_fibre_logistics_husk_lot_costs,
        ),
        "coir_consignment",
        "white",
        (
            "coir_husk_lot",
            {
                "code": "CHL-17-R1",
                "grove_name": "Kerala coconut grove",
                "bale_count": 540,
                "husk_grams": 64800000,
                "husk_cents": 164000,
                "received_on": "2029-10-31",
            },
            ("soaked", "defibred"),
        ),
        (
            "coir_salt_assay",
            {
                "code": "CSA-35-R1",
                "salt_bp": 640,
                "ec_bp": 1250,
                "sample_count": 34,
                "salt_testing_cents": 34500,
                "tested_on": "2029-11-10",
            },
        ),
        "salt_testing_cents_by_state",
    ),
    (
        (
            ramie_fibre_logistics_pipeline,
            ramie_fibre_logistics_by_cultivar_kind,
            ramie_fibre_logistics_ribbon_lot_costs,
        ),
        "ramie_consignment",
        "xiangzhu",
        (
            "ramie_ribbon_lot",
            {
                "code": "RRL-17-R1",
                "grower_name": "Hunan ramie grower",
                "bale_count": 380,
                "ribbon_grams": 30400000,
                "ribbon_cents": 201000,
                "received_on": "2029-12-02",
            },
            ("scraped", "degummed"),
        ),
        (
            "ramie_gum_assay",
            {
                "code": "RGA-35-R1",
                "residual_gum_bp": 185,
                "whiteness_bp": 8420,
                "sample_count": 26,
                "gum_testing_cents": 43000,
                "tested_on": "2029-12-11",
            },
        ),
        "gum_testing_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, FIBRES_ROWS, case)
