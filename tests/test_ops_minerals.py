"""Diary, search and export outcomes for the minerals commodity areas."""

from datetime import date, timedelta

from conftest import ACTOR
from manifestline import diary, porting, search
from manifestline.engine import Engine


def test_slate_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "slate_consignment",
        **{
            "reference": "SLT-704",
            "slate_kind": "roofing",
            "finish_kind": "natural_cleft",
            "crate_count": 640,
            "freight_cents": 9840000,
            "ship_on": "2029-09-19",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-09-19") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "slate_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "SLT-704")
    assert found["total"] == 1
    assert found["results"]["slate_consignment"]["records"][0]["reference"] == "SLT-704"
    exported = porting.export_entity(engine, ACTOR, "slate_consignment")
    assert exported["entity"] == "slate_consignment"
    assert exported["records"][0]["reference"] == "SLT-704"
    assert exported["records"][0]["freight_cents"] == 9840000


def test_limestone_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "limestone_consignment",
        **{
            "reference": "LIM-812",
            "limestone_kind": "high_calcium",
            "product_kind": "cement_feed",
            "wagon_count": 240,
            "freight_cents": 12750000,
            "ship_on": "2029-10-02",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-10-02") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "limestone_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "LIM-812")
    assert found["total"] == 1
    assert found["results"]["limestone_consignment"]["records"][0]["reference"] == "LIM-812"
    exported = porting.export_entity(engine, ACTOR, "limestone_consignment")
    assert exported["entity"] == "limestone_consignment"
    assert exported["records"][0]["reference"] == "LIM-812"
    assert exported["records"][0]["freight_cents"] == 12750000


def test_silica_sand_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "silica_sand_consignment",
        **{
            "reference": "SIL-633",
            "sand_kind": "glass",
            "grade_kind": "fine",
            "bulk_bag_count": 880,
            "freight_cents": 8640000,
            "ship_on": "2029-08-27",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-08-27") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "silica_sand_consignment" and entry["id"] == row["id"]
        for entry in entries
    )
    found = search.search(engine, ACTOR, "SIL-633")
    assert found["total"] == 1
    assert found["results"]["silica_sand_consignment"]["records"][0]["reference"] == "SIL-633"
    exported = porting.export_entity(engine, ACTOR, "silica_sand_consignment")
    assert exported["entity"] == "silica_sand_consignment"
    assert exported["records"][0]["reference"] == "SIL-633"
    assert exported["records"][0]["freight_cents"] == 8640000


def test_feldspar_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "feldspar_consignment",
        **{
            "reference": "FEL-518",
            "feldspar_kind": "potash",
            "product_kind": "ceramic_glaze",
            "bulk_bag_count": 560,
            "freight_cents": 7920000,
            "ship_on": "2029-11-08",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-11-08") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "feldspar_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "FEL-518")
    assert found["total"] == 1
    assert found["results"]["feldspar_consignment"]["records"][0]["reference"] == "FEL-518"
    exported = porting.export_entity(engine, ACTOR, "feldspar_consignment")
    assert exported["entity"] == "feldspar_consignment"
    assert exported["records"][0]["reference"] == "FEL-518"
    assert exported["records"][0]["freight_cents"] == 7920000


def test_kaolin_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "kaolin_consignment",
        **{
            "reference": "KAO-441",
            "kaolin_kind": "china_clay",
            "product_kind": "paper_coating",
            "pallet_count": 720,
            "freight_cents": 9180000,
            "ship_on": "2029-07-23",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-07-23") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "kaolin_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "KAO-441")
    assert found["total"] == 1
    assert found["results"]["kaolin_consignment"]["records"][0]["reference"] == "KAO-441"
    exported = porting.export_entity(engine, ACTOR, "kaolin_consignment")
    assert exported["entity"] == "kaolin_consignment"
    assert exported["records"][0]["reference"] == "KAO-441"
    assert exported["records"][0]["freight_cents"] == 9180000


def test_bentonite_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "bentonite_consignment",
        **{
            "reference": "BEN-927",
            "bentonite_kind": "sodium",
            "product_kind": "drilling_mud",
            "bulk_bag_count": 960,
            "freight_cents": 10320000,
            "ship_on": "2029-12-03",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-12-03") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "bentonite_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "BEN-927")
    assert found["total"] == 1
    assert found["results"]["bentonite_consignment"]["records"][0]["reference"] == "BEN-927"
    exported = porting.export_entity(engine, ACTOR, "bentonite_consignment")
    assert exported["entity"] == "bentonite_consignment"
    assert exported["records"][0]["reference"] == "BEN-927"
    assert exported["records"][0]["freight_cents"] == 10320000


def test_perlite_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "perlite_consignment",
        **{
            "reference": "PER-356",
            "perlite_kind": "expanded_coarse",
            "product_kind": "growing_medium",
            "bulk_bag_count": 480,
            "freight_cents": 6840000,
            "ship_on": "2029-06-17",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-06-17") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "perlite_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "PER-356")
    assert found["total"] == 1
    assert found["results"]["perlite_consignment"]["records"][0]["reference"] == "PER-356"
    exported = porting.export_entity(engine, ACTOR, "perlite_consignment")
    assert exported["entity"] == "perlite_consignment"
    assert exported["records"][0]["reference"] == "PER-356"
    assert exported["records"][0]["freight_cents"] == 6840000
