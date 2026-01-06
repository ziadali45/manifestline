"""Exact health analytics for the minerals commodity areas."""

from conftest import ACTOR
from manifestline.analytics_minerals import (
    slate_logistics_health,
    limestone_logistics_health,
    silica_sand_logistics_health,
    feldspar_logistics_health,
    kaolin_logistics_health,
    bentonite_logistics_health,
    perlite_logistics_health,
)
from manifestline.engine import Engine


def test_slate_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "slate_consignment",
        {
            "reference": "SLT-704-H1",
            "slate_kind": "roofing",
            "finish_kind": "natural_cleft",
            "crate_count": 640,
            "freight_cents": 9840000,
        },
        {
            "reference": "SLT-704-H2",
            "slate_kind": "flooring",
            "finish_kind": "natural_cleft",
            "crate_count": 640,
            "freight_cents": 4920000,
        },
    )
    walk = walker("slate_consignment", pid)
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "passed")
    walk("slate_flexural_assay", "failed")
    walk("slate_block_lot", "trimmed", block_grams=118400000, quarry_name="Penrhyn slate quarry")
    seed(
        "slate_origin_declaration",
        slate_consignment=pid,
        code="SLTD-53-H1",
        declaration_kind="quarry_source",
    )
    assert slate_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_slate_kind": {"roofing": 1, "flooring": 1},
        "crate_count": 640,
        "freight_cents": 9840000,
        "slate_flexural_assay_by_state": {"passed": 3, "failed": 1},
        "slate_flexural_assay_pass_bp": 7500,
        "trimmed_block_grams": 118400000,
        "trimmed_block_grams_by_quarry_name": {"Penrhyn slate quarry": 118400000},
        "slate_origin_declaration_by_declaration_kind": {"quarry_source": 1},
    }


def test_limestone_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "limestone_consignment",
        {
            "reference": "LIM-812-H1",
            "limestone_kind": "high_calcium",
            "product_kind": "cement_feed",
            "wagon_count": 240,
            "freight_cents": 12750000,
        },
        {
            "reference": "LIM-812-H2",
            "limestone_kind": "dolomitic",
            "product_kind": "cement_feed",
            "wagon_count": 240,
            "freight_cents": 6375000,
        },
    )
    walk = walker("limestone_consignment", pid)
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "passed")
    walk("limestone_purity_assay", "failed")
    walk(
        "limestone_quarry_lot",
        "screened",
        stone_grams=158400000,
        quarry_name="Buxton limestone quarry",
    )
    seed(
        "limestone_export_declaration",
        limestone_consignment=pid,
        code="LIMD-53-H1",
        declaration_kind="carbonate_content",
    )
    assert limestone_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_limestone_kind": {"high_calcium": 1, "dolomitic": 1},
        "wagon_count": 240,
        "freight_cents": 12750000,
        "limestone_purity_assay_by_state": {"passed": 3, "failed": 1},
        "limestone_purity_assay_pass_bp": 7500,
        "screened_stone_grams": 158400000,
        "screened_stone_grams_by_quarry_name": {"Buxton limestone quarry": 158400000},
        "limestone_export_declaration_by_declaration_kind": {"carbonate_content": 1},
    }


def test_silica_sand_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "silica_sand_consignment",
        {
            "reference": "SIL-633-H1",
            "sand_kind": "glass",
            "grade_kind": "fine",
            "bulk_bag_count": 880,
            "freight_cents": 8640000,
        },
        {
            "reference": "SIL-633-H2",
            "sand_kind": "frac",
            "grade_kind": "fine",
            "bulk_bag_count": 880,
            "freight_cents": 4320000,
        },
    )
    walk = walker("silica_sand_consignment", pid)
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "passed")
    walk("silica_sand_purity_assay", "failed")
    walk("silica_sand_pit_lot", "dried", sand_grams=79200000, pit_name="Kings Lynn silica pit")
    seed(
        "silica_sand_export_declaration",
        silica_sand_consignment=pid,
        code="SILD-53-H1",
        declaration_kind="silica_content",
    )
    assert silica_sand_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_sand_kind": {"glass": 1, "frac": 1},
        "bulk_bag_count": 880,
        "freight_cents": 8640000,
        "silica_sand_purity_assay_by_state": {"passed": 3, "failed": 1},
        "silica_sand_purity_assay_pass_bp": 7500,
        "dried_sand_grams": 79200000,
        "dried_sand_grams_by_pit_name": {"Kings Lynn silica pit": 79200000},
        "silica_sand_export_declaration_by_declaration_kind": {"silica_content": 1},
    }


