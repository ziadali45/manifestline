"""Position dispatch outcomes for the metals commodity areas."""

from conftest import ACTOR
from manifestline import services_metals
from manifestline.engine import Engine


def test_zinc_concentrate_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.zinc_concentrate_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "ZNC-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_lead_concentrate_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.lead_concentrate_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "PBC-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_tin_concentrate_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.tin_concentrate_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SNC-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_cobalt_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.cobalt_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "COB-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_tungsten_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.tungsten_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "WOL-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_molybdenum_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.molybdenum_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "MOL-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_vanadium_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_metals.vanadium_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "VAN-704"
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None
