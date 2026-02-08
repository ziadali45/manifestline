"""Import round-trips for the fibres commodity areas."""

from conftest import ACTOR
from manifestline import porting
from manifestline.engine import Engine


def test_tea_export_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "tea_consignment",
        [
            {
                "reference": "TEA-704",
                "leaf_kind": "assam",
                "pack_kind": "chest",
                "chest_count": 640,
                "freight_cents": 918000,
                "ship_on": "2029-04-18",
            },
            {
                "reference": "TEA-704-BAD",
                "leaf_kind": "assam",
                "pack_kind": "chest",
                "chest_count": 640,
                "freight_cents": "not-a-number",
                "ship_on": "2029-04-18",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "tea_consignment")
    assert rows[0]["reference"] == "TEA-704"
    assert rows[0]["freight_cents"] == 918000
    again = porting.import_rows(
        engine,
        ACTOR,
        "tea_consignment",
        [
            {
                "reference": "TEA-704",
                "leaf_kind": "assam",
                "pack_kind": "chest",
                "chest_count": 640,
                "freight_cents": 918000,
                "ship_on": "2029-04-18",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_sesame_seed_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "sesame_consignment",
        [
            {
                "reference": "SES-714",
                "seed_kind": "hulled",
                "grade_kind": "bakery_grade",
                "bag_count": 880,
                "freight_cents": 764000,
                "ship_on": "2029-05-20",
            },
            {
                "reference": "SES-714-BAD",
                "seed_kind": "hulled",
                "grade_kind": "bakery_grade",
                "bag_count": 880,
                "freight_cents": "not-a-number",
                "ship_on": "2029-05-20",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "sesame_consignment")
    assert rows[0]["reference"] == "SES-714"
    assert rows[0]["freight_cents"] == 764000
    again = porting.import_rows(
        engine,
        ACTOR,
        "sesame_consignment",
        [
            {
                "reference": "SES-714",
                "seed_kind": "hulled",
                "grade_kind": "bakery_grade",
                "bag_count": 880,
                "freight_cents": 764000,
                "ship_on": "2029-05-20",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_flax_fibre_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "flax_consignment",
        [
            {
                "reference": "FLX-724",
                "retting_kind": "dew_retted",
                "output_kind": "linen_yarn",
                "bale_count": 520,
                "freight_cents": 832000,
                "ship_on": "2029-08-21",
            },
            {
                "reference": "FLX-724-BAD",
                "retting_kind": "dew_retted",
                "output_kind": "linen_yarn",
                "bale_count": 520,
                "freight_cents": "not-a-number",
                "ship_on": "2029-08-21",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "flax_consignment")
    assert rows[0]["reference"] == "FLX-724"
    assert rows[0]["freight_cents"] == 832000
    again = porting.import_rows(
        engine,
        ACTOR,
        "flax_consignment",
        [
            {
                "reference": "FLX-724",
                "retting_kind": "dew_retted",
                "output_kind": "linen_yarn",
                "bale_count": 520,
                "freight_cents": 832000,
                "ship_on": "2029-08-21",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_hemp_fibre_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "hemp_consignment",
        [
            {
                "reference": "HMP-734",
                "cultivar_kind": "futura_75",
                "output_kind": "insulation_batt",
                "bale_count": 460,
                "freight_cents": 796000,
                "ship_on": "2029-09-24",
            },
            {
                "reference": "HMP-734-BAD",
                "cultivar_kind": "futura_75",
                "output_kind": "insulation_batt",
                "bale_count": 460,
                "freight_cents": "not-a-number",
                "ship_on": "2029-09-24",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "hemp_consignment")
    assert rows[0]["reference"] == "HMP-734"
    assert rows[0]["freight_cents"] == 796000
    again = porting.import_rows(
        engine,
        ACTOR,
        "hemp_consignment",
        [
            {
                "reference": "HMP-734",
                "cultivar_kind": "futura_75",
                "output_kind": "insulation_batt",
                "bale_count": 460,
                "freight_cents": 796000,
                "ship_on": "2029-09-24",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_sisal_fibre_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "sisal_consignment",
        [
            {
                "reference": "SIS-744",
                "grade_kind": "ug",
                "output_kind": "baler_twine",
                "bale_count": 610,
                "freight_cents": 884000,
                "ship_on": "2029-10-26",
            },
            {
                "reference": "SIS-744-BAD",
                "grade_kind": "ug",
                "output_kind": "baler_twine",
                "bale_count": 610,
                "freight_cents": "not-a-number",
                "ship_on": "2029-10-26",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "sisal_consignment")
    assert rows[0]["reference"] == "SIS-744"
    assert rows[0]["freight_cents"] == 884000
    again = porting.import_rows(
        engine,
        ACTOR,
        "sisal_consignment",
        [
            {
                "reference": "SIS-744",
                "grade_kind": "ug",
                "output_kind": "baler_twine",
                "bale_count": 610,
                "freight_cents": 884000,
                "ship_on": "2029-10-26",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_coir_fibre_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "coir_consignment",
        [
            {
                "reference": "COI-754",
                "coir_kind": "brown",
                "output_kind": "growing_medium",
                "bale_count": 540,
                "freight_cents": 812000,
                "ship_on": "2029-11-27",
            },
            {
                "reference": "COI-754-BAD",
                "coir_kind": "brown",
                "output_kind": "growing_medium",
                "bale_count": 540,
                "freight_cents": "not-a-number",
                "ship_on": "2029-11-27",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "coir_consignment")
    assert rows[0]["reference"] == "COI-754"
    assert rows[0]["freight_cents"] == 812000
    again = porting.import_rows(
        engine,
        ACTOR,
        "coir_consignment",
        [
            {
                "reference": "COI-754",
                "coir_kind": "brown",
                "output_kind": "growing_medium",
                "bale_count": 540,
                "freight_cents": 812000,
                "ship_on": "2029-11-27",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_ramie_fibre_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "ramie_consignment",
        [
            {
                "reference": "RAM-764",
                "cultivar_kind": "zhongzhu",
                "output_kind": "spinning_fibre",
                "bale_count": 380,
                "freight_cents": 698000,
                "ship_on": "2029-12-28",
            },
            {
                "reference": "RAM-764-BAD",
                "cultivar_kind": "zhongzhu",
                "output_kind": "spinning_fibre",
                "bale_count": 380,
                "freight_cents": "not-a-number",
                "ship_on": "2029-12-28",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "ramie_consignment")
    assert rows[0]["reference"] == "RAM-764"
    assert rows[0]["freight_cents"] == 698000
    again = porting.import_rows(
        engine,
        ACTOR,
        "ramie_consignment",
        [
            {
                "reference": "RAM-764",
                "cultivar_kind": "zhongzhu",
                "output_kind": "spinning_fibre",
                "bale_count": 380,
                "freight_cents": 698000,
                "ship_on": "2029-12-28",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1