def test_feldspar_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "feldspar_consignment",
        {
            "reference": "FEL-518-H1",
            "feldspar_kind": "potash",
            "product_kind": "ceramic_glaze",
            "bulk_bag_count": 560,
            "freight_cents": 7920000,
        },
        {
            "reference": "FEL-518-H2",
            "feldspar_kind": "soda",
            "product_kind": "ceramic_glaze",
            "bulk_bag_count": 560,
            "freight_cents": 3960000,
        },
    )
    walk = walker("feldspar_consignment", pid)
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "passed")
    walk("feldspar_alkali_assay", "failed")
    walk("feldspar_ore_lot", "milled", ore_grams=50400000, mine_name="Milas feldspar mine")
    seed(
        "feldspar_export_declaration",
        feldspar_consignment=pid,
        code="FELD-53-H1",
        declaration_kind="alkali_content",
    )
    assert feldspar_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_feldspar_kind": {"potash": 1, "soda": 1},
        "bulk_bag_count": 560,
        "freight_cents": 7920000,
        "feldspar_alkali_assay_by_state": {"passed": 3, "failed": 1},
        "feldspar_alkali_assay_pass_bp": 7500,
        "milled_ore_grams": 50400000,
        "milled_ore_grams_by_mine_name": {"Milas feldspar mine": 50400000},
        "feldspar_export_declaration_by_declaration_kind": {"alkali_content": 1},
    }


def test_kaolin_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "kaolin_consignment",
        {
            "reference": "KAO-441-H1",
            "kaolin_kind": "china_clay",
            "product_kind": "paper_coating",
            "pallet_count": 720,
            "freight_cents": 9180000,
        },
        {
            "reference": "KAO-441-H2",
            "kaolin_kind": "ball_clay",
            "product_kind": "paper_coating",
            "pallet_count": 720,
            "freight_cents": 4590000,
        },
    )
    walk = walker("kaolin_consignment", pid)
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "passed")
    walk("kaolin_brightness_assay", "failed")
    walk("kaolin_pit_lot", "refined", clay_grams=64800000, pit_name="St Austell kaolin pit")
    seed(
        "kaolin_export_declaration",
        kaolin_consignment=pid,
        code="KAOD-53-H1",
        declaration_kind="brightness",
    )
    assert kaolin_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_kaolin_kind": {"china_clay": 1, "ball_clay": 1},
        "pallet_count": 720,
        "freight_cents": 9180000,
        "kaolin_brightness_assay_by_state": {"passed": 3, "failed": 1},
        "kaolin_brightness_assay_pass_bp": 7500,
        "refined_clay_grams": 64800000,
        "refined_clay_grams_by_pit_name": {"St Austell kaolin pit": 64800000},
        "kaolin_export_declaration_by_declaration_kind": {"brightness": 1},
    }


def test_bentonite_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "bentonite_consignment",
        {
            "reference": "BEN-927-H1",
            "bentonite_kind": "sodium",
            "product_kind": "drilling_mud",
            "bulk_bag_count": 960,
            "freight_cents": 10320000,
        },
        {
            "reference": "BEN-927-H2",
            "bentonite_kind": "calcium",
            "product_kind": "drilling_mud",
            "bulk_bag_count": 960,
            "freight_cents": 5160000,
        },
    )
    walk = walker("bentonite_consignment", pid)
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "passed")
    walk("bentonite_swelling_assay", "failed")
    walk("bentonite_pit_lot", "activated", clay_grams=86400000, pit_name="Milos bentonite pit")
    seed(
        "bentonite_export_declaration",
        bentonite_consignment=pid,
        code="BEND-53-H1",
        declaration_kind="swelling_index",
    )
    assert bentonite_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_bentonite_kind": {"sodium": 1, "calcium": 1},
        "bulk_bag_count": 960,
        "freight_cents": 10320000,
        "bentonite_swelling_assay_by_state": {"passed": 3, "failed": 1},
        "bentonite_swelling_assay_pass_bp": 7500,
        "activated_clay_grams": 86400000,
        "activated_clay_grams_by_pit_name": {"Milos bentonite pit": 86400000},
        "bentonite_export_declaration_by_declaration_kind": {"swelling_index": 1},
    }


def test_perlite_logistics_health_exact(engine: Engine, seed, pair, walker) -> None:
    pid = pair(
        "perlite_consignment",
        {
            "reference": "PER-356-H1",
            "perlite_kind": "expanded_coarse",
            "product_kind": "growing_medium",
            "bulk_bag_count": 480,
            "freight_cents": 6840000,
        },
        {
            "reference": "PER-356-H2",
            "perlite_kind": "crude_ore",
            "product_kind": "growing_medium",
            "bulk_bag_count": 480,
            "freight_cents": 3420000,
        },
    )
    walk = walker("perlite_consignment", pid)
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "passed")
    walk("perlite_density_assay", "failed")
    walk("perlite_ore_lot", "expanded", ore_grams=19200000, mine_name="Yali perlite mine")
    seed(
        "perlite_export_declaration",
        perlite_consignment=pid,
        code="PERD-53-H1",
        declaration_kind="bulk_density",
    )
    assert perlite_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_perlite_kind": {"expanded_coarse": 1, "crude_ore": 1},
        "bulk_bag_count": 480,
        "freight_cents": 6840000,
        "perlite_density_assay_by_state": {"passed": 3, "failed": 1},
        "perlite_density_assay_pass_bp": 7500,
        "expanded_ore_grams": 19200000,
        "expanded_ore_grams_by_mine_name": {"Yali perlite mine": 19200000},
        "perlite_export_declaration_by_declaration_kind": {"bulk_density": 1},
    }
