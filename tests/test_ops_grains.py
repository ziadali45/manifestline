"""Diary, search and export outcomes for the grains commodity areas."""

from datetime import date, timedelta

from conftest import ACTOR
from manifestline import diary, porting, search
from manifestline.engine import Engine


def test_quinoa_export_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "quinoa_consignment",
        **{
            "reference": "QNO-731",
            "seed_kind": "tricolor",
            "pack_kind": "retail_pouch",
            "bag_count": 2400,
            "freight_cents": 1845000,
            "ship_on": "2030-04-18",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-04-18") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "quinoa_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "QNO-731")
    assert found["total"] == 1
    assert found["results"]["quinoa_consignment"]["records"][0]["reference"] == "QNO-731"
    exported = porting.export_entity(engine, ACTOR, "quinoa_consignment")
    assert exported["entity"] == "quinoa_consignment"
    assert exported["records"][0]["reference"] == "QNO-731"
    assert exported["records"][0]["freight_cents"] == 1845000


def test_lentil_trade_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "lentil_consignment",
        **{
            "reference": "LEN-742",
            "lentil_kind": "green",
            "pack_kind": "bulk_bag",
            "bag_count": 3600,
            "freight_cents": 1498000,
            "ship_on": "2030-05-22",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-05-22") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "lentil_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "LEN-742")
    assert found["total"] == 1
    assert found["results"]["lentil_consignment"]["records"][0]["reference"] == "LEN-742"
    exported = porting.export_entity(engine, ACTOR, "lentil_consignment")
    assert exported["entity"] == "lentil_consignment"
    assert exported["records"][0]["reference"] == "LEN-742"
    assert exported["records"][0]["freight_cents"] == 1498000


def test_chickpea_trade_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "chickpea_consignment",
        **{
            "reference": "CHK-753",
            "chickpea_kind": "kabuli",
            "pack_kind": "retail_pouch",
            "bag_count": 2800,
            "freight_cents": 1326000,
            "ship_on": "2030-06-14",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-06-14") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "chickpea_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "CHK-753")
    assert found["total"] == 1
    assert found["results"]["chickpea_consignment"]["records"][0]["reference"] == "CHK-753"
    exported = porting.export_entity(engine, ACTOR, "chickpea_consignment")
    assert exported["entity"] == "chickpea_consignment"
    assert exported["records"][0]["reference"] == "CHK-753"
    assert exported["records"][0]["freight_cents"] == 1326000


def test_soybean_trade_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "soybean_consignment",
        **{
            "reference": "SOY-764",
            "soybean_kind": "high_protein",
            "format_kind": "container_bag",
            "bag_count": 5200,
            "freight_cents": 2174000,
            "ship_on": "2030-07-09",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-07-09") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "soybean_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "SOY-764")
    assert found["total"] == 1
    assert found["results"]["soybean_consignment"]["records"][0]["reference"] == "SOY-764"
    exported = porting.export_entity(engine, ACTOR, "soybean_consignment")
    assert exported["entity"] == "soybean_consignment"
    assert exported["records"][0]["reference"] == "SOY-764"
    assert exported["records"][0]["freight_cents"] == 2174000


def test_maize_export_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "maize_export_shipment",
        **{
            "reference": "MAI-775",
            "maize_kind": "yellow",
            "grade_class": "grade_two",
            "wagon_count": 420,
            "freight_cents": 2860000,
            "ship_on": "2030-08-21",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-08-21") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "maize_export_shipment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "MAI-775")
    assert found["total"] == 1
    assert found["results"]["maize_export_shipment"]["records"][0]["reference"] == "MAI-775"
    exported = porting.export_entity(engine, ACTOR, "maize_export_shipment")
    assert exported["entity"] == "maize_export_shipment"
    assert exported["records"][0]["reference"] == "MAI-775"
    assert exported["records"][0]["freight_cents"] == 2860000


def test_sorghum_trade_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "sorghum_consignment",
        **{
            "reference": "SOR-786",
            "sorghum_kind": "white",
            "pack_kind": "bulk_bag",
            "bag_count": 3000,
            "freight_cents": 1142000,
            "ship_on": "2030-09-17",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-09-17") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "sorghum_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "SOR-786")
    assert found["total"] == 1
    assert found["results"]["sorghum_consignment"]["records"][0]["reference"] == "SOR-786"
    exported = porting.export_entity(engine, ACTOR, "sorghum_consignment")
    assert exported["entity"] == "sorghum_consignment"
    assert exported["records"][0]["reference"] == "SOR-786"
    assert exported["records"][0]["freight_cents"] == 1142000


def test_millet_trade_logistics_diary_search_export(engine: Engine, seed) -> None:
    row = seed(
        "millet_consignment",
        **{
            "reference": "MIL-797",
            "millet_kind": "pearl",
            "pack_kind": "flour_bag",
            "bag_count": 2200,
            "freight_cents": 986000,
            "ship_on": "2030-10-15",
        },
    )
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat("2030-10-15") - timedelta(days=10),
        horizon_days=30,
    )
    assert any(
        entry["entity"] == "millet_consignment" and entry["id"] == row["id"] for entry in entries
    )
    found = search.search(engine, ACTOR, "MIL-797")
    assert found["total"] == 1
    assert found["results"]["millet_consignment"]["records"][0]["reference"] == "MIL-797"
    exported = porting.export_entity(engine, ACTOR, "millet_consignment")
    assert exported["entity"] == "millet_consignment"
    assert exported["records"][0]["reference"] == "MIL-797"
    assert exported["records"][0]["freight_cents"] == 986000
