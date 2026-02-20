"""Position dispatch outcomes for the fibres commodity areas."""

from conftest import ACTOR
from manifestline import services_fibres
from manifestline.engine import Engine


def test_tea_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.tea_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "TEA-704"
    assert payload["freight_cents"] == 918000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_sesame_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.sesame_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SES-714"
    assert payload["freight_cents"] == 764000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_flax_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.flax_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "FLX-724"
    assert payload["freight_cents"] == 832000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_hemp_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.hemp_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "HMP-734"
    assert payload["freight_cents"] == 796000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_sisal_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.sisal_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SIS-744"
    assert payload["freight_cents"] == 884000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_coir_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.coir_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "COI-754"
    assert payload["freight_cents"] == 812000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_ramie_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_fibres.ramie_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "RAM-764"
    assert payload["freight_cents"] == 698000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None
