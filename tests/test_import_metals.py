"""Import round-trips for the metals commodity areas."""

from conftest import ACTOR
from manifestline import porting
from manifestline.engine import Engine


def test_zinc_concentrate_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "zinc_concentrate_consignment",
        [
            {
                "reference": "ZNC-704",
                "concentrate_kind": "sphalerite",
                "destination_kind": "smelter",
                "bag_count": 1440,
                "freight_cents": 1845000,
                "ship_on": "2029-09-19",
            },
            {
                "reference": "ZNC-704-BAD",
                "concentrate_kind": "sphalerite",
                "destination_kind": "smelter",
                "bag_count": 1440,
                "freight_cents": "not-a-number",
                "ship_on": "2029-09-19",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "zinc_concentrate_consignment")
    assert rows[0]["reference"] == "ZNC-704"
    assert rows[0]["freight_cents"] == 1845000
    again = porting.import_rows(
        engine,
        ACTOR,
        "zinc_concentrate_consignment",
        [
            {
                "reference": "ZNC-704",
                "concentrate_kind": "sphalerite",
                "destination_kind": "smelter",
                "bag_count": 1440,
                "freight_cents": 1845000,
                "ship_on": "2029-09-19",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_lead_concentrate_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "lead_concentrate_consignment",
        [
            {
                "reference": "PBC-704",
                "concentrate_kind": "silver_bearing",
                "destination_kind": "primary_smelter",
                "bag_count": 1080,
                "freight_cents": 1598000,
                "ship_on": "2029-10-17",
            },
            {
                "reference": "PBC-704-BAD",
                "concentrate_kind": "silver_bearing",
                "destination_kind": "primary_smelter",
                "bag_count": 1080,
                "freight_cents": "not-a-number",
                "ship_on": "2029-10-17",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "lead_concentrate_consignment")
    assert rows[0]["reference"] == "PBC-704"
    assert rows[0]["freight_cents"] == 1598000
    again = porting.import_rows(
        engine,
        ACTOR,
        "lead_concentrate_consignment",
        [
            {
                "reference": "PBC-704",
                "concentrate_kind": "silver_bearing",
                "destination_kind": "primary_smelter",
                "bag_count": 1080,
                "freight_cents": 1598000,
                "ship_on": "2029-10-17",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_tin_concentrate_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "tin_concentrate_consignment",
        [
            {
                "reference": "SNC-704",
                "concentrate_kind": "cassiterite",
                "destination_kind": "smelter",
                "drum_count": 720,
                "freight_cents": 1246000,
                "ship_on": "2029-08-21",
            },
            {
                "reference": "SNC-704-BAD",
                "concentrate_kind": "cassiterite",
                "destination_kind": "smelter",
                "drum_count": 720,
                "freight_cents": "not-a-number",
                "ship_on": "2029-08-21",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "tin_concentrate_consignment")
    assert rows[0]["reference"] == "SNC-704"
    assert rows[0]["freight_cents"] == 1246000
    again = porting.import_rows(
        engine,
        ACTOR,
        "tin_concentrate_consignment",
        [
            {
                "reference": "SNC-704",
                "concentrate_kind": "cassiterite",
                "destination_kind": "smelter",
                "drum_count": 720,
                "freight_cents": 1246000,
                "ship_on": "2029-08-21",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_cobalt_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "cobalt_consignment",
        [
            {
                "reference": "COB-704",
                "product_kind": "cobalt_hydroxide",
                "destination_kind": "battery_precursor_plant",
                "drum_count": 640,
                "freight_cents": 2134000,
                "ship_on": "2029-11-19",
            },
            {
                "reference": "COB-704-BAD",
                "product_kind": "cobalt_hydroxide",
                "destination_kind": "battery_precursor_plant",
                "drum_count": 640,
                "freight_cents": "not-a-number",
                "ship_on": "2029-11-19",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "cobalt_consignment")
    assert rows[0]["reference"] == "COB-704"
    assert rows[0]["freight_cents"] == 2134000
    again = porting.import_rows(
        engine,
        ACTOR,
        "cobalt_consignment",
        [
            {
                "reference": "COB-704",
                "product_kind": "cobalt_hydroxide",
                "destination_kind": "battery_precursor_plant",
                "drum_count": 640,
                "freight_cents": 2134000,
                "ship_on": "2029-11-19",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_tungsten_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "tungsten_consignment",
        [
            {
                "reference": "WOL-704",
                "concentrate_kind": "scheelite",
                "destination_kind": "apt_plant",
                "drum_count": 480,
                "freight_cents": 1728000,
                "ship_on": "2029-09-24",
            },
            {
                "reference": "WOL-704-BAD",
                "concentrate_kind": "scheelite",
                "destination_kind": "apt_plant",
                "drum_count": 480,
                "freight_cents": "not-a-number",
                "ship_on": "2029-09-24",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "tungsten_consignment")
    assert rows[0]["reference"] == "WOL-704"
    assert rows[0]["freight_cents"] == 1728000
    again = porting.import_rows(
        engine,
        ACTOR,
        "tungsten_consignment",
        [
            {
                "reference": "WOL-704",
                "concentrate_kind": "scheelite",
                "destination_kind": "apt_plant",
                "drum_count": 480,
                "freight_cents": 1728000,
                "ship_on": "2029-09-24",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_molybdenum_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "molybdenum_consignment",
        [
            {
                "reference": "MOL-704",
                "product_kind": "molybdenite_concentrate",
                "destination_kind": "roaster",
                "drum_count": 560,
                "freight_cents": 1492000,
                "ship_on": "2029-10-22",
            },
            {
                "reference": "MOL-704-BAD",
                "product_kind": "molybdenite_concentrate",
                "destination_kind": "roaster",
                "drum_count": 560,
                "freight_cents": "not-a-number",
                "ship_on": "2029-10-22",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "molybdenum_consignment")
    assert rows[0]["reference"] == "MOL-704"
    assert rows[0]["freight_cents"] == 1492000
    again = porting.import_rows(
        engine,
        ACTOR,
        "molybdenum_consignment",
        [
            {
                "reference": "MOL-704",
                "product_kind": "molybdenite_concentrate",
                "destination_kind": "roaster",
                "drum_count": 560,
                "freight_cents": 1492000,
                "ship_on": "2029-10-22",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_vanadium_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "vanadium_consignment",
        [
            {
                "reference": "VAN-704",
                "product_kind": "ferrovanadium",
                "destination_kind": "steel_mill",
                "drum_count": 600,
                "freight_cents": 1364000,
                "ship_on": "2029-11-24",
            },
            {
                "reference": "VAN-704-BAD",
                "product_kind": "ferrovanadium",
                "destination_kind": "steel_mill",
                "drum_count": 600,
                "freight_cents": "not-a-number",
                "ship_on": "2029-11-24",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "vanadium_consignment")
    assert rows[0]["reference"] == "VAN-704"
    assert rows[0]["freight_cents"] == 1364000
    again = porting.import_rows(
        engine,
        ACTOR,
        "vanadium_consignment",
        [
            {
                "reference": "VAN-704",
                "product_kind": "ferrovanadium",
                "destination_kind": "steel_mill",
                "drum_count": 600,
                "freight_cents": 1364000,
                "ship_on": "2029-11-24",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1
