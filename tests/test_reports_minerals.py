"""Exact report outcomes for the minerals commodity areas."""

from conftest import ACTOR, seed_pair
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


def test_slate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "slate_consignment",
        {
            "reference": "SLT-704-R1",
            "slate_kind": "roofing",
            "finish_kind": "natural_cleft",
            "freight_cents": 9840000,
        },
        {
            "reference": "SLT-704-R2",
            "slate_kind": "flooring",
            "finish_kind": "natural_cleft",
            "freight_cents": 4920000,
        },
    )
    child = seed(
        "slate_block_lot",
        slate_consignment=pid,
        **{
            "code": "SLTL-17-R1",
            "quarry_name": "Penrhyn slate quarry",
            "crate_count": 640,
            "block_grams": 118400000,
            "lot_cents": 486000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "slate_block_lot", child["id"], "graded")
    engine.transition(ACTOR, "slate_block_lot", child["id"], "split")
    engine.transition(ACTOR, "slate_block_lot", child["id"], "trimmed")
    seed(
        "slate_flexural_assay",
        slate_consignment=pid,
        **{
            "code": "SLTA-35-R1",
            "water_absorption_bp": 42,
            "delamination_bp": 18,
            "sample_count": 28,
            "assay_cents": 39000,
            "tested_on": "2029-08-28",
        },
    )
    assert slate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "slate_block_lot_by_quarry_name": {"Penrhyn slate quarry": 1},
        "slate_flexural_assay_by_state": {"sampled": 1},
    }
    assert slate_logistics_by_slate_kind(engine, ACTOR) == {
        "freight_cents_by_slate_kind": {"roofing": 9840000},
        "freight_total_cents": 14760000,
        "freight_known": 2,
    }
    assert slate_logistics_block_lot_costs(engine, ACTOR) == {
        "trimmed_slate_block_lot_totals": {"lot_cents": 486000, "crate_count": 640},
        "assay_cents_by_state": {"sampled": 39000},
    }


def test_limestone_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "limestone_consignment",
        {
            "reference": "LIM-812-R1",
            "limestone_kind": "high_calcium",
            "product_kind": "cement_feed",
            "freight_cents": 12750000,
        },
        {
            "reference": "LIM-812-R2",
            "limestone_kind": "dolomitic",
            "product_kind": "cement_feed",
            "freight_cents": 6375000,
        },
    )
    child = seed(
        "limestone_quarry_lot",
        limestone_consignment=pid,
        **{
            "code": "LIML-17-R1",
            "quarry_name": "Buxton limestone quarry",
            "wagon_count": 240,
            "stone_grams": 158400000,
            "lot_cents": 612000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "limestone_quarry_lot", child["id"], "graded")
    engine.transition(ACTOR, "limestone_quarry_lot", child["id"], "crushed")
    engine.transition(ACTOR, "limestone_quarry_lot", child["id"], "screened")
    seed(
        "limestone_purity_assay",
        limestone_consignment=pid,
        **{
            "code": "LIMA-35-R1",
            "calcium_carbonate_bp": 9640,
            "silica_bp": 210,
            "sample_count": 28,
            "assay_cents": 44000,
            "tested_on": "2029-08-28",
        },
    )
    assert limestone_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "limestone_quarry_lot_by_quarry_name": {"Buxton limestone quarry": 1},
        "limestone_purity_assay_by_state": {"sampled": 1},
    }
    assert limestone_logistics_by_limestone_kind(engine, ACTOR) == {
        "freight_cents_by_limestone_kind": {"high_calcium": 12750000},
        "freight_total_cents": 19125000,
        "freight_known": 2,
    }
    assert limestone_logistics_quarry_lot_costs(engine, ACTOR) == {
        "screened_limestone_quarry_lot_totals": {"lot_cents": 612000, "wagon_count": 240},
        "assay_cents_by_state": {"sampled": 44000},
    }


