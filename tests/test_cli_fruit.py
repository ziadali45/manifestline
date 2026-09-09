"""End-to-end CLI scenarios for the fruit areas: banana, citrus, avocado,
mango, pineapple, grape, berry.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "fruit.db")


def test_banana_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "banana_consignment",
        "reference=BAN-814|cultivar_kind=cavendish|pack_kind=carton|"
        "carton_count=2640|freight_cents=13860.00|"
        "ship_on=2030-03-14",
    )
    assert parent["id"] == "banana_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_386_000)
    ref = "banana_consignment=banana_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "banana_plantation_lot",
        ref + "code=BPL-17-C1|plantation_name=Riverside banana plantation|"
        "carton_count=2640|bunch_grams=47520000|"
        "fruit_cents=5120.00|received_on=2030-03-08",
    )
    assay = _seed(
        db,
        capsys,
        "banana_ripeness_assay",
        ref + "code=BRA-35-C1|starch_bp=4200|firmness_bp=6800|sample_count=44|"
        "testing_cents=580.00|tested_on=2030-03-10",
    )
    _move(db, capsys, "banana_consignment", parent["id"], "packed")
    _move(db, capsys, "banana_plantation_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "banana_ripeness_assay", assay["id"], "measured", "passed")
    assert _get(db, capsys, "banana_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "banana-export-logistics-plantation-lot-costs": {
                "accepted_banana_plantation_lot_totals": {
                    "fruit_cents": 512_000,
                    "carton_count": 2640,
                },
                "testing_cents_by_state": {"passed": 58_000},
            }
        },
    )
    assert _analytics(db, capsys, "banana-export-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_cultivar_kind": {"cavendish": 1},
        "carton_count": 2640,
        "freight_cents": 1_386_000,
        "banana_ripeness_assay_by_state": {"passed": 1},
        "banana_ripeness_assay_pass_bp": 10_000,
        "accepted_bunch_grams": 47_520_000,
        "accepted_bunch_grams_by_plantation_name": {"Riverside banana plantation": 47_520_000},
        "banana_export_certificate_by_certificate_kind": {},
    }


def test_citrus_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "citrus_consignment",
        "reference=CIT-825|variety_kind=navel_orange|pack_kind=carton|"
        "carton_count=1980|freight_cents=11220.00|"
        "ship_on=2030-04-16",
    )
    assert parent["id"] == "citrus_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_122_000)
    ref = "citrus_consignment=citrus_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "citrus_grove_lot",
        ref + "code=CGL-17-C1|grove_name=Sunrise citrus grove|"
        "carton_count=1980|fruit_grams=35640000|"
        "fruit_cents=4380.00|received_on=2030-04-09",
    )
    assay = _seed(
        db,
        capsys,
        "citrus_brix_assay",
        ref + "code=CBA-35-C1|brix_bp=1150|acid_bp=820|sample_count=40|"
        "testing_cents=520.00|tested_on=2030-04-11",
    )
    _move(db, capsys, "citrus_consignment", parent["id"], "waxed")
    _move(db, capsys, "citrus_grove_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "citrus_brix_assay", assay["id"], "juiced", "passed")
    assert _get(db, capsys, "citrus_consignment", parent["id"])["state"] == "waxed"
    _reports(
        db,
        capsys,
        {
            "citrus-export-logistics-grove-lot-costs": {
                "accepted_citrus_grove_lot_totals": {
                    "fruit_cents": 438_000,
                    "carton_count": 1980,
                },
                "testing_cents_by_state": {"passed": 52_000},
            }
        },
    )
    assert _analytics(db, capsys, "citrus-export-logistics-health") == {
        "consignments_by_state": {"waxed": 1},
        "consignments_by_variety_kind": {"navel_orange": 1},
        "carton_count": 1980,
        "freight_cents": 1_122_000,
        "citrus_brix_assay_by_state": {"passed": 1},
        "citrus_brix_assay_pass_bp": 10_000,
        "accepted_fruit_grams": 35_640_000,
        "accepted_fruit_grams_by_grove_name": {"Sunrise citrus grove": 35_640_000},
        "citrus_export_certificate_by_certificate_kind": {},
    }


def test_avocado_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "avocado_consignment",
        "reference=AVO-836|variety_kind=hass|pack_kind=tray_pack|"
        "tray_count=1760|freight_cents=15840.00|"
        "ship_on=2030-05-18",
    )
    assert parent["id"] == "avocado_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_584_000)
    ref = "avocado_consignment=avocado_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "avocado_orchard_lot",
        ref + "code=AOL-17-C1|orchard_name=Hillside avocado orchard|"
        "tray_count=1760|fruit_grams=7040000|"
        "fruit_cents=6040.00|received_on=2030-05-11",
    )
    assay = _seed(
        db,
        capsys,
        "avocado_dry_matter_assay",
        ref + "code=ADA-35-C1|dry_matter_bp=2650|oil_bp=1480|sample_count=48|"
        "testing_cents=710.00|tested_on=2030-05-13",
    )
    _move(db, capsys, "avocado_consignment", parent["id"], "graded")
    _move(db, capsys, "avocado_orchard_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "avocado_dry_matter_assay", assay["id"], "sliced", "passed")
    assert _get(db, capsys, "avocado_consignment", parent["id"])["state"] == "graded"
    _reports(
        db,
        capsys,
        {
            "avocado-export-logistics-orchard-lot-costs": {
                "accepted_avocado_orchard_lot_totals": {
                    "fruit_cents": 604_000,
                    "tray_count": 1760,
                },
                "testing_cents_by_state": {"passed": 71_000},
            }
        },
    )
    assert _analytics(db, capsys, "avocado-export-logistics-health") == {
        "consignments_by_state": {"graded": 1},
        "consignments_by_variety_kind": {"hass": 1},
        "tray_count": 1760,
        "freight_cents": 1_584_000,
        "avocado_dry_matter_assay_by_state": {"passed": 1},
        "avocado_dry_matter_assay_pass_bp": 10_000,
        "accepted_fruit_grams": 7_040_000,
        "accepted_fruit_grams_by_orchard_name": {"Hillside avocado orchard": 7_040_000},
        "avocado_export_certificate_by_certificate_kind": {},
    }


def test_mango_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "mango_consignment",
        "reference=MGO-847|variety_kind=alphonso|pack_kind=carton|"
        "carton_count=1540|freight_cents=12980.00|"
        "ship_on=2030-06-20",
    )
    assert parent["id"] == "mango_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_298_000)
    ref = "mango_consignment=mango_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "mango_orchard_lot",
        ref + "code=MOL-17-C1|orchard_name=Riverbend mango orchard|"
        "carton_count=1540|fruit_grams=9240000|"
        "fruit_cents=4760.00|received_on=2030-06-13",
    )
    assay = _seed(
        db,
        capsys,
        "mango_brix_assay",
        ref + "code=MBA-35-C1|brix_bp=1620|firmness_bp=5400|sample_count=36|"
        "testing_cents=490.00|tested_on=2030-06-15",
    )
    _move(db, capsys, "mango_consignment", parent["id"], "treated")
    _move(db, capsys, "mango_orchard_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "mango_brix_assay", assay["id"], "pulped", "passed")
    assert _get(db, capsys, "mango_consignment", parent["id"])["state"] == "treated"
    _reports(
        db,
        capsys,
        {
            "mango-export-logistics-orchard-lot-costs": {
                "accepted_mango_orchard_lot_totals": {
                    "fruit_cents": 476_000,
                    "carton_count": 1540,
                },
                "testing_cents_by_state": {"passed": 49_000},
            }
        },
    )
    assert _analytics(db, capsys, "mango-export-logistics-health") == {
        "consignments_by_state": {"treated": 1},
        "consignments_by_variety_kind": {"alphonso": 1},
        "carton_count": 1540,
        "freight_cents": 1_298_000,
        "mango_brix_assay_by_state": {"passed": 1},
        "mango_brix_assay_pass_bp": 10_000,
        "accepted_fruit_grams": 9_240_000,
        "accepted_fruit_grams_by_orchard_name": {"Riverbend mango orchard": 9_240_000},
        "mango_export_certificate_by_certificate_kind": {},
    }


def test_pineapple_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "pineapple_consignment",
        "reference=PIN-858|variety_kind=md2|pack_kind=carton|"
        "carton_count=2200|freight_cents=10340.00|"
        "ship_on=2030-07-22",
    )
    assert parent["id"] == "pineapple_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_034_000)
    ref = "pineapple_consignment=pineapple_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "pineapple_field_lot",
        ref + "code=PFL-17-C1|field_name=Coastal pineapple field|"
        "carton_count=2200|fruit_grams=26400000|"
        "fruit_cents=3890.00|received_on=2030-07-15",
    )
    assay = _seed(
        db,
        capsys,
        "pineapple_brix_assay",
        ref + "code=PBA-35-C1|brix_bp=1380|translucency_bp=2400|sample_count=42|"
        "testing_cents=460.00|tested_on=2030-07-17",
    )
    _move(db, capsys, "pineapple_consignment", parent["id"], "crowned")
    _move(db, capsys, "pineapple_field_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "pineapple_brix_assay", assay["id"], "cored", "passed")
    assert _get(db, capsys, "pineapple_consignment", parent["id"])["state"] == "crowned"
    _reports(
        db,
        capsys,
        {
            "pineapple-export-logistics-field-lot-costs": {
                "accepted_pineapple_field_lot_totals": {
                    "fruit_cents": 389_000,
                    "carton_count": 2200,
                },
                "testing_cents_by_state": {"passed": 46_000},
            }
        },
    )
    assert _analytics(db, capsys, "pineapple-export-logistics-health") == {
        "consignments_by_state": {"crowned": 1},
        "consignments_by_variety_kind": {"md2": 1},
        "carton_count": 2200,
        "freight_cents": 1_034_000,
        "pineapple_brix_assay_by_state": {"passed": 1},
        "pineapple_brix_assay_pass_bp": 10_000,
        "accepted_fruit_grams": 26_400_000,
        "accepted_fruit_grams_by_field_name": {"Coastal pineapple field": 26_400_000},
        "pineapple_export_certificate_by_certificate_kind": {},
    }


def test_grape_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "grape_consignment",
        "reference=GRP-869|variety_kind=thompson|pack_kind=carton|"
        "carton_count=1870|freight_cents=14740.00|"
        "ship_on=2030-08-24",
    )
    assert parent["id"] == "grape_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_474_000)
    ref = "grape_consignment=grape_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "grape_vineyard_lot",
        ref + "code=GVL-17-C1|vineyard_name=Terraced grape vineyard|"
        "carton_count=1870|bunch_grams=15895000|"
        "fruit_cents=5580.00|received_on=2030-08-17",
    )
    assay = _seed(
        db,
        capsys,
        "grape_brix_assay",
        ref + "code=GBA-35-C1|brix_bp=1840|acid_bp=610|sample_count=38|"
        "testing_cents=540.00|tested_on=2030-08-19",
    )
    _move(db, capsys, "grape_consignment", parent["id"], "cooled")
    _move(db, capsys, "grape_vineyard_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "grape_brix_assay", assay["id"], "crushed", "passed")
    assert _get(db, capsys, "grape_consignment", parent["id"])["state"] == "cooled"
    _reports(
        db,
        capsys,
        {
            "grape-export-logistics-vineyard-lot-costs": {
                "accepted_grape_vineyard_lot_totals": {
                    "fruit_cents": 558_000,
                    "carton_count": 1870,
                },
                "testing_cents_by_state": {"passed": 54_000},
            }
        },
    )
    assert _analytics(db, capsys, "grape-export-logistics-health") == {
        "consignments_by_state": {"cooled": 1},
        "consignments_by_variety_kind": {"thompson": 1},
        "carton_count": 1870,
        "freight_cents": 1_474_000,
        "grape_brix_assay_by_state": {"passed": 1},
        "grape_brix_assay_pass_bp": 10_000,
        "accepted_bunch_grams": 15_895_000,
        "accepted_bunch_grams_by_vineyard_name": {"Terraced grape vineyard": 15_895_000},
        "grape_export_certificate_by_certificate_kind": {},
    }


def test_berry_export_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "berry_consignment",
        "reference=BER-870|berry_kind=strawberry|pack_kind=clamshell|"
        "punnet_count=3520|freight_cents=9680.00|"
        "ship_on=2030-09-26",
    )
    assert parent["id"] == "berry_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 968_000)
    ref = "berry_consignment=berry_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "berry_field_lot",
        ref + "code=BFL-17-C1|field_name=Northern berry field|"
        "punnet_count=3520|berry_grams=1408000|"
        "fruit_cents=3420.00|received_on=2030-09-20",
    )
    assay = _seed(
        db,
        capsys,
        "berry_firmness_assay",
        ref + "code=BFA-35-C1|firmness_bp=7200|mould_bp=180|sample_count=56|"
        "testing_cents=390.00|tested_on=2030-09-22",
    )
    _move(db, capsys, "berry_consignment", parent["id"], "chilled")
    _move(db, capsys, "berry_field_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "berry_firmness_assay", assay["id"], "pressed", "passed")
    assert _get(db, capsys, "berry_consignment", parent["id"])["state"] == "chilled"
    _reports(
        db,
        capsys,
        {
            "berry-export-logistics-field-lot-costs": {
                "accepted_berry_field_lot_totals": {
                    "fruit_cents": 342_000,
                    "punnet_count": 3520,
                },
                "testing_cents_by_state": {"passed": 39_000},
            }
        },
    )
    assert _analytics(db, capsys, "berry-export-logistics-health") == {
        "consignments_by_state": {"chilled": 1},
        "consignments_by_berry_kind": {"strawberry": 1},
        "punnet_count": 3520,
        "freight_cents": 968_000,
        "berry_firmness_assay_by_state": {"passed": 1},
        "berry_firmness_assay_pass_bp": 10_000,
        "accepted_berry_grams": 1_408_000,
        "accepted_berry_grams_by_field_name": {"Northern berry field": 1_408_000},
        "berry_export_certificate_by_certificate_kind": {},
    }
