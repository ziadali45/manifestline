"""Diary, search and export outcomes for the metals commodity areas."""

from datetime import date, timedelta

from conftest import ACTOR
from manifestline import diary, porting, search
from manifestline.engine import Engine


def test_zinc_concentrate_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "zinc_concentrate_consignment",
        **{
            "reference": "ZNC-704",
            "concentrate_kind": "sphalerite",
            "destination_kind": "smelter",
            "bag_count": 1440,
            "freight_cents": 1845000,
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
        entry["entity"] == "zinc_concentrate_consignment" and entry["id"] == row["id"]
        for entry in entries
    )
    found = search.search(engine, ACTOR, "ZNC-704")
    assert found["total"] == 1
    assert found["results"]["zinc_concentrate_consignment"]["records"][0]["reference"] == "ZNC-704"
    exported = porting.export_entity(engine, ACTOR, "zinc_concentrate_consignment")
    assert exported["entity"] == "zinc_concentrate_consignment"
    assert exported["records"][0]["reference"] == "ZNC-704"
    assert exported["records"][0]["freight_cents"] == 1845000


def test_lead_concentrate_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "lead_concentrate_consignment",
        **{
            "reference": "PBC-704",
            "concentrate_kind": "silver_bearing",
            "destination_kind": "primary_smelter",
            "bag_count": 1080,
            "freight_cents": 1598000,
            "ship_on": "2029-10-17",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-10-17") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "lead_concentrate_consignment" and entry["id"] == row["id"]
        for entry in entries
    )
    found = search.search(engine, ACTOR, "PBC-704")
    assert found["total"] == 1
    assert found["results"]["lead_concentrate_consignment"]["records"][0]["reference"] == "PBC-704"
    exported = porting.export_entity(engine, ACTOR, "lead_concentrate_consignment")
    assert exported["entity"] == "lead_concentrate_consignment"
    assert exported["records"][0]["reference"] == "PBC-704"
    assert exported["records"][0]["freight_cents"] == 1598000


def test_tin_concentrate_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "tin_concentrate_consignment",
        **{
            "reference": "SNC-704",
            "concentrate_kind": "cassiterite",
            "destination_kind": "smelter",
            "drum_count": 720,
            "freight_cents": 1246000,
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
        entry["entity"] == "tin_concentrate_consignment" and entry["id"] == row["id"]
        for entry in entries
    )
    found = search.search(engine, ACTOR, "SNC-704")
    assert found["total"] == 1
    assert found["results"]["tin_concentrate_consignment"]["records"][0]["reference"] == "SNC-704"
    exported = porting.export_entity(engine, ACTOR, "tin_concentrate_consignment")
    assert exported["entity"] == "tin_concentrate_consignment"
    assert exported["records"][0]["reference"] == "SNC-704"
    assert exported["records"][0]["freight_cents"] == 1246000


def test_cobalt_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "cobalt_consignment",
        **{
            "reference": "COB-704",
            "product_kind": "cobalt_hydroxide",
            "destination_kind": "battery_precursor_plant",
            "drum_count": 640,
            "freight_cents": 2134000,
            "ship_on": "2029-11-19",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-11-19") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "cobalt_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "COB-704")
    assert found["total"] == 1
    assert found["results"]["cobalt_consignment"]["records"][0]["reference"] == "COB-704"
    exported = porting.export_entity(engine, ACTOR, "cobalt_consignment")
    assert exported["entity"] == "cobalt_consignment"
    assert exported["records"][0]["reference"] == "COB-704"
    assert exported["records"][0]["freight_cents"] == 2134000


def test_tungsten_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "tungsten_consignment",
        **{
            "reference": "WOL-704",
            "concentrate_kind": "scheelite",
            "destination_kind": "apt_plant",
            "drum_count": 480,
            "freight_cents": 1728000,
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
        entry["entity"] == "tungsten_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "WOL-704")
    assert found["total"] == 1
    assert found["results"]["tungsten_consignment"]["records"][0]["reference"] == "WOL-704"
    exported = porting.export_entity(engine, ACTOR, "tungsten_consignment")
    assert exported["entity"] == "tungsten_consignment"
    assert exported["records"][0]["reference"] == "WOL-704"
    assert exported["records"][0]["freight_cents"] == 1728000


def test_molybdenum_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "molybdenum_consignment",
        **{
            "reference": "MOL-704",
            "product_kind": "molybdenite_concentrate",
            "destination_kind": "roaster",
            "drum_count": 560,
            "freight_cents": 1492000,
            "ship_on": "2029-10-22",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-10-22") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "molybdenum_consignment" and entry["id"] == row["id"]
        for entry in entries
    )
    found = search.search(engine, ACTOR, "MOL-704")
    assert found["total"] == 1
    assert found["results"]["molybdenum_consignment"]["records"][0]["reference"] == "MOL-704"
    exported = porting.export_entity(engine, ACTOR, "molybdenum_consignment")
    assert exported["entity"] == "molybdenum_consignment"
    assert exported["records"][0]["reference"] == "MOL-704"
    assert exported["records"][0]["freight_cents"] == 1492000


def test_vanadium_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "vanadium_consignment",
        **{
            "reference": "VAN-704",
            "product_kind": "ferrovanadium",
            "destination_kind": "steel_mill",
            "drum_count": 600,
            "freight_cents": 1364000,
            "ship_on": "2029-11-24",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2029-11-24") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "vanadium_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "VAN-704")
    assert found["total"] == 1
    assert found["results"]["vanadium_consignment"]["records"][0]["reference"] == "VAN-704"
    exported = porting.export_entity(engine, ACTOR, "vanadium_consignment")
    assert exported["entity"] == "vanadium_consignment"
    assert exported["records"][0]["reference"] == "VAN-704"
    assert exported["records"][0]["freight_cents"] == 1364000
