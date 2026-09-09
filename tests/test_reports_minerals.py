"""Exact report outcomes for the minerals commodity areas."""

import pytest

from commodity_rows import MINERALS_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_bentonite_logistics import (
    bentonite_logistics_by_bentonite_kind,
    bentonite_logistics_pipeline,
    bentonite_logistics_pit_lot_costs,
)
from manifestline.reports_feldspar_logistics import (
    feldspar_logistics_by_feldspar_kind,
    feldspar_logistics_ore_lot_costs,
    feldspar_logistics_pipeline,
)
from manifestline.reports_kaolin_logistics import (
    kaolin_logistics_by_kaolin_kind,
    kaolin_logistics_pipeline,
    kaolin_logistics_pit_lot_costs,
)
from manifestline.reports_limestone_logistics import (
    limestone_logistics_by_limestone_kind,
    limestone_logistics_pipeline,
    limestone_logistics_quarry_lot_costs,
)
from manifestline.reports_perlite_logistics import (
    perlite_logistics_by_perlite_kind,
    perlite_logistics_ore_lot_costs,
    perlite_logistics_pipeline,
)
from manifestline.reports_silica_sand_logistics import (
    silica_sand_logistics_by_sand_kind,
    silica_sand_logistics_pipeline,
    silica_sand_logistics_pit_lot_costs,
)
from manifestline.reports_slate_logistics import (
    slate_logistics_block_lot_costs,
    slate_logistics_by_slate_kind,
    slate_logistics_pipeline,
)

CASES = [
    (
        (slate_logistics_pipeline, slate_logistics_by_slate_kind, slate_logistics_block_lot_costs),
        "slate_consignment",
        "flooring",
        (
            "slate_block_lot",
            {
                "code": "SLTL-17-R1",
                "quarry_name": "Penrhyn slate quarry",
                "crate_count": 640,
                "block_grams": 118400000,
                "lot_cents": 486000,
                "received_on": "2029-08-21",
            },
            ("graded", "split", "trimmed"),
        ),
        (
            "slate_flexural_assay",
            {
                "code": "SLTA-35-R1",
                "water_absorption_bp": 42,
                "delamination_bp": 18,
                "sample_count": 28,
                "assay_cents": 39000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            limestone_logistics_pipeline,
            limestone_logistics_by_limestone_kind,
            limestone_logistics_quarry_lot_costs,
        ),
        "limestone_consignment",
        "dolomitic",
        (
            "limestone_quarry_lot",
            {
                "code": "LIML-17-R1",
                "quarry_name": "Buxton limestone quarry",
                "wagon_count": 240,
                "stone_grams": 158400000,
                "lot_cents": 612000,
                "received_on": "2029-08-21",
            },
            ("graded", "crushed", "screened"),
        ),
        (
            "limestone_purity_assay",
            {
                "code": "LIMA-35-R1",
                "calcium_carbonate_bp": 9640,
                "silica_bp": 210,
                "sample_count": 28,
                "assay_cents": 44000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            silica_sand_logistics_pipeline,
            silica_sand_logistics_by_sand_kind,
            silica_sand_logistics_pit_lot_costs,
        ),
        "silica_sand_consignment",
        "frac",
        (
            "silica_sand_pit_lot",
            {
                "code": "SILL-17-R1",
                "pit_name": "Kings Lynn silica pit",
                "bulk_bag_count": 880,
                "sand_grams": 79200000,
                "lot_cents": 352000,
                "received_on": "2029-08-21",
            },
            ("graded", "washed", "dried"),
        ),
        (
            "silica_sand_purity_assay",
            {
                "code": "SILA-35-R1",
                "silica_bp": 9940,
                "iron_oxide_bp": 38,
                "sample_count": 28,
                "assay_cents": 41000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            feldspar_logistics_pipeline,
            feldspar_logistics_by_feldspar_kind,
            feldspar_logistics_ore_lot_costs,
        ),
        "feldspar_consignment",
        "soda",
        (
            "feldspar_ore_lot",
            {
                "code": "FELL-17-R1",
                "mine_name": "Milas feldspar mine",
                "bulk_bag_count": 560,
                "ore_grams": 50400000,
                "lot_cents": 418000,
                "received_on": "2029-08-21",
            },
            ("graded", "beneficiated", "milled"),
        ),
        (
            "feldspar_alkali_assay",
            {
                "code": "FELA-35-R1",
                "potash_bp": 1080,
                "soda_bp": 320,
                "sample_count": 28,
                "assay_cents": 46000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            kaolin_logistics_pipeline,
            kaolin_logistics_by_kaolin_kind,
            kaolin_logistics_pit_lot_costs,
        ),
        "kaolin_consignment",
        "ball_clay",
        (
            "kaolin_pit_lot",
            {
                "code": "KAOL-17-R1",
                "pit_name": "St Austell kaolin pit",
                "pallet_count": 720,
                "clay_grams": 64800000,
                "lot_cents": 534000,
                "received_on": "2029-08-21",
            },
            ("graded", "blunged", "refined"),
        ),
        (
            "kaolin_brightness_assay",
            {
                "code": "KAOA-35-R1",
                "brightness_bp": 8620,
                "grit_bp": 46,
                "sample_count": 28,
                "assay_cents": 43000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            bentonite_logistics_pipeline,
            bentonite_logistics_by_bentonite_kind,
            bentonite_logistics_pit_lot_costs,
        ),
        "bentonite_consignment",
        "calcium",
        (
            "bentonite_pit_lot",
            {
                "code": "BENL-17-R1",
                "pit_name": "Milos bentonite pit",
                "bulk_bag_count": 960,
                "clay_grams": 86400000,
                "lot_cents": 396000,
                "received_on": "2029-08-21",
            },
            ("graded", "dried", "activated"),
        ),
        (
            "bentonite_swelling_assay",
            {
                "code": "BENA-35-R1",
                "swelling_bp": 2840,
                "moisture_bp": 1120,
                "sample_count": 28,
                "assay_cents": 38000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
    (
        (
            perlite_logistics_pipeline,
            perlite_logistics_by_perlite_kind,
            perlite_logistics_ore_lot_costs,
        ),
        "perlite_consignment",
        "crude_ore",
        (
            "perlite_ore_lot",
            {
                "code": "PERL-17-R1",
                "mine_name": "Yali perlite mine",
                "bulk_bag_count": 480,
                "ore_grams": 19200000,
                "lot_cents": 288000,
                "received_on": "2029-08-21",
            },
            ("graded", "crushed", "expanded"),
        ),
        (
            "perlite_density_assay",
            {
                "code": "PERA-35-R1",
                "expansion_ratio_bp": 1640,
                "moisture_bp": 86,
                "sample_count": 28,
                "assay_cents": 34000,
                "tested_on": "2029-08-28",
            },
        ),
        "assay_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, MINERALS_ROWS, case)
