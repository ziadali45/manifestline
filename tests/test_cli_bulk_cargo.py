"""End-to-end CLI scenarios for the bulk cargo commodity areas.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "bulk_cargo.db")


def test_bauxite_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "bauxite_consignment",
        "reference=BAU-704|ore_kind=gibbsitic|load_kind=barge|"
        "barge_count=80|freight_cents=21840.00|ship_on=2029-08-14",
    )
    assert parent["id"] == "bauxite_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_184_000)
    ref = "bauxite_consignment=bauxite_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "bauxite_mine_lot",
        ref + "code=BXML-17|pit_name=Laterite bauxite pit|barge_count=80|"
        "ore_grams=24000000000|ore_cents=4120.00|"
        "received_on=2029-07-21",
    )
    assay = _seed(
        db,
        capsys,
        "bauxite_alumina_assay",
        ref + "code=BXAA-35|available_alumina_bp=4800|reactive_silica_bp=420|"
        "sample_count=44|assay_cents=670.00|assayed_on=2029-07-29",
    )
    _move(db, capsys, "bauxite_consignment", parent["id"], "washed")
    _move(db, capsys, "bauxite_mine_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "bauxite_alumina_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "bauxite_consignment", parent["id"])["state"] == "washed"
    _reports(
        db,
        capsys,
        {
            "bauxite-logistics-mine-lot-costs": {
                "accepted_bauxite_mine_lot_totals": {"ore_cents": 412_000, "barge_count": 80},
                "assay_cents_by_state": {"passed": 67_000},
            },
        },
    )
    assert _analytics(db, capsys, "bauxite-logistics-health") == {
        "consignments_by_state": {"washed": 1},
        "consignments_by_ore_kind": {"gibbsitic": 1},
        "barge_count": 80,
        "freight_cents": 2_184_000,
        "bauxite_alumina_assay_by_state": {"passed": 1},
        "bauxite_alumina_assay_pass_bp": 10_000,
        "accepted_ore_grams": 24_000_000_000,
        "accepted_ore_grams_by_pit_name": {"Laterite bauxite pit": 24_000_000_000},
        "bauxite_export_certificate_by_certificate_kind": {},
    }


def test_alumina_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "alumina_consignment",
        "reference=ALU-704|grade_kind=smelter_grade|pack_kind=big_bag|"
        "bag_count=1600|freight_cents=19680.00|ship_on=2029-09-16",
    )
    assert parent["id"] == "alumina_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_968_000)
    ref = "alumina_consignment=alumina_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "alumina_refinery_lot",
        ref + "code=ALRL-17|refinery_name=Calcined alumina refinery|"
        "bag_count=1600|alumina_grams=2400000000|lot_cents=3860.00|"
        "received_on=2029-08-23",
    )
    assay = _seed(
        db,
        capsys,
        "alumina_purity_assay",
        ref + "code=ALPA-35|alumina_purity_bp=9850|soda_bp=320|"
        "sample_count=40|assay_cents=620.00|assayed_on=2029-08-31",
    )
    _move(db, capsys, "alumina_consignment", parent["id"], "bagged")
    _move(db, capsys, "alumina_refinery_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "alumina_purity_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "alumina_consignment", parent["id"])["state"] == "bagged"
    _reports(
        db,
        capsys,
        {
            "alumina-logistics-refinery-lot-costs": {
                "accepted_alumina_refinery_lot_totals": {"lot_cents": 386_000, "bag_count": 1600},
                "assay_cents_by_state": {"passed": 62_000},
            },
        },
    )
    assert _analytics(db, capsys, "alumina-logistics-health") == {
        "consignments_by_state": {"bagged": 1},
        "consignments_by_grade_kind": {"smelter_grade": 1},
        "bag_count": 1600,
        "freight_cents": 1_968_000,
        "alumina_purity_assay_by_state": {"passed": 1},
        "alumina_purity_assay_pass_bp": 10_000,
        "accepted_alumina_grams": 2_400_000_000,
        "accepted_alumina_grams_by_refinery_name": {"Calcined alumina refinery": 2_400_000_000},
        "alumina_quality_certificate_by_certificate_kind": {},
    }


def test_urea_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "urea_consignment",
        "reference=URE-704|grade_kind=granular|pack_kind=palletised|"
        "pallet_count=1000|freight_cents=15440.00|ship_on=2029-10-18",
    )
    assert parent["id"] == "urea_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_544_000)
    ref = "urea_consignment=urea_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "urea_plant_lot",
        ref + "code=URPL-17|plant_name=Granular urea plant|pallet_count=1000|"
        "urea_grams=1000000000|lot_cents=3580.00|"
        "received_on=2029-09-25",
    )
    assay = _seed(
        db,
        capsys,
        "urea_nitrogen_assay",
        ref + "code=URNA-35|nitrogen_bp=4600|biuret_bp=90|sample_count=36|"
        "assay_cents=540.00|assayed_on=2029-10-03",
    )
    _move(db, capsys, "urea_consignment", parent["id"], "conditioned")
    _move(db, capsys, "urea_plant_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "urea_nitrogen_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "urea_consignment", parent["id"])["state"] == "conditioned"
    _reports(
        db,
        capsys,
        {
            "urea-logistics-plant-lot-costs": {
                "accepted_urea_plant_lot_totals": {"lot_cents": 358_000, "pallet_count": 1000},
                "assay_cents_by_state": {"passed": 54_000},
            },
        },
    )
    assert _analytics(db, capsys, "urea-logistics-health") == {
        "consignments_by_state": {"conditioned": 1},
        "consignments_by_grade_kind": {"granular": 1},
        "pallet_count": 1000,
        "freight_cents": 1_544_000,
        "urea_nitrogen_assay_by_state": {"passed": 1},
        "urea_nitrogen_assay_pass_bp": 10_000,
        "accepted_urea_grams": 1_000_000_000,
        "accepted_urea_grams_by_plant_name": {"Granular urea plant": 1_000_000_000},
        "urea_export_certificate_by_certificate_kind": {},
    }


def test_sulphur_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "sulphur_consignment",
        "reference=SUL-704|form_kind=prilled|pack_kind=hopper_wagon|"
        "hopper_count=240|freight_cents=17260.00|ship_on=2029-11-20",
    )
    assert parent["id"] == "sulphur_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_726_000)
    ref = "sulphur_consignment=sulphur_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "sulphur_recovery_lot",
        ref + "code=SURL-17|recovery_unit_name=Sulphur recovery unit|"
        "hopper_count=240|sulphur_grams=14400000000|lot_cents=4290.00|"
        "received_on=2029-10-27",
    )
    assay = _seed(
        db,
        capsys,
        "sulphur_purity_assay",
        ref + "code=SUPA-35|sulphur_purity_bp=9950|ash_bp=40|sample_count=32|"
        "assay_cents=580.00|assayed_on=2029-11-04",
    )
    _move(db, capsys, "sulphur_consignment", parent["id"], "formed")
    _move(db, capsys, "sulphur_recovery_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "sulphur_purity_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "sulphur_consignment", parent["id"])["state"] == "formed"
    _reports(
        db,
        capsys,
        {
            "sulphur-logistics-recovery-lot-costs": {
                "accepted_sulphur_recovery_lot_totals": {"lot_cents": 429_000, "hopper_count": 240},
                "assay_cents_by_state": {"passed": 58_000},
            },
        },
    )
    assert _analytics(db, capsys, "sulphur-logistics-health") == {
        "consignments_by_state": {"formed": 1},
        "consignments_by_form_kind": {"prilled": 1},
        "hopper_count": 240,
        "freight_cents": 1_726_000,
        "sulphur_purity_assay_by_state": {"passed": 1},
        "sulphur_purity_assay_pass_bp": 10_000,
        "accepted_sulphur_grams": 14_400_000_000,
        "accepted_sulphur_grams_by_recovery_unit_name": {"Sulphur recovery unit": 14_400_000_000},
        "sulphur_hazard_certificate_by_certificate_kind": {},
    }


def test_bitumen_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "bitumen_consignment",
        "reference=BIT-704|grade_kind=penetration_60_70|pack_kind=drum|"
        "drum_count=2000|freight_cents=24380.00|ship_on=2029-12-22",
    )
    assert parent["id"] == "bitumen_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_438_000)
    ref = "bitumen_consignment=bitumen_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "bitumen_refinery_lot",
        ref + "code=BTRL-17|refinery_name=Bitumen refinery|drum_count=2000|"
        "bitumen_grams=400000000|lot_cents=4740.00|"
        "received_on=2029-11-29",
    )
    assay = _seed(
        db,
        capsys,
        "bitumen_penetration_assay",
        ref + "code=BTPA-35|penetration_index_bp=6500|polymer_content_bp=300|"
        "sample_count=34|assay_cents=690.00|assayed_on=2029-12-07",
    )
    _move(db, capsys, "bitumen_consignment", parent["id"], "heated")
    _move(db, capsys, "bitumen_refinery_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "bitumen_penetration_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "bitumen_consignment", parent["id"])["state"] == "heated"
    _reports(
        db,
        capsys,
        {
            "bitumen-logistics-refinery-lot-costs": {
                "accepted_bitumen_refinery_lot_totals": {"lot_cents": 474_000, "drum_count": 2000},
                "assay_cents_by_state": {"passed": 69_000},
            },
        },
    )
    assert _analytics(db, capsys, "bitumen-logistics-health") == {
        "consignments_by_state": {"heated": 1},
        "consignments_by_grade_kind": {"penetration_60_70": 1},
        "drum_count": 2000,
        "freight_cents": 2_438_000,
        "bitumen_penetration_assay_by_state": {"passed": 1},
        "bitumen_penetration_assay_pass_bp": 10_000,
        "accepted_bitumen_grams": 400_000_000,
        "accepted_bitumen_grams_by_refinery_name": {"Bitumen refinery": 400_000_000},
        "bitumen_quality_certificate_by_certificate_kind": {},
    }


def test_ethanol_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "ethanol_consignment",
        "reference=ETH-704|grade_kind=fuel_grade|pack_kind=iso_tank|"
        "tank_count=120|freight_cents=18920.00|ship_on=2030-01-24",
    )
    assert parent["id"] == "ethanol_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_892_000)
    ref = "ethanol_consignment=ethanol_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "ethanol_distillery_lot",
        ref + "code=ETDL-17|distillery_name=Fuel ethanol distillery|"
        "tank_count=120|ethanol_grams=2400000000|lot_cents=3980.00|"
        "received_on=2030-01-01",
    )
    assay = _seed(
        db,
        capsys,
        "ethanol_purity_assay",
        ref + "code=ETPA-35|ethanol_purity_bp=9950|water_bp=300|"
        "sample_count=38|assay_cents=610.00|assayed_on=2030-01-09",
    )
    _move(db, capsys, "ethanol_consignment", parent["id"], "denatured")
    _move(db, capsys, "ethanol_distillery_lot", lot["id"], "graded", "accepted")
    _move(db, capsys, "ethanol_purity_assay", assay["id"], "assayed", "passed")
    assert _get(db, capsys, "ethanol_consignment", parent["id"])["state"] == "denatured"
    _reports(
        db,
        capsys,
        {
            "ethanol-logistics-distillery-lot-costs": {
                "accepted_ethanol_distillery_lot_totals": {"lot_cents": 398_000, "tank_count": 120},
                "assay_cents_by_state": {"passed": 61_000},
            },
        },
    )
    assert _analytics(db, capsys, "ethanol-logistics-health") == {
        "consignments_by_state": {"denatured": 1},
        "consignments_by_grade_kind": {"fuel_grade": 1},
        "tank_count": 120,
        "freight_cents": 1_892_000,
        "ethanol_purity_assay_by_state": {"passed": 1},
        "ethanol_purity_assay_pass_bp": 10_000,
        "accepted_ethanol_grams": 2_400_000_000,
        "accepted_ethanol_grams_by_distillery_name": {"Fuel ethanol distillery": 2_400_000_000},
        "ethanol_excise_certificate_by_certificate_kind": {},
    }