def test_silica_sand_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "silica_sand_consignment",
        {
            "reference": "SIL-633-R1",
            "sand_kind": "glass",
            "grade_kind": "fine",
            "freight_cents": 8640000,
        },
        {
            "reference": "SIL-633-R2",
            "sand_kind": "frac",
            "grade_kind": "fine",
            "freight_cents": 4320000,
        },
    )
    child = seed(
        "silica_sand_pit_lot",
        silica_sand_consignment=pid,
        **{
            "code": "SILL-17-R1",
            "pit_name": "Kings Lynn silica pit",
            "bulk_bag_count": 880,
            "sand_grams": 79200000,
            "lot_cents": 352000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "silica_sand_pit_lot", child["id"], "graded")
    engine.transition(ACTOR, "silica_sand_pit_lot", child["id"], "washed")
    engine.transition(ACTOR, "silica_sand_pit_lot", child["id"], "dried")
    seed(
        "silica_sand_purity_assay",
        silica_sand_consignment=pid,
        **{
            "code": "SILA-35-R1",
            "silica_bp": 9940,
            "iron_oxide_bp": 38,
            "sample_count": 28,
            "assay_cents": 41000,
            "tested_on": "2029-08-28",
        },
    )
    assert silica_sand_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "silica_sand_pit_lot_by_pit_name": {"Kings Lynn silica pit": 1},
        "silica_sand_purity_assay_by_state": {"sampled": 1},
    }
    assert silica_sand_logistics_by_sand_kind(engine, ACTOR) == {
        "freight_cents_by_sand_kind": {"glass": 8640000},
        "freight_total_cents": 12960000,
        "freight_known": 2,
    }
    assert silica_sand_logistics_pit_lot_costs(engine, ACTOR) == {
        "dried_silica_sand_pit_lot_totals": {"lot_cents": 352000, "bulk_bag_count": 880},
        "assay_cents_by_state": {"sampled": 41000},
    }


def test_feldspar_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "feldspar_consignment",
        {
            "reference": "FEL-518-R1",
            "feldspar_kind": "potash",
            "product_kind": "ceramic_glaze",
            "freight_cents": 7920000,
        },
        {
            "reference": "FEL-518-R2",
            "feldspar_kind": "soda",
            "product_kind": "ceramic_glaze",
            "freight_cents": 3960000,
        },
    )
    child = seed(
        "feldspar_ore_lot",
        feldspar_consignment=pid,
        **{
            "code": "FELL-17-R1",
            "mine_name": "Milas feldspar mine",
            "bulk_bag_count": 560,
            "ore_grams": 50400000,
            "lot_cents": 418000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "feldspar_ore_lot", child["id"], "graded")
    engine.transition(ACTOR, "feldspar_ore_lot", child["id"], "beneficiated")
    engine.transition(ACTOR, "feldspar_ore_lot", child["id"], "milled")
    seed(
        "feldspar_alkali_assay",
        feldspar_consignment=pid,
        **{
            "code": "FELA-35-R1",
            "potash_bp": 1080,
            "soda_bp": 320,
            "sample_count": 28,
            "assay_cents": 46000,
            "tested_on": "2029-08-28",
        },
    )
    assert feldspar_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "feldspar_ore_lot_by_mine_name": {"Milas feldspar mine": 1},
        "feldspar_alkali_assay_by_state": {"sampled": 1},
    }
    assert feldspar_logistics_by_feldspar_kind(engine, ACTOR) == {
        "freight_cents_by_feldspar_kind": {"potash": 7920000},
        "freight_total_cents": 11880000,
        "freight_known": 2,
    }
    assert feldspar_logistics_ore_lot_costs(engine, ACTOR) == {
        "milled_feldspar_ore_lot_totals": {"lot_cents": 418000, "bulk_bag_count": 560},
        "assay_cents_by_state": {"sampled": 46000},
    }


def test_kaolin_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "kaolin_consignment",
        {
            "reference": "KAO-441-R1",
            "kaolin_kind": "china_clay",
            "product_kind": "paper_coating",
            "freight_cents": 9180000,
        },
        {
            "reference": "KAO-441-R2",
            "kaolin_kind": "ball_clay",
            "product_kind": "paper_coating",
            "freight_cents": 4590000,
        },
    )
    child = seed(
        "kaolin_pit_lot",
        kaolin_consignment=pid,
        **{
            "code": "KAOL-17-R1",
            "pit_name": "St Austell kaolin pit",
            "pallet_count": 720,
            "clay_grams": 64800000,
            "lot_cents": 534000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "kaolin_pit_lot", child["id"], "graded")
    engine.transition(ACTOR, "kaolin_pit_lot", child["id"], "blunged")
    engine.transition(ACTOR, "kaolin_pit_lot", child["id"], "refined")
    seed(
        "kaolin_brightness_assay",
        kaolin_consignment=pid,
        **{
            "code": "KAOA-35-R1",
            "brightness_bp": 8620,
            "grit_bp": 46,
            "sample_count": 28,
            "assay_cents": 43000,
            "tested_on": "2029-08-28",
        },
    )
    assert kaolin_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "kaolin_pit_lot_by_pit_name": {"St Austell kaolin pit": 1},
        "kaolin_brightness_assay_by_state": {"sampled": 1},
    }
    assert kaolin_logistics_by_kaolin_kind(engine, ACTOR) == {
        "freight_cents_by_kaolin_kind": {"china_clay": 9180000},
        "freight_total_cents": 13770000,
        "freight_known": 2,
    }
    assert kaolin_logistics_pit_lot_costs(engine, ACTOR) == {
        "refined_kaolin_pit_lot_totals": {"lot_cents": 534000, "pallet_count": 720},
        "assay_cents_by_state": {"sampled": 43000},
    }


