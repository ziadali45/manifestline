"""End-to-end CLI scenarios, round 6d remainder: aluminium, cotton, cruise
ship supply, glass and ceramics.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "specialist.db")


def test_aluminium_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "aluminium_consignment",
        "reference=ALU-640|product_form=coil|alloy_series=series_5000|"
        "bundle_count=412|freight_cents=18450.00|ship_on=2027-10-14",
    )
    assert parent["id"] == "aluminium_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_845_000)
    ref = "aluminium_consignment=aluminium_consignment-000001|"
    bundle = _seed(
        db,
        capsys,
        "aluminium_ingot_bundle",
        ref + "code=AIB-58|temper=aged|ingot_count=184|bundle_weight_grams=92000000|"
        "strap_count=736|bundle_cents=6240.00|packed_on=2027-10-12",
    )
    inspection = _seed(
        db,
        capsys,
        "aluminium_coil_inspection",
        ref + "code=ACI-23|gauge_mm=3|coil_width_mm=1500|defect_count=1|"
        "inspection_cents=465.00|inspected_on=2027-10-11",
    )
    _move(db, capsys, "aluminium_consignment", parent["id"], "loaded")
    _move(db, capsys, "aluminium_ingot_bundle", bundle["id"], "strapped", "weighed", "shipped")
    _move(db, capsys, "aluminium_coil_inspection", inspection["id"], "inspected", "passed")
    assert _get(db, capsys, "aluminium_consignment", parent["id"])["state"] == "loaded"
    _reports(
        db,
        capsys,
        {
            "aluminium-logistics-bundle-costs": {
                "shipped_aluminium_ingot_bundle_totals": {
                    "bundle_cents": 624_000,
                    "ingot_count": 184,
                },
                "inspection_cents_by_state": {"passed": 46_500},
            }
        },
    )
    assert _analytics(db, capsys, "aluminium-logistics-health") == {
        "consignments_by_state": {"loaded": 1},
        "consignments_by_product_form": {"coil": 1},
        "bundle_count": 412,
        "freight_cents": 1_845_000,
        "coil_inspections_by_state": {"passed": 1},
        "coil_inspection_pass_bp": 10_000,
        "shipped_bundle_weight_grams": 92_000_000,
        "despatched_pack_grams_by_profile": {},
        "mill_certificates_by_test_kind": {},
    }


def test_cotton_trade_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "cotton_contract",
        "reference=COT-780|staple_class=extra_long|origin_region=west_africa|"
        "bale_count=3120|freight_cents=22140.00|ship_on=2027-11-06",
    )
    assert parent["id"] == "cotton_contract-000001"
    assert (parent["state"], parent["freight_cents"]) == ("agreed", 2_214_000)
    ref = "cotton_contract=cotton_contract-000001|"
    lot = _seed(
        db,
        capsys,
        "cotton_bale_lot",
        ref + "code=CBL-41|grade=strict_middling|gin_name=Sahel Gin Works|bale_count=780|"
        "lot_weight_grams=171600000|moisture_bp=680|lot_cents=8940.00|baled_on=2027-11-03",
    )
    test = _seed(
        db,
        capsys,
        "cotton_fibre_test",
        ref + "code=CFT-67|instrument=hvi|strength_bp=3150|sample_count=48|"
        "test_cents=385.00|tested_on=2027-11-02",
    )
    _move(db, capsys, "cotton_contract", parent["id"], "allocated")
    _move(db, capsys, "cotton_bale_lot", lot["id"], "classed", "compressed", "shipped")
    _move(db, capsys, "cotton_fibre_test", test["id"], "analysed", "certified")
    assert _get(db, capsys, "cotton_contract", parent["id"])["state"] == "allocated"
    _reports(
        db,
        capsys,
        {
            "cotton-trade-lot-costs": {
                "shipped_cotton_bale_lot_totals": {"lot_cents": 894_000, "bale_count": 780},
                "test_cents_by_state": {"certified": 38_500},
            }
        },
    )
    assert _analytics(db, capsys, "cotton-trade-health") == {
        "contracts_by_state": {"allocated": 1},
        "contracts_by_staple_class": {"extra_long": 1},
        "bale_count": 3120,
        "freight_cents": 2_214_000,
        "fibre_tests_by_state": {"certified": 1},
        "fibre_test_certified_bp": 10_000,
        "shipped_lot_weight_grams": 171_600_000,
        "shipped_lot_grams_by_gin": {"Sahel Gin Works": 171_600_000},
        "bale_lots_by_grade": {"strict_middling": 1},
    }


def test_cruise_ship_supply_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "cruise_supply_order",
        "reference=CRU-350|supply_category=provisions|service_window=turnaround|"
        "pallet_count=214|freight_cents=16830.00|deliver_on=2027-09-19",
    )
    assert parent["id"] == "cruise_supply_order-000001"
    assert (parent["state"], parent["freight_cents"]) == ("ordered", 1_683_000)
    ref = "cruise_supply_order=cruise_supply_order-000001|"
    lot = _seed(
        db,
        capsys,
        "cruise_supply_provision_lot",
        ref + "code=CPL-84|storage_zone=chilled|case_count=1240|lot_weight_grams=38600000|"
        "lot_cents=7120.00|picked_on=2027-09-18",
    )
    check = _seed(
        db,
        capsys,
        "cruise_supply_cold_chain_check",
        ref + "code=CCC-29|sensor_count=36|excursion_bp=45|check_cents=520.00|"
        "checked_on=2027-09-18",
    )
    _move(db, capsys, "cruise_supply_order", parent["id"], "confirmed")
    _move(db, capsys, "cruise_supply_provision_lot", lot["id"], "chilled", "loaded", "accepted")
    _move(db, capsys, "cruise_supply_cold_chain_check", check["id"], "checked", "passed")
    assert _get(db, capsys, "cruise_supply_order", parent["id"])["state"] == "confirmed"
    _reports(
        db,
        capsys,
        {
            "cruise-ship-supply-lot-costs": {
                "accepted_cruise_supply_provision_lot_totals": {
                    "lot_cents": 712_000,
                    "case_count": 1240,
                },
                "check_cents_by_state": {"passed": 52_000},
            }
        },
    )
    assert _analytics(db, capsys, "cruise-ship-supply-health") == {
        "orders_by_state": {"confirmed": 1},
        "orders_by_supply_category": {"provisions": 1},
        "pallet_count": 214,
        "freight_cents": 1_683_000,
        "cold_chain_checks_by_state": {"passed": 1},
        "cold_chain_pass_bp": 10_000,
        "accepted_lot_weight_grams": 38_600_000,
        "issued_store_grams_by_store": {},
        "provision_lots_by_storage_zone": {"chilled": 1},
    }


def test_glass_ceramics_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "glass_ceramic_consignment",
        "reference=GLC-920|product_family=ceramic_tile|fragility=fragile|"
        "crate_count=940|freight_cents=14260.00|ship_on=2027-12-08",
    )
    assert parent["id"] == "glass_ceramic_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_426_000)
    ref = "glass_ceramic_consignment=glass_ceramic_consignment-000001|"
    pack = _seed(
        db,
        capsys,
        "glass_ceramic_crate_pack",
        ref + "code=GCP-52|packing_kind=timber_crate|crate_count=386|"
        "pack_weight_grams=68400000|packing_cents=5480.00|packed_on=2027-12-06",
    )
    inspection = _seed(
        db,
        capsys,
        "glass_ceramic_breakage_inspection",
        ref + "code=GBI-18|pane_count=1840|broken_count=3|breakage_bp=16|"
        "inspection_cents=610.00|inspected_on=2027-12-05",
    )
    _move(db, capsys, "glass_ceramic_consignment", parent["id"], "packed")
    _move(db, capsys, "glass_ceramic_crate_pack", pack["id"], "packed", "sealed", "shipped")
    _move(db, capsys, "glass_ceramic_breakage_inspection", inspection["id"], "inspected", "passed")
    assert _get(db, capsys, "glass_ceramic_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "glass-ceramics-logistics-crate-costs": {
                "shipped_glass_ceramic_crate_pack_totals": {
                    "packing_cents": 548_000,
                    "crate_count": 386,
                },
                "inspection_cents_by_state": {"passed": 61_000},
            }
        },
    )
    assert _analytics(db, capsys, "glass-ceramics-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_product_family": {"ceramic_tile": 1},
        "crate_count": 940,
        "freight_cents": 1_426_000,
        "breakage_inspections_by_state": {"passed": 1},
        "breakage_inspection_pass_bp": 10_000,
        "shipped_pack_weight_grams": 68_400_000,
        "graded_batch_grams_by_kiln": {},
        "crate_packs_by_packing_kind": {"timber_crate": 1},
    }
