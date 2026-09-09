"""Exact health analytics for the fibres commodity areas."""

import pytest

from commodity_rows import FIBRES_ROWS
from conftest import assayed_health_case
from manifestline import analytics_fibres as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.tea_export_logistics_health,
        "tea_consignment",
        "darjeeling",
        "tea_tasting_assay",
        (
            "tea_garden_lot",
            "accepted",
            "leaf_grams",
            30720000,
            "garden_name",
            "Assam valley garden",
        ),
        ("tea_export_certificate", "TEC-53-H1", "certificate_kind", "pesticide_residue"),
    ),
    (
        ana.sesame_seed_logistics_health,
        "sesame_consignment",
        "natural_white",
        "sesame_purity_assay",
        (
            "sesame_harvest_lot",
            "accepted",
            "seed_grams",
            22000000,
            "farm_name",
            "Gedaref sesame farm",
        ),
        ("sesame_export_declaration", "SED-53-H1", "filing_kind", "aflatoxin_free"),
    ),
    (
        ana.flax_fibre_logistics_health,
        "flax_consignment",
        "water_retted",
        "flax_fineness_assay",
        (
            "flax_straw_lot",
            "scotched",
            "straw_grams",
            62400000,
            "grower_name",
            "Normandy flax grower",
        ),
        ("flax_origin_declaration", "FOD-53-H1", "provenance_kind", "retting_method"),
    ),
    (
        ana.hemp_fibre_logistics_health,
        "hemp_consignment",
        "finola",
        "hemp_thc_assay",
        (
            "hemp_stalk_lot",
            "decorticated",
            "stalk_grams",
            55200000,
            "grower_name",
            "Champagne hemp grower",
        ),
        ("hemp_licence_declaration", "HLD-53-H1", "licence_kind", "thc_compliance"),
    ),
    (
        ana.sisal_fibre_logistics_health,
        "sisal_consignment",
        "ssug",
        "sisal_tensile_assay",
        ("sisal_leaf_lot", "brushed", "leaf_grams", 76250000, "estate_name", "Tanga sisal estate"),
        ("sisal_export_certificate", "SEC-53-H1", "certificate_kind", "grade"),
    ),
    (
        ana.coir_fibre_logistics_health,
        "coir_consignment",
        "white",
        "coir_salt_assay",
        ("coir_husk_lot", "defibred", "husk_grams", 64800000, "grove_name", "Kerala coconut grove"),
        ("coir_export_declaration", "CED-53-H1", "filing_kind", "salt_content"),
    ),
    (
        ana.ramie_fibre_logistics_health,
        "ramie_consignment",
        "xiangzhu",
        "ramie_gum_assay",
        (
            "ramie_ribbon_lot",
            "degummed",
            "ribbon_grams",
            30400000,
            "grower_name",
            "Hunan ramie grower",
        ),
        ("ramie_origin_certificate", "ROC-53-H1", "certificate_kind", "degumming_method"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, FIBRES_ROWS, case)