def test_bentonite_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "bentonite_consignment",
        {
            "reference": "BEN-927-R1",
            "bentonite_kind": "sodium",
            "product_kind": "drilling_mud",
            "freight_cents": 10320000,
        },
        {
            "reference": "BEN-927-R2",
            "bentonite_kind": "calcium",
            "product_kind": "drilling_mud",
            "freight_cents": 5160000,
        },
    )
    child = seed(
        "bentonite_pit_lot",
        bentonite_consignment=pid,
        **{
            "code": "BENL-17-R1",
            "pit_name": "Milos bentonite pit",
            "bulk_bag_count": 960,
            "clay_grams": 86400000,
            "lot_cents": 396000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "bentonite_pit_lot", child["id"], "graded")
    engine.transition(ACTOR, "bentonite_pit_lot", child["id"], "dried")
    engine.transition(ACTOR, "bentonite_pit_lot", child["id"], "activated")
    seed(
        "bentonite_swelling_assay",
        bentonite_consignment=pid,
        **{
            "code": "BENA-35-R1",
            "swelling_bp": 2840,
            "moisture_bp": 1120,
            "sample_count": 28,
            "assay_cents": 38000,
            "tested_on": "2029-08-28",
        },
    )
    assert bentonite_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "bentonite_pit_lot_by_pit_name": {"Milos bentonite pit": 1},
        "bentonite_swelling_assay_by_state": {"sampled": 1},
    }
    assert bentonite_logistics_by_bentonite_kind(engine, ACTOR) == {
        "freight_cents_by_bentonite_kind": {"sodium": 10320000},
        "freight_total_cents": 15480000,
        "freight_known": 2,
    }
    assert bentonite_logistics_pit_lot_costs(engine, ACTOR) == {
        "activated_bentonite_pit_lot_totals": {"lot_cents": 396000, "bulk_bag_count": 960},
        "assay_cents_by_state": {"sampled": 38000},
    }


def test_perlite_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "perlite_consignment",
        {
            "reference": "PER-356-R1",
            "perlite_kind": "expanded_coarse",
            "product_kind": "growing_medium",
            "freight_cents": 6840000,
        },
        {
            "reference": "PER-356-R2",
            "perlite_kind": "crude_ore",
            "product_kind": "growing_medium",
            "freight_cents": 3420000,
        },
    )
    child = seed(
        "perlite_ore_lot",
        perlite_consignment=pid,
        **{
            "code": "PERL-17-R1",
            "mine_name": "Yali perlite mine",
            "bulk_bag_count": 480,
            "ore_grams": 19200000,
            "lot_cents": 288000,
            "received_on": "2029-08-21",
        },
    )
    engine.transition(ACTOR, "perlite_ore_lot", child["id"], "graded")
    engine.transition(ACTOR, "perlite_ore_lot", child["id"], "crushed")
    engine.transition(ACTOR, "perlite_ore_lot", child["id"], "expanded")
    seed(
        "perlite_density_assay",
        perlite_consignment=pid,
        **{
            "code": "PERA-35-R1",
            "expansion_ratio_bp": 1640,
            "moisture_bp": 86,
            "sample_count": 28,
            "assay_cents": 34000,
            "tested_on": "2029-08-28",
        },
    )
    assert perlite_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "perlite_ore_lot_by_mine_name": {"Yali perlite mine": 1},
        "perlite_density_assay_by_state": {"sampled": 1},
    }
    assert perlite_logistics_by_perlite_kind(engine, ACTOR) == {
        "freight_cents_by_perlite_kind": {"expanded_coarse": 6840000},
        "freight_total_cents": 10260000,
        "freight_known": 2,
    }
    assert perlite_logistics_ore_lot_costs(engine, ACTOR) == {
        "expanded_perlite_ore_lot_totals": {"lot_cents": 288000, "bulk_bag_count": 480},
        "assay_cents_by_state": {"sampled": 34000},
    }
