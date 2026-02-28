"""Position dispatch outcomes for the minerals commodity areas."""

from conftest import ACTOR
from manifestline import services_minerals
from manifestline.engine import Engine


def test_slate_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.slate_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SLT-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_limestone_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.limestone_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "LIM-812"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_silica_sand_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.silica_sand_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SIL-633"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_feldspar_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.feldspar_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "FEL-518"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_kaolin_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.kaolin_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "KAO-441"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_bentonite_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.bentonite_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "BEN-927"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_perlite_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_minerals.perlite_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "PER-356"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None
