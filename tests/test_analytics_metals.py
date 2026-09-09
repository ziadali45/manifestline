"""Exact health analytics for the metals commodity areas."""

import pytest

from commodity_rows import METALS_ROWS
from conftest import assayed_health_case
from manifestline import analytics_metals as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.zinc_concentrate_logistics_health,
        "zinc_concentrate_consignment",
        "marmatite",
        "zinc_concentrate_assay_certificate",
        (
            "zinc_concentrate_stockpile_lot",
            "loaded",
            "concentrate_grams",
            1440000000,
            "terminal_name",
            "North concentrate terminal",
        ),
        ("zinc_concentrate_imsbc_declaration", "ZID-53-H1", "cargo_group", "group_a_and_b"),
    ),
    (
        ana.lead_concentrate_logistics_health,
        "lead_concentrate_consignment",
        "galena",
        "lead_concentrate_assay_certificate",
        (
            "lead_concentrate_stockpile_lot",
            "loaded",
            "concentrate_grams",
            1188000000,
            "terminal_name",
            "Sealed concentrate terminal",
        ),
        (
            "lead_concentrate_hazard_declaration",
            "PHD-53-H1",
            "hazard_class",
            "environmental_hazard",
        ),
    ),
    (
        ana.tin_concentrate_logistics_health,
        "tin_concentrate_consignment",
        "stannite_bearing",
        "tin_concentrate_assay_certificate",
        (
            "tin_concentrate_drum_lot",
            "loaded",
            "concentrate_grams",
            180000000,
            "mine_name",
            "Alluvial tin mine",
        ),
        ("tin_concentrate_origin_declaration", "SOD-53-H1", "declaration_kind", "mine_origin"),
    ),
    (
        ana.cobalt_logistics_health,
        "cobalt_consignment",
        "cobalt_sulfate",
        "cobalt_assay_certificate",
        (
            "cobalt_feed_lot",
            "loaded",
            "feed_grams",
            160000000,
            "plant_name",
            "Copperbelt cobalt plant",
        ),
        ("cobalt_due_diligence_declaration", "CDD-53-H1", "audit_scheme", "oecd"),
    ),
    (
        ana.tungsten_logistics_health,
        "tungsten_consignment",
        "wolframite",
        "tungsten_assay_certificate",
        (
            "tungsten_concentrate_lot",
            "loaded",
            "concentrate_grams",
            120000000,
            "mine_name",
            "Scheelite tungsten mine",
        ),
        (
            "tungsten_conflict_minerals_declaration",
            "WCD-53-H1",
            "declaration_kind",
            "conflict_minerals",
        ),
    ),
    (
        ana.molybdenum_logistics_health,
        "molybdenum_consignment",
        "molybdenum_oxide",
        "molybdenum_assay_certificate",
        (
            "molybdenite_concentrate_lot",
            "loaded",
            "concentrate_grams",
            140000000,
            "mine_name",
            "Porphyry molybdenum mine",
        ),
        ("molybdenum_export_declaration", "MED-53-H1", "declaration_kind", "export_permit"),
    ),
    (
        ana.vanadium_logistics_health,
        "vanadium_consignment",
        "vanadium_pentoxide",
        "vanadium_assay_certificate",
        (
            "vanadium_slag_lot",
            "loaded",
            "slag_grams",
            150000000,
            "steelworks_name",
            "Integrated steelworks",
        ),
        ("vanadium_hazard_declaration", "VHD-53-H1", "hazard_class", "toxic"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, METALS_ROWS, case)
