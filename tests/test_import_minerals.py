"""Import round-trips for the minerals commodity areas."""

from conftest import ACTOR
from manifestline import porting
from manifestline.engine import Engine


def test_slate_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "slate_consignment",
        [
            {
                "reference": "SLT-704",
                "slate_kind": "roofing",
                "finish_kind": "natural_cleft",
                "crate_count": 640,
                "freight_cents": 9840000,
                "ship_on": "2029-09-19",
            },
            {
                "reference": "SLT-704-BAD",
                "slate_kind": "roofing",
                "finish_kind": "natural_cleft",
                "crate_count": 640,
                "freight_cents": "not-a-number",
                "ship_on": "2029-09-19",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "slate_consignment")
    assert rows[0]["reference"] == "SLT-704"
    assert rows[0]["freight_cents"] == 9840000
    again = porting.import_rows(
        engine,
        ACTOR,
        "slate_consignment",
        [
            {
                "reference": "SLT-704",
                "slate_kind": "roofing",
                "finish_kind": "natural_cleft",
                "crate_count": 640,
                "freight_cents": 9840000,
                "ship_on": "2029-09-19",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_limestone_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "limestone_consignment",
        [
            {
                "reference": "LIM-812",
                "limestone_kind": "high_calcium",
                "product_kind": "cement_feed",
                "wagon_count": 240,
                "freight_cents": 12750000,
                "ship_on": "2029-10-02",
            },
            {
                "reference": "LIM-812-BAD",
                "limestone_kind": "high_calcium",
                "product_kind": "cement_feed",
                "wagon_count": 240,
                "freight_cents": "not-a-number",
                "ship_on": "2029-10-02",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "limestone_consignment")
    assert rows[0]["reference"] == "LIM-812"
    assert rows[0]["freight_cents"] == 12750000
    again = porting.import_rows(
        engine,
        ACTOR,
        "limestone_consignment",
        [
            {
                "reference": "LIM-812",
                "limestone_kind": "high_calcium",
                "product_kind": "cement_feed",
                "wagon_count": 240,
                "freight_cents": 12750000,
                "ship_on": "2029-10-02",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_silica_sand_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "silica_sand_consignment",
        [
            {
                "reference": "SIL-633",
                "sand_kind": "glass",
                "grade_kind": "fine",
                "bulk_bag_count": 880,
                "freight_cents": 8640000,
                "ship_on": "2029-08-27",
            },
            {
                "reference": "SIL-633-BAD",
                "sand_kind": "glass",
                "grade_kind": "fine",
                "bulk_bag_count": 880,
                "freight_cents": "not-a-number",
                "ship_on": "2029-08-27",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "silica_sand_consignment")
    assert rows[0]["reference"] == "SIL-633"
    assert rows[0]["freight_cents"] == 8640000
    again = porting.import_rows(
        engine,
        ACTOR,
        "silica_sand_consignment",
        [
            {
                "reference": "SIL-633",
                "sand_kind": "glass",
                "grade_kind": "fine",
                "bulk_bag_count": 880,
                "freight_cents": 8640000,
                "ship_on": "2029-08-27",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_feldspar_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "feldspar_consignment",
        [
            {
                "reference": "FEL-518",
                "feldspar_kind": "potash",
                "product_kind": "ceramic_glaze",
                "bulk_bag_count": 560,
                "freight_cents": 7920000,
                "ship_on": "2029-11-08",
            },
            {
                "reference": "FEL-518-BAD",
                "feldspar_kind": "potash",
                "product_kind": "ceramic_glaze",
                "bulk_bag_count": 560,
                "freight_cents": "not-a-number",
                "ship_on": "2029-11-08",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "feldspar_consignment")
    assert rows[0]["reference"] == "FEL-518"
    assert rows[0]["freight_cents"] == 7920000
    again = porting.import_rows(
        engine,
        ACTOR,
        "feldspar_consignment",
        [
            {
                "reference": "FEL-518",
                "feldspar_kind": "potash",
                "product_kind": "ceramic_glaze",
                "bulk_bag_count": 560,
                "freight_cents": 7920000,
                "ship_on": "2029-11-08",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_kaolin_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "kaolin_consignment",
        [
            {
                "reference": "KAO-441",
                "kaolin_kind": "china_clay",
                "product_kind": "paper_coating",
                "pallet_count": 720,
                "freight_cents": 9180000,
                "ship_on": "2029-07-23",
            },
            {
                "reference": "KAO-441-BAD",
                "kaolin_kind": "china_clay",
                "product_kind": "paper_coating",
                "pallet_count": 720,
                "freight_cents": "not-a-number",
                "ship_on": "2029-07-23",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "kaolin_consignment")
    assert rows[0]["reference"] == "KAO-441"
    assert rows[0]["freight_cents"] == 9180000
    again = porting.import_rows(
        engine,
        ACTOR,
        "kaolin_consignment",
        [
            {
                "reference": "KAO-441",
                "kaolin_kind": "china_clay",
                "product_kind": "paper_coating",
                "pallet_count": 720,
                "freight_cents": 9180000,
                "ship_on": "2029-07-23",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_bentonite_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "bentonite_consignment",
        [
            {
                "reference": "BEN-927",
                "bentonite_kind": "sodium",
                "product_kind": "drilling_mud",
                "bulk_bag_count": 960,
                "freight_cents": 10320000,
                "ship_on": "2029-12-03",
            },
            {
                "reference": "BEN-927-BAD",
                "bentonite_kind": "sodium",
                "product_kind": "drilling_mud",
                "bulk_bag_count": 960,
                "freight_cents": "not-a-number",
                "ship_on": "2029-12-03",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "bentonite_consignment")
    assert rows[0]["reference"] == "BEN-927"
    assert rows[0]["freight_cents"] == 10320000
    again = porting.import_rows(
        engine,
        ACTOR,
        "bentonite_consignment",
        [
            {
                "reference": "BEN-927",
                "bentonite_kind": "sodium",
                "product_kind": "drilling_mud",
                "bulk_bag_count": 960,
                "freight_cents": 10320000,
                "ship_on": "2029-12-03",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def test_perlite_logistics_import_round_trip(engine: Engine) -> None:
    result = porting.import_rows(
        engine,
        ACTOR,
        "perlite_consignment",
        [
            {
                "reference": "PER-356",
                "perlite_kind": "expanded_coarse",
                "product_kind": "growing_medium",
                "bulk_bag_count": 480,
                "freight_cents": 6840000,
                "ship_on": "2029-06-17",
            },
            {
                "reference": "PER-356-BAD",
                "perlite_kind": "expanded_coarse",
                "product_kind": "growing_medium",
                "bulk_bag_count": 480,
                "freight_cents": "not-a-number",
                "ship_on": "2029-06-17",
            },
        ],
    )
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, "perlite_consignment")
    assert rows[0]["reference"] == "PER-356"
    assert rows[0]["freight_cents"] == 6840000
    again = porting.import_rows(
        engine,
        ACTOR,
        "perlite_consignment",
        [
            {
                "reference": "PER-356",
                "perlite_kind": "expanded_coarse",
                "product_kind": "growing_medium",
                "bulk_bag_count": 480,
                "freight_cents": 6840000,
                "ship_on": "2029-06-17",
            }
        ],
    )
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1
