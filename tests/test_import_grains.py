"""Import round-trips for the grains commodity areas."""

from conftest import ACTOR
from manifestline import porting
from manifestline.engine import Engine


def test_quinoa_export_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "quinoa_consignment",
        [
            {
                "reference": "QNO-731",
                "seed_kind": "tricolor",
                "pack_kind": "retail_pouch",
                "bag_count": 2400,
                "freight_cents": 1845000,
                "ship_on": "2030-04-18",
            },
            {
                "reference": "QNO-731-BAD",
                "seed_kind": "tricolor",
                "pack_kind": "retail_pouch",
                "bag_count": 2400,
                "freight_cents": "not-a-number",
                "ship_on": "2030-04-18",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "quinoa_consignment")
    assert rows[0]["reference"] == "QNO-731"
    assert rows[0]["freight_cents"] == 1845000
    again = porting.import_rows(
        engine,
        ACTOR,
        "quinoa_consignment",
        [
            {
                "reference": "QNO-731",
                "seed_kind": "tricolor",
                "pack_kind": "retail_pouch",
                "bag_count": 2400,
                "freight_cents": 1845000,
                "ship_on": "2030-04-18",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_lentil_trade_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "lentil_consignment",
        [
            {
                "reference": "LEN-742",
                "lentil_kind": "green",
                "pack_kind": "bulk_bag",
                "bag_count": 3600,
                "freight_cents": 1498000,
                "ship_on": "2030-05-22",
            },
            {
                "reference": "LEN-742-BAD",
                "lentil_kind": "green",
                "pack_kind": "bulk_bag",
                "bag_count": 3600,
                "freight_cents": "not-a-number",
                "ship_on": "2030-05-22",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "lentil_consignment")
    assert rows[0]["reference"] == "LEN-742"
    assert rows[0]["freight_cents"] == 1498000
    again = porting.import_rows(
        engine,
        ACTOR,
        "lentil_consignment",
        [
            {
                "reference": "LEN-742",
                "lentil_kind": "green",
                "pack_kind": "bulk_bag",
                "bag_count": 3600,
                "freight_cents": 1498000,
                "ship_on": "2030-05-22",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_chickpea_trade_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "chickpea_consignment",
        [
            {
                "reference": "CHK-753",
                "chickpea_kind": "kabuli",
                "pack_kind": "retail_pouch",
                "bag_count": 2800,
                "freight_cents": 1326000,
                "ship_on": "2030-06-14",
            },
            {
                "reference": "CHK-753-BAD",
                "chickpea_kind": "kabuli",
                "pack_kind": "retail_pouch",
                "bag_count": 2800,
                "freight_cents": "not-a-number",
                "ship_on": "2030-06-14",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "chickpea_consignment")
    assert rows[0]["reference"] == "CHK-753"
    assert rows[0]["freight_cents"] == 1326000
    again = porting.import_rows(
        engine,
        ACTOR,
        "chickpea_consignment",
        [
            {
                "reference": "CHK-753",
                "chickpea_kind": "kabuli",
                "pack_kind": "retail_pouch",
                "bag_count": 2800,
                "freight_cents": 1326000,
                "ship_on": "2030-06-14",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_soybean_trade_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "soybean_consignment",
        [
            {
                "reference": "SOY-764",
                "soybean_kind": "high_protein",
                "format_kind": "container_bag",
                "bag_count": 5200,
                "freight_cents": 2174000,
                "ship_on": "2030-07-09",
            },
            {
                "reference": "SOY-764-BAD",
                "soybean_kind": "high_protein",
                "format_kind": "container_bag",
                "bag_count": 5200,
                "freight_cents": "not-a-number",
                "ship_on": "2030-07-09",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "soybean_consignment")
    assert rows[0]["reference"] == "SOY-764"
    assert rows[0]["freight_cents"] == 2174000
    again = porting.import_rows(
        engine,
        ACTOR,
        "soybean_consignment",
        [
            {
                "reference": "SOY-764",
                "soybean_kind": "high_protein",
                "format_kind": "container_bag",
                "bag_count": 5200,
                "freight_cents": 2174000,
                "ship_on": "2030-07-09",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_maize_export_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "maize_export_shipment",
        [
            {
                "reference": "MAI-775",
                "maize_kind": "yellow",
                "grade_class": "grade_two",
                "wagon_count": 420,
                "freight_cents": 2860000,
                "ship_on": "2030-08-21",
            },
            {
                "reference": "MAI-775-BAD",
                "maize_kind": "yellow",
                "grade_class": "grade_two",
                "wagon_count": 420,
                "freight_cents": "not-a-number",
                "ship_on": "2030-08-21",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "maize_export_shipment")
    assert rows[0]["reference"] == "MAI-775"
    assert rows[0]["freight_cents"] == 2860000
    again = porting.import_rows(
        engine,
        ACTOR,
        "maize_export_shipment",
        [
            {
                "reference": "MAI-775",
                "maize_kind": "yellow",
                "grade_class": "grade_two",
                "wagon_count": 420,
                "freight_cents": 2860000,
                "ship_on": "2030-08-21",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_sorghum_trade_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "sorghum_consignment",
        [
            {
                "reference": "SOR-786",
                "sorghum_kind": "white",
                "pack_kind": "bulk_bag",
                "bag_count": 3000,
                "freight_cents": 1142000,
                "ship_on": "2030-09-17",
            },
            {
                "reference": "SOR-786-BAD",
                "sorghum_kind": "white",
                "pack_kind": "bulk_bag",
                "bag_count": 3000,
                "freight_cents": "not-a-number",
                "ship_on": "2030-09-17",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "sorghum_consignment")
    assert rows[0]["reference"] == "SOR-786"
    assert rows[0]["freight_cents"] == 1142000
    again = porting.import_rows(
        engine,
        ACTOR,
        "sorghum_consignment",
        [
            {
                "reference": "SOR-786",
                "sorghum_kind": "white",
                "pack_kind": "bulk_bag",
                "bag_count": 3000,
                "freight_cents": 1142000,
                "ship_on": "2030-09-17",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_millet_trade_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "millet_consignment",
        [
            {
                "reference": "MIL-797",
                "millet_kind": "pearl",
                "pack_kind": "flour_bag",
                "bag_count": 2200,
                "freight_cents": 986000,
                "ship_on": "2030-10-15",
            },
            {
                "reference": "MIL-797-BAD",
                "millet_kind": "pearl",
                "pack_kind": "flour_bag",
                "bag_count": 2200,
                "freight_cents": "not-a-number",
                "ship_on": "2030-10-15",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "millet_consignment")
    assert rows[0]["reference"] == "MIL-797"
    assert rows[0]["freight_cents"] == 986000
    again = porting.import_rows(
        engine,
        ACTOR,
        "millet_consignment",
        [
            {
                "reference": "MIL-797",
                "millet_kind": "pearl",
                "pack_kind": "flour_bag",
                "bag_count": 2200,
                "freight_cents": 986000,
                "ship_on": "2030-10-15",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1
