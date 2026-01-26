"""Diary, search and export outcomes for the fibres commodity areas."""

from datetime import date, timedelta

from conftest import ACTOR
from manifestline import diary, porting, search
from manifestline.engine import Engine


def test_tea_export_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "tea_consignment",
        **{
            "reference": "TEA-704",
            "leaf_kind": "assam",
            "pack_kind": "chest",
            "chest_count": 640,
            "freight_cents": 918000,
            "ship_on": "2029-04-18",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-04-18") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "tea_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "TEA-704")
    assert found["total"] == 1
    assert found["results"]["tea_consignment"]["records"][0]["reference"] == "TEA-704"
    exported = porting.export_entity(engine, ACTOR, "tea_consignment")
    assert exported["entity"] == "tea_consignment"
    assert exported["records"][0]["reference"] == "TEA-704"
    assert exported["records"][0]["freight_cents"] == 918000


def test_sesame_seed_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "sesame_consignment",
        **{
            "reference": "SES-714",
            "seed_kind": "hulled",
            "grade_kind": "bakery_grade",
            "bag_count": 880,
            "freight_cents": 764000,
            "ship_on": "2029-05-20",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-05-20") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "sesame_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "SES-714")
    assert found["total"] == 1
    assert found["results"]["sesame_consignment"]["records"][0]["reference"] == "SES-714"
    exported = porting.export_entity(engine, ACTOR, "sesame_consignment")
    assert exported["entity"] == "sesame_consignment"
    assert exported["records"][0]["reference"] == "SES-714"
    assert exported["records"][0]["freight_cents"] == 764000


def test_flax_fibre_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "flax_consignment",
        **{
            "reference": "FLX-724",
            "retting_kind": "dew_retted",
            "output_kind": "linen_yarn",
            "bale_count": 520,
            "freight_cents": 832000,
            "ship_on": "2029-08-21",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-08-21") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "flax_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "FLX-724")
    assert found["total"] == 1
    assert found["results"]["flax_consignment"]["records"][0]["reference"] == "FLX-724"
    exported = porting.export_entity(engine, ACTOR, "flax_consignment")
    assert exported["entity"] == "flax_consignment"
    assert exported["records"][0]["reference"] == "FLX-724"
    assert exported["records"][0]["freight_cents"] == 832000


def test_hemp_fibre_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "hemp_consignment",
        **{
            "reference": "HMP-734",
            "cultivar_kind": "futura_75",
            "output_kind": "insulation_batt",
            "bale_count": 460,
            "freight_cents": 796000,
            "ship_on": "2029-09-24",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-09-24") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "hemp_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "HMP-734")
    assert found["total"] == 1
    assert found["results"]["hemp_consignment"]["records"][0]["reference"] == "HMP-734"
    exported = porting.export_entity(engine, ACTOR, "hemp_consignment")
    assert exported["entity"] == "hemp_consignment"
    assert exported["records"][0]["reference"] == "HMP-734"
    assert exported["records"][0]["freight_cents"] == 796000


def test_sisal_fibre_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "sisal_consignment",
        **{
            "reference": "SIS-744",
            "grade_kind": "ug",
            "output_kind": "baler_twine",
            "bale_count": 610,
            "freight_cents": 884000,
            "ship_on": "2029-10-26",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-10-26") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "sisal_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "SIS-744")
    assert found["total"] == 1
    assert found["results"]["sisal_consignment"]["records"][0]["reference"] == "SIS-744"
    exported = porting.export_entity(engine, ACTOR, "sisal_consignment")
    assert exported["entity"] == "sisal_consignment"
    assert exported["records"][0]["reference"] == "SIS-744"
    assert exported["records"][0]["freight_cents"] == 884000


def test_coir_fibre_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "coir_consignment",
        **{
            "reference": "COI-754",
            "coir_kind": "brown",
            "output_kind": "growing_medium",
            "bale_count": 540,
            "freight_cents": 812000,
            "ship_on": "2029-11-27",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-11-27") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "coir_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "COI-754")
    assert found["total"] == 1
    assert found["results"]["coir_consignment"]["records"][0]["reference"] == "COI-754"
    exported = porting.export_entity(engine, ACTOR, "coir_consignment")
    assert exported["entity"] == "coir_consignment"
    assert exported["records"][0]["reference"] == "COI-754"
    assert exported["records"][0]["freight_cents"] == 812000


def test_ramie_fibre_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "ramie_consignment",
        **{
            "reference": "RAM-764",
            "cultivar_kind": "zhongzhu",
            "output_kind": "spinning_fibre",
            "bale_count": 380,
            "freight_cents": 698000,
            "ship_on": "2029-12-28",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-12-28") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "ramie_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "RAM-764")
    assert found["total"] == 1
    assert found["results"]["ramie_consignment"]["records"][0]["reference"] == "RAM-764"
    exported = porting.export_entity(engine, ACTOR, "ramie_consignment")
    assert exported["entity"] == "ramie_consignment"
    assert exported["records"][0]["reference"] == "RAM-764"
    assert exported["records"][0]["freight_cents"] == 698000
