"""Exact health analytics for the minerals commodity areas."""

import pytest

from commodity_rows import MINERALS_ROWS
from conftest import assayed_health_case
from manifestline import analytics_minerals as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.slate_logistics_health,
        "slate_consignment",
        "flooring",
        "slate_flexural_assay",
        (
            "slate_block_lot",
            "trimmed",
            "block_grams",
            118400000,
            "quarry_name",
            "Penrhyn slate quarry",
        ),
        ("slate_origin_declaration", "SLTD-53-H1", "declaration_kind", "quarry_source"),
    ),
    (
        ana.limestone_logistics_health,
        "limestone_consignment",
        "dolomitic",
        "limestone_purity_assay",
        (
            "limestone_quarry_lot",
            "screened",
            "stone_grams",
            158400000,
            "quarry_name",
            "Buxton limestone quarry",
        ),
        ("limestone_export_declaration", "LIMD-53-H1", "declaration_kind", "carbonate_content"),
    ),
    (
        ana.silica_sand_logistics_health,
        "silica_sand_consignment",
        "frac",
        "silica_sand_purity_assay",
        (
            "silica_sand_pit_lot",
            "dried",
            "sand_grams",
            79200000,
            "pit_name",
            "Kings Lynn silica pit",
        ),
        ("silica_sand_export_declaration", "SILD-53-H1", "declaration_kind", "silica_content"),
    ),
    (
        ana.feldspar_logistics_health,
        "feldspar_consignment",
        "soda",
        "feldspar_alkali_assay",
        ("feldspar_ore_lot", "milled", "ore_grams", 50400000, "mine_name", "Milas feldspar mine"),
        ("feldspar_export_declaration", "FELD-53-H1", "declaration_kind", "alkali_content"),
    ),
    (
        ana.kaolin_logistics_health,
        "kaolin_consignment",
        "ball_clay",
        "kaolin_brightness_assay",
        ("kaolin_pit_lot", "refined", "clay_grams", 64800000, "pit_name", "St Austell kaolin pit"),
        ("kaolin_export_declaration", "KAOD-53-H1", "declaration_kind", "brightness"),
    ),
    (
        ana.bentonite_logistics_health,
        "bentonite_consignment",
        "calcium",
        "bentonite_swelling_assay",
        (
            "bentonite_pit_lot",
            "activated",
            "clay_grams",
            86400000,
            "pit_name",
            "Milos bentonite pit",
        ),
        ("bentonite_export_declaration", "BEND-53-H1", "declaration_kind", "swelling_index"),
    ),
    (
        ana.perlite_logistics_health,
        "perlite_consignment",
        "crude_ore",
        "perlite_density_assay",
        ("perlite_ore_lot", "expanded", "ore_grams", 19200000, "mine_name", "Yali perlite mine"),
        ("perlite_export_declaration", "PERD-53-H1", "declaration_kind", "bulk_density"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, MINERALS_ROWS, case)
