"""Position dispatch outcomes for the grains commodity areas."""

from conftest import ACTOR
from manifestline import services_grains
from manifestline.engine import Engine


def test_quinoa_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.quinoa_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "QNO-731"
    assert payload["freight_cents"] == 1845000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_lentil_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.lentil_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "LEN-742"
    assert payload["freight_cents"] == 1498000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_chickpea_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.chickpea_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "CHK-753"
    assert payload["freight_cents"] == 1326000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_soybean_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.soybean_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SOY-764"
    assert payload["freight_cents"] == 2174000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_maize_export_shipment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.maize_export_shipment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "MAI-775"
    assert payload["freight_cents"] == 2860000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_sorghum_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.sorghum_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "SOR-786"
    assert payload["freight_cents"] == 1142000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None


def test_millet_consignment_position_dispatch(engine: Engine, seed) -> None:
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
    payload = services_grains.millet_consignment_position(engine, ACTOR, row["id"])
    assert payload["reference"] == "MIL-797"
    assert payload["freight_cents"] == 986000
    assert payload["failed_assays"] == 0
    assert payload["assay_pass_bp"] is None
