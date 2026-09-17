"""End-to-end CLI scenarios, round 7c remainder: natural rubber, nickel,
ship recycling, shipping emissions, solar panel, spice, tobacco leaf and
wool areas.

Each scenario seeds a live parent plus a cancelled sibling (excluded from
freight totals), every child record kind, and a passed/failed/passed check
trio; exact report, health and (where served) position JSON is asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _position, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "specialist.db")


def test_natural_rubber_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "natural_rubber_consignment",
        "reference=RUB-546|rubber_grade=latex_concentrate|pack_form=bale|bale_count=396|"
        "freight_cents=23780.00|ship_on=2028-03-04",
    )
    assert parent["id"] == "natural_rubber_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_378_000)
    cancelled = _seed(
        db,
        capsys,
        "natural_rubber_consignment",
        "reference=RUB-549|rubber_grade=crepe|pack_form=pallet_box|bale_count=720|"
        "freight_cents=14523.00|ship_on=2028-05-15",
    )
    _move(db, capsys, "natural_rubber_consignment", cancelled["id"], "cancelled")
    ref = f"natural_rubber_consignment={parent['id']}|"
    rubber_bale_lot = _seed(
        db,
        capsys,
        "natural_rubber_bale_lot",
        ref
        + "code=NRBL-23|wrap_kind=polythene|bale_count=292|lot_weight_grams=81600000|"
        + "lot_cents=9495.00|packed_on=2028-04-14",
    )
    rubber_dirt_content_test = _seed(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        ref
        + "code=NRDCT-26|dirt_content_bp=24|volatile_matter_bp=68|sample_count=282|"
        + "test_cents=4586.00|tested_on=2028-02-21",
    )
    rubber_dirt_content_test_failed = _seed(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        ref
        + "code=NRDCT-28|dirt_content_bp=24|volatile_matter_bp=68|sample_count=336|"
        + "test_cents=8872.00|tested_on=2028-06-17",
    )
    rubber_dirt_content_test_again = _seed(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        ref
        + "code=NRDCT-30|dirt_content_bp=24|volatile_matter_bp=68|sample_count=390|"
        + "test_cents=3958.00|tested_on=2028-01-13",
    )
    rubber_latex_tank_loading = _seed(
        db,
        capsys,
        "natural_rubber_latex_tank_loading",
        ref
        + "code=NRLTL-29|dry_rubber_content_bp=6000|loaded_grams=76800000|"
        + "ammonia_preserved=true|loading_cents=8877.00|loaded_on=2028-09-02",
    )
    rubber_smokehouse_run = _seed(
        db,
        capsys,
        "natural_rubber_smokehouse_run",
        ref
        + "code=NRSR-32|smokehouse_name=Kampong Smokehouse|sheet_count=309|run_hours=18|"
        + "smoking_cents=3968.00|run_on=2028-07-09",
    )
    rubber_warehouse_receipt = _seed(
        db,
        capsys,
        "natural_rubber_warehouse_receipt",
        ref
        + "code=NRWR-35|warehouse_name=Rubber Warehouse 4|pallet_count=188|"
        + "stored_weight_grams=75700000|storage_cents=8259.00|received_on=2028-05-16",
    )
    rubber_deforestation_declaration = _seed(
        db,
        capsys,
        "natural_rubber_deforestation_declaration",
        ref
        + "code=NRDD-38|plot_count=336|geolocated_share_bp=9680|declaration_cents=1511.00|"
        + "verified_on=2028-09-20",
    )
    rubber_price_fixation = _seed(
        db,
        capsys,
        "natural_rubber_price_fixation",
        ref
        + "code=NRPF-41|exchange=sicom|contract_count=326|fixation_cents=5802.00|"
        + "fixed_on=2028-07-01",
    )
    _move(db, capsys, "natural_rubber_consignment", parent["id"], "baled")
    _move(
        db,
        capsys,
        "natural_rubber_bale_lot",
        rubber_bale_lot["id"],
        "wrapped",
        "palletised",
        "shipped",
    )
    _move(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        rubber_dirt_content_test["id"],
        "tested",
        "passed",
    )
    _move(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        rubber_dirt_content_test_failed["id"],
        "tested",
        "failed",
    )
    _move(
        db,
        capsys,
        "natural_rubber_dirt_content_test",
        rubber_dirt_content_test_again["id"],
        "tested",
        "passed",
    )
    _move(
        db,
        capsys,
        "natural_rubber_latex_tank_loading",
        rubber_latex_tank_loading["id"],
        "loading",
        "loaded",
        "sealed",
    )
    _move(
        db,
        capsys,
        "natural_rubber_smokehouse_run",
        rubber_smokehouse_run["id"],
        "smoking",
        "dried",
        "graded",
    )
    _move(
        db,
        capsys,
        "natural_rubber_warehouse_receipt",
        rubber_warehouse_receipt["id"],
        "received",
        "stored",
    )
    _move(
        db,
        capsys,
        "natural_rubber_deforestation_declaration",
        rubber_deforestation_declaration["id"],
        "mapped",
        "verified",
    )
    _move(
        db,
        capsys,
        "natural_rubber_price_fixation",
        rubber_price_fixation["id"],
        "fixed",
        "confirmed",
    )
    assert _get(db, capsys, "natural_rubber_consignment", parent["id"])["state"] == "baled"
    assert _get(db, capsys, "natural_rubber_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "natural_rubber_dirt_content_test", rubber_dirt_content_test["id"])[
            "state"
        ]
        == "passed"
    )
    assert (
        _get(db, capsys, "natural_rubber_dirt_content_test", rubber_dirt_content_test_failed["id"])[
            "state"
        ]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "natural-rubber-logistics-pipeline": {
                "consignments_by_state": {"baled": 1, "cancelled": 1},
                "natural_rubber_bale_lot_by_wrap_kind": {"polythene": 1},
                "natural_rubber_dirt_content_test_by_state": {"failed": 1, "passed": 2},
            },
            "natural-rubber-logistics-by-rubber-grade": {
                "freight_cents_by_rubber_grade": {"latex_concentrate": 2_378_000},
                "freight_total_cents": 3_830_300,
                "freight_known": 2,
            },
            "natural-rubber-logistics-bale-lot-costs": {
                "shipped_natural_rubber_bale_lot_totals": {"lot_cents": 949_500, "bale_count": 292},
                "test_cents_by_state": {"failed": 887_200, "passed": 854_400},
            },
        },
    )
    assert _analytics(db, capsys, "natural-rubber-logistics-health") == {
        "consignments_by_state": {"baled": 1, "cancelled": 1},
        "consignments_by_rubber_grade": {"crepe": 1, "latex_concentrate": 1},
        "bale_count": 396,
        "freight_cents": 2_378_000,
        "dirt_content_tests_by_state": {"failed": 1, "passed": 2},
        "dirt_content_tests_pass_bp": 6667,
        "shipped_lot_weight_grams": 81_600_000,
        "graded_smoking_cents_by_smokehouse": {"Kampong Smokehouse": 396_800},
        "price_fixations_by_exchange": {"sicom": 1},
    }
    assert _position(db, capsys, "natural-rubber-consignment-position", parent["id"]) == {
        "reference": "RUB-546",
        "rubber_grade": "latex_concentrate",
        "pack_form": "bale",
        "bale_count": 396,
        "shipped_bales": 292,
        "shipped_lot_cents": 949_500,
        "shipped_bale_bp": 7374,
        "stored_pallets": 188,
        "sealed_latex_grams": 76_800_000,
        "dirt_test_pass_bp": 6667,
        "failed_dirt_tests": 1,
    }


def test_nickel_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "nickel_consignment",
        "reference=NI-563|product_form=nickel_pig_iron|purity_grade=class_two|drum_count=480|"
        "freight_cents=10783.00|ship_on=2028-07-09",
    )
    assert parent["id"] == "nickel_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_078_300)
    cancelled = _seed(
        db,
        capsys,
        "nickel_consignment",
        "reference=NI-566|product_form=cathode|purity_grade=class_one|drum_count=804|"
        "freight_cents=17526.00|ship_on=2028-09-20",
    )
    _move(db, capsys, "nickel_consignment", cancelled["id"], "cancelled")
    ref = f"nickel_consignment={parent['id']}|"
    cathode_bundle = _seed(
        db,
        capsys,
        "nickel_cathode_bundle",
        ref
        + "code=NCB-23|bundle_form=cut_plate|plate_count=299|bundle_weight_grams=40100000|"
        + "bundle_cents=898.00|packed_on=2028-08-19",
    )
    assay_certificate = _seed(
        db,
        capsys,
        "nickel_assay_certificate",
        ref
        + "code=NAC-26|laboratory_name=Meridian Assay Lab|nickel_content_bp=9980|"
        + "cobalt_content_bp=42|sample_count=400|assay_cents=7028.00|sampled_on=2028-09-03",
    )
    assay_certificate_failed = _seed(
        db,
        capsys,
        "nickel_assay_certificate",
        ref
        + "code=NAC-28|laboratory_name=Meridian Assay Lab|nickel_content_bp=9980|"
        + "cobalt_content_bp=42|sample_count=74|assay_cents=2114.00|sampled_on=2028-04-25",
    )
    assay_certificate_again = _seed(
        db,
        capsys,
        "nickel_assay_certificate",
        ref
        + "code=NAC-30|laboratory_name=Meridian Assay Lab|nickel_content_bp=9980|"
        + "cobalt_content_bp=42|sample_count=128|assay_cents=6400.00|sampled_on=2028-08-21",
    )
    drum_pack = _seed(
        db,
        capsys,
        "nickel_drum_pack",
        ref
        + "code=NDP-29|drum_kind=steel_open_head|drum_count=57|pack_weight_grams=74600000|"
        + "moisture_barrier=true|packing_cents=2119.00|packed_on=2028-07-10",
    )
    ferronickel_lot = _seed(
        db,
        capsys,
        "nickel_ferronickel_lot",
        ref
        + "code=NFL-32|furnace_name=Furnace 2|lot_weight_grams=52100000|nickel_grade_bp=2200|"
        + "ingot_count=158|lot_cents=6410.00|cast_on=2028-05-17",
    )
    bonded_warehouse_receipt = _seed(
        db,
        capsys,
        "nickel_bonded_warehouse_receipt",
        ref
        + "code=NBWR-35|warehouse_name=Bonded Metals Store|pallet_count=195|"
        + "stored_weight_grams=34200000|warrant_issued=true|storage_cents=1501.00|"
        + "received_on=2028-03-24",
    )
    price_fixation = _seed(
        db,
        capsys,
        "nickel_price_fixation",
        ref
        + "code=NPF-38|exchange=shfe|quotational_period=prompt|contract_count=185|"
        + "fixation_cents=3953.00|fixed_on=2028-07-02",
    )
    security_escort = _seed(
        db,
        capsys,
        "nickel_security_escort",
        ref
        + "code=NSE-41|escort_firm=Sentinel Escorts|guard_count=333|route_km=214|"
        + "sealed_load=true|escort_cents=883.00|escorted_on=2028-08-12",
    )
    _move(db, capsys, "nickel_consignment", parent["id"], "loaded")
    _move(db, capsys, "nickel_cathode_bundle", cathode_bundle["id"], "weighed", "shipped")
    _move(db, capsys, "nickel_assay_certificate", assay_certificate["id"], "analysed", "passed")
    _move(
        db, capsys, "nickel_assay_certificate", assay_certificate_failed["id"], "analysed", "failed"
    )
    _move(
        db, capsys, "nickel_assay_certificate", assay_certificate_again["id"], "analysed", "passed"
    )
    _move(db, capsys, "nickel_drum_pack", drum_pack["id"], "packed", "despatched", "delivered")
    _move(
        db, capsys, "nickel_ferronickel_lot", ferronickel_lot["id"], "cooled", "graded", "shipped"
    )
    _move(
        db,
        capsys,
        "nickel_bonded_warehouse_receipt",
        bonded_warehouse_receipt["id"],
        "received",
        "stored",
    )
    _move(db, capsys, "nickel_price_fixation", price_fixation["id"], "fixed", "confirmed")
    _move(db, capsys, "nickel_security_escort", security_escort["id"], "escorted", "handed_over")
    assert _get(db, capsys, "nickel_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "nickel_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "nickel_assay_certificate", assay_certificate["id"])["state"] == "passed"
    )
    assert (
        _get(db, capsys, "nickel_assay_certificate", assay_certificate_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "nickel-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "nickel_cathode_bundle_by_bundle_form": {"cut_plate": 1},
                "nickel_assay_certificate_by_state": {"failed": 1, "passed": 2},
            },
            "nickel-logistics-by-product-form": {
                "freight_cents_by_product_form": {"nickel_pig_iron": 1_078_300},
                "freight_total_cents": 2_830_900,
                "freight_known": 2,
            },
            "nickel-logistics-bundle-costs": {
                "shipped_nickel_cathode_bundle_totals": {
                    "bundle_cents": 89_800,
                    "plate_count": 299,
                },
                "assay_cents_by_state": {"failed": 211_400, "passed": 1_342_800},
            },
        },
    )
    assert _analytics(db, capsys, "nickel-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_product_form": {"cathode": 1, "nickel_pig_iron": 1},
        "drum_count": 480,
        "freight_cents": 1_078_300,
        "assay_certificates_by_state": {"failed": 1, "passed": 2},
        "assay_certificates_pass_bp": 6667,
        "shipped_bundle_weight_grams": 40_100_000,
        "shipped_lot_grams_by_furnace": {"Furnace 2": 52_100_000},
        "drum_packs_by_drum_kind": {"steel_open_head": 1},
    }


def test_ship_recycling_operations_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "ship_recycling_project",
        "reference=REC-580|vessel_kind=bulk_carrier|yard_name=North Yard|"
        "lightweight_grams=16000000000|freight_cents=13786.00|contracted_on=2028-02-14",
    )
    assert parent["id"] == "ship_recycling_project-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_378_600)
    cancelled = _seed(
        db,
        capsys,
        "ship_recycling_project",
        "reference=REC-583|vessel_kind=tanker|yard_name=North Yard|"
        "lightweight_grams=11400000000|freight_cents=20529.00|contracted_on=2028-04-25",
    )
    _move(db, capsys, "ship_recycling_project", cancelled["id"], "cancelled")
    ref = f"ship_recycling_project={parent['id']}|"
    recycling_inventory = _seed(
        db,
        capsys,
        "ship_recycling_inventory",
        ref
        + "code=SRI-23|hazard_count=195|asbestos_grams=34200000|inventory_cents=8862.00|"
        + "surveyed_on=2028-09-21",
    )
    recycling_inventory_failed = _seed(
        db,
        capsys,
        "ship_recycling_inventory",
        ref
        + "code=SRI-25|hazard_count=249|asbestos_grams=24600000|inventory_cents=3948.00|"
        + "surveyed_on=2028-04-17",
    )
    recycling_inventory_again = _seed(
        db,
        capsys,
        "ship_recycling_inventory",
        ref
        + "code=SRI-27|hazard_count=303|asbestos_grams=14100000|inventory_cents=8234.00|"
        + "surveyed_on=2028-08-13",
    )
    recycling_steel_lot = _seed(
        db,
        capsys,
        "ship_recycling_steel_lot",
        ref
        + "code=SRSL-26|steel_form=plate|lot_weight_grams=51000000|lot_cents=3953.00|"
        + "cut_on=2028-07-02",
    )
    recycling_equipment_resale = _seed(
        db,
        capsys,
        "ship_recycling_equipment_resale",
        ref
        + "code=SRER-29|equipment_kind=winch|unit_count=64|resale_cents=8244.00|"
        + "removed_on=2028-05-09",
    )
    recycling_waste_disposal = _seed(
        db,
        capsys,
        "ship_recycling_waste_disposal",
        ref
        + "code=SRWD-32|waste_kind=bilge_water|waste_grams=85500000|disposal_cents=3335.00|"
        + "collected_on=2028-03-16",
    )
    recycling_gas_free_certificate = _seed(
        db,
        capsys,
        "ship_recycling_gas_free_certificate",
        ref
        + "code=SRGFC-35|tank_count=91|oxygen_bp=2090|certificate_cents=7626.00|"
        + "tested_on=2028-01-23",
    )
    recycling_delivery_voyage = _seed(
        db,
        capsys,
        "ship_recycling_delivery_voyage",
        ref
        + "code=SRDV-38|delivery_crew_count=350|voyage_days=24|delivery_cents=2717.00|"
        + "sailed_on=2028-08-04",
    )
    recycling_completion_statement = _seed(
        db,
        capsys,
        "ship_recycling_completion_statement",
        ref + "code=SRCS-41|recovery_bp=9120|statement_cents=5169.00|issued_on=2028-03-08",
    )
    _move(db, capsys, "ship_recycling_project", parent["id"], "beached")
    _move(db, capsys, "ship_recycling_inventory", recycling_inventory["id"], "drafted", "passed")
    _move(
        db,
        capsys,
        "ship_recycling_inventory",
        recycling_inventory_failed["id"],
        "drafted",
        "failed",
    )
    _move(
        db, capsys, "ship_recycling_inventory", recycling_inventory_again["id"], "drafted", "passed"
    )
    _move(
        db,
        capsys,
        "ship_recycling_steel_lot",
        recycling_steel_lot["id"],
        "sorted",
        "weighed",
        "shipped",
    )
    _move(
        db,
        capsys,
        "ship_recycling_equipment_resale",
        recycling_equipment_resale["id"],
        "tested",
        "listed",
        "sold",
    )
    _move(
        db,
        capsys,
        "ship_recycling_waste_disposal",
        recycling_waste_disposal["id"],
        "manifested",
        "treated",
        "certified",
    )
    _move(
        db,
        capsys,
        "ship_recycling_gas_free_certificate",
        recycling_gas_free_certificate["id"],
        "tested",
        "passed",
        "issued",
    )
    _move(
        db,
        capsys,
        "ship_recycling_delivery_voyage",
        recycling_delivery_voyage["id"],
        "sailed",
        "arrived",
        "beached",
    )
    _move(
        db,
        capsys,
        "ship_recycling_completion_statement",
        recycling_completion_statement["id"],
        "reviewed",
        "issued",
    )
    assert _get(db, capsys, "ship_recycling_project", parent["id"])["state"] == "beached"
    assert _get(db, capsys, "ship_recycling_project", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "ship_recycling_inventory", recycling_inventory["id"])["state"] == "passed"
    )
    assert (
        _get(db, capsys, "ship_recycling_inventory", recycling_inventory_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "ship-recycling-operations-pipeline": {
                "projects_by_state": {"beached": 1, "cancelled": 1},
                "ship_recycling_steel_lot_by_steel_form": {"plate": 1},
                "ship_recycling_inventory_by_state": {"failed": 1, "passed": 2},
            },
            "ship-recycling-operations-by-vessel-kind": {
                "freight_cents_by_vessel_kind": {"bulk_carrier": 1_378_600},
                "freight_total_cents": 3_431_500,
                "freight_known": 2,
            },
            "ship-recycling-operations-steel-lot-costs": {
                "shipped_ship_recycling_steel_lot_totals": {
                    "lot_cents": 395_300,
                    "lot_weight_grams": 51_000_000,
                },
                "inventory_cents_by_state": {"failed": 394_800, "passed": 1_709_600},
            },
        },
    )
    assert _analytics(db, capsys, "ship-recycling-operations-health") == {
        "projects_by_state": {"beached": 1, "cancelled": 1},
        "projects_by_vessel_kind": {"bulk_carrier": 1, "tanker": 1},
        "lightweight_grams": 16_000_000_000,
        "freight_cents": 1_378_600,
        "hazard_inventories_by_state": {"failed": 1, "passed": 2},
        "hazard_inventories_pass_bp": 6667,
        "shipped_lot_weight_grams": 51_000_000,
        "treated_waste_grams_by_kind": {"bilge_water": 85_500_000},
        "equipment_resales_by_kind": {"winch": 1},
    }
    assert _position(db, capsys, "ship-recycling-project-position", parent["id"]) == {
        "reference": "REC-580",
        "vessel_kind": "bulk_carrier",
        "yard_name": "North Yard",
        "lightweight_grams": 16_000_000_000,
        "shipped_steel_grams": 51_000_000,
        "shipped_steel_cents": 395_300,
        "recovered_steel_bp": 32,
        "certified_waste_grams": 85_500_000,
        "waste_disposal_cents": 333_500,
        "equipment_resale_cents": 824_400,
        "inventory_pass_bp": 6667,
        "failed_inventories": 1,
    }


def test_shipping_emissions_trading_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "emissions_voyage_account",
        "reference=ETS-597|scheme=uk_ets|vessel_name=MV Caledonian Star|voyage_count=648|"
        "freight_cents=16789.00|opened_on=2028-06-19",
    )
    assert parent["id"] == "emissions_voyage_account-000001"
    assert (parent["state"], parent["freight_cents"]) == ("opened", 1_678_900)
    cancelled = _seed(
        db,
        capsys,
        "emissions_voyage_account",
        "reference=ETS-600|scheme=eu_ets|vessel_name=MV Caledonian Star|voyage_count=972|"
        "freight_cents=23532.00|opened_on=2028-08-04",
    )
    _move(db, capsys, "emissions_voyage_account", cancelled["id"], "cancelled")
    ref = f"emissions_voyage_account={parent['id']}|"
    allowance_purchase = _seed(
        db,
        capsys,
        "emissions_allowance_purchase",
        ref
        + "code=EAP-23|allowance_kind=spot|allowance_count=313|purchase_cents=9465.00|"
        + "executed_on=2028-04-26",
    )
    monitoring_report = _seed(
        db,
        capsys,
        "emissions_monitoring_report",
        ref
        + "code=EMR-26|fuel_grams=45100000|co2_grams=84400000|report_cents=4556.00|"
        + "submitted_on=2028-02-07",
    )
    monitoring_report_failed = _seed(
        db,
        capsys,
        "emissions_monitoring_report",
        ref
        + "code=EMR-28|fuel_grams=35500000|co2_grams=74800000|report_cents=8842.00|"
        + "submitted_on=2028-06-03",
    )
    monitoring_report_again = _seed(
        db,
        capsys,
        "emissions_monitoring_report",
        ref
        + "code=EMR-30|fuel_grams=25000000|co2_grams=64300000|report_cents=3928.00|"
        + "submitted_on=2028-01-25",
    )
    fuel_intensity_pool = _seed(
        db,
        capsys,
        "emissions_fuel_intensity_pool",
        ref
        + "code=EFIP-29|pool_name=North Pool|vessel_count=71|surplus_bp=145|"
        + "pooling_cents=1486.00|formed_on=2028-03-17",
    )
    surcharge_invoice = _seed(
        db,
        capsys,
        "emissions_surcharge_invoice",
        ref
        + "code=ESI-32|customer_name=Acme Shipping|surcharge_bp=640|invoice_cents=3938.00|"
        + "issued_on=2028-07-21",
    )
    verifier_engagement = _seed(
        db,
        capsys,
        "emissions_verifier_engagement",
        ref
        + "code=EVE-35|verifier_name=Veritas Marine|audit_day_count=6|engagement_cents=8229.00|"
        + "engaged_on=2028-05-02",
    )
    allowance_surrender = _seed(
        db,
        capsys,
        "emissions_allowance_surrender",
        ref
        + "code=EAS-38|allowance_count=178|shortfall_count=40|surrender_cents=3320.00|"
        + "submitted_on=2028-03-09",
    )
    biofuel_claim = _seed(
        db,
        capsys,
        "emissions_biofuel_claim",
        ref
        + "code=EBC-41|fuel_kind=bio_methanol|saving_bp=7200|claim_cents=7611.00|"
        + "claimed_on=2028-01-16",
    )
    _move(db, capsys, "emissions_voyage_account", parent["id"], "monitored")
    _move(
        db,
        capsys,
        "emissions_allowance_purchase",
        allowance_purchase["id"],
        "executed",
        "delivered",
        "settled",
    )
    _move(db, capsys, "emissions_monitoring_report", monitoring_report["id"], "submitted", "passed")
    _move(
        db,
        capsys,
        "emissions_monitoring_report",
        monitoring_report_failed["id"],
        "submitted",
        "failed",
    )
    _move(
        db,
        capsys,
        "emissions_monitoring_report",
        monitoring_report_again["id"],
        "submitted",
        "passed",
    )
    _move(
        db,
        capsys,
        "emissions_fuel_intensity_pool",
        fuel_intensity_pool["id"],
        "balanced",
        "verified",
    )
    _move(db, capsys, "emissions_surcharge_invoice", surcharge_invoice["id"], "issued", "paid")
    _move(
        db,
        capsys,
        "emissions_verifier_engagement",
        verifier_engagement["id"],
        "engaged",
        "audited",
        "closed",
    )
    _move(
        db,
        capsys,
        "emissions_allowance_surrender",
        allowance_surrender["id"],
        "submitted",
        "accepted",
    )
    _move(
        db,
        capsys,
        "emissions_biofuel_claim",
        biofuel_claim["id"],
        "evidenced",
        "passed",
        "credited",
    )
    assert _get(db, capsys, "emissions_voyage_account", parent["id"])["state"] == "monitored"
    assert _get(db, capsys, "emissions_voyage_account", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "emissions_monitoring_report", monitoring_report["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "emissions_monitoring_report", monitoring_report_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "shipping-emissions-trading-pipeline": {
                "accounts_by_state": {"cancelled": 1, "monitored": 1},
                "emissions_allowance_purchase_by_allowance_kind": {"spot": 1},
                "emissions_monitoring_report_by_state": {"failed": 1, "passed": 2},
            },
            "shipping-emissions-trading-by-scheme": {
                "freight_cents_by_scheme": {"uk_ets": 1_678_900},
                "freight_total_cents": 4_032_100,
                "freight_known": 2,
            },
            "shipping-emissions-trading-allowance-purchase-costs": {
                "settled_emissions_allowance_purchase_totals": {
                    "purchase_cents": 946_500,
                    "allowance_count": 313,
                },
                "report_cents_by_state": {"failed": 884_200, "passed": 848_400},
            },
        },
    )
    assert _analytics(db, capsys, "shipping-emissions-trading-health") == {
        "accounts_by_state": {"cancelled": 1, "monitored": 1},
        "accounts_by_scheme": {"eu_ets": 1, "uk_ets": 1},
        "voyage_count": 648,
        "freight_cents": 1_678_900,
        "monitoring_reports_by_state": {"failed": 1, "passed": 2},
        "monitoring_reports_pass_bp": 6667,
        "passed_co2_grams": 148_700_000,
        "surcharge_invoice_cents_by_customer": {"Acme Shipping": 393_800},
        "biofuel_claims_by_fuel_kind": {"bio_methanol": 1},
    }
    assert _position(db, capsys, "emissions-voyage-account-position", parent["id"]) == {
        "reference": "ETS-597",
        "scheme": "uk_ets",
        "vessel_name": "MV Caledonian Star",
        "voyage_count": 648,
        "settled_allowances": 313,
        "allowance_purchase_cents": 946_500,
        "verified_co2_grams": 148_700_000,
        "surrendered_allowances": 178,
        "surrender_shortfall": 40,
        "surrendered_bp": 5687,
        "overdue_surcharge_invoices": 0,
    }


def test_solar_panel_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "solar_panel_consignment",
        "reference=SOL-614|module_kind=monocrystalline|pallet_count=3960|module_count=732|"
        "freight_cents=19792.00|ship_on=2028-01-24",
    )
    assert parent["id"] == "solar_panel_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_979_200)
    cancelled = _seed(
        db,
        capsys,
        "solar_panel_consignment",
        "reference=SOL-617|module_kind=polycrystalline|pallet_count=4284|module_count=1056|"
        "freight_cents=10535.00|ship_on=2028-03-09",
    )
    _move(db, capsys, "solar_panel_consignment", cancelled["id"], "cancelled")
    ref = f"solar_panel_consignment={parent['id']}|"
    panel_pallet_lot = _seed(
        db,
        capsys,
        "solar_panel_pallet_lot",
        ref
        + "code=SPPL-23|module_count=209|lot_weight_grams=26100000|corner_protected=true|"
        + "lot_cents=2707.00|packed_on=2028-02-08",
    )
    panel_flash_test = _seed(
        db,
        capsys,
        "solar_panel_flash_test",
        ref
        + "code=SPFT-26|rated_watts=550|measured_watts=546|sample_count=310|test_cents=6998.00|"
        + "tested_on=2028-09-15",
    )
    panel_flash_test_failed = _seed(
        db,
        capsys,
        "solar_panel_flash_test",
        ref
        + "code=SPFT-28|rated_watts=552|measured_watts=548|sample_count=364|test_cents=2084.00|"
        + "tested_on=2028-04-11",
    )
    panel_flash_test_again = _seed(
        db,
        capsys,
        "solar_panel_flash_test",
        ref
        + "code=SPFT-30|rated_watts=554|measured_watts=550|sample_count=38|test_cents=6370.00|"
        + "tested_on=2028-08-07",
    )
    panel_microcrack_inspection = _seed(
        db,
        capsys,
        "solar_panel_microcrack_inspection",
        ref
        + "code=SPMI-29|imaged_count=347|cracked_count=3|inspection_cents=9450.00|"
        + "inspected_on=2028-04-19",
    )
    inverter_crate = _seed(
        db,
        capsys,
        "solar_inverter_crate",
        ref
        + "code=SIC-32|inverter_kind=string|unit_count=337|crate_weight_grams=42700000|"
        + "crating_cents=6380.00|packed_on=2028-05-03",
    )
    mounting_structure_bundle = _seed(
        db,
        capsys,
        "solar_mounting_structure_bundle",
        ref
        + "code=SMSB-35|structure_kind=single_axis_tracker|bundle_count=216|"
        + "bundle_weight_grams=59500000|bundle_cents=1471.00|bundled_on=2028-03-10",
    )
    panel_warehouse_receipt = _seed(
        db,
        capsys,
        "solar_panel_warehouse_receipt",
        ref
        + "code=SPWR-38|warehouse_name=Solar Warehouse 9|pallet_count=95|"
        + "stored_weight_grams=76300000|storage_cents=5762.00|received_on=2028-01-17",
    )
    panel_warranty_registration = _seed(
        db,
        capsys,
        "solar_panel_warranty_registration",
        ref
        + "code=SPWR-41|serial_count=243|warranty_years=25|registration_cents=8214.00|"
        + "registered_on=2028-05-21",
    )
    _move(db, capsys, "solar_panel_consignment", parent["id"], "loaded")
    _move(
        db,
        capsys,
        "solar_panel_pallet_lot",
        panel_pallet_lot["id"],
        "strapped",
        "wrapped",
        "shipped",
    )
    _move(db, capsys, "solar_panel_flash_test", panel_flash_test["id"], "tested", "passed")
    _move(db, capsys, "solar_panel_flash_test", panel_flash_test_failed["id"], "tested", "failed")
    _move(db, capsys, "solar_panel_flash_test", panel_flash_test_again["id"], "tested", "passed")
    _move(
        db,
        capsys,
        "solar_panel_microcrack_inspection",
        panel_microcrack_inspection["id"],
        "imaged",
        "passed",
    )
    _move(
        db,
        capsys,
        "solar_inverter_crate",
        inverter_crate["id"],
        "crated",
        "despatched",
        "delivered",
    )
    _move(
        db,
        capsys,
        "solar_mounting_structure_bundle",
        mounting_structure_bundle["id"],
        "bundled",
        "despatched",
        "delivered",
    )
    _move(
        db,
        capsys,
        "solar_panel_warehouse_receipt",
        panel_warehouse_receipt["id"],
        "received",
        "stored",
    )
    _move(
        db,
        capsys,
        "solar_panel_warranty_registration",
        panel_warranty_registration["id"],
        "registered",
        "confirmed",
    )
    assert _get(db, capsys, "solar_panel_consignment", parent["id"])["state"] == "loaded"
    assert _get(db, capsys, "solar_panel_consignment", cancelled["id"])["state"] == "cancelled"
    assert _get(db, capsys, "solar_panel_flash_test", panel_flash_test["id"])["state"] == "passed"
    assert (
        _get(db, capsys, "solar_panel_flash_test", panel_flash_test_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "solar-panel-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "loaded": 1},
                "solar_inverter_crate_by_inverter_kind": {"string": 1},
                "solar_panel_flash_test_by_state": {"failed": 1, "passed": 2},
            },
            "solar-panel-logistics-by-module-kind": {
                "freight_cents_by_module_kind": {"monocrystalline": 1_979_200},
                "freight_total_cents": 3_032_700,
                "freight_known": 2,
            },
            "solar-panel-logistics-inverter-crate-costs": {
                "delivered_solar_inverter_crate_totals": {
                    "crating_cents": 638_000,
                    "unit_count": 337,
                },
                "test_cents_by_state": {"failed": 208_400, "passed": 1_336_800},
            },
        },
    )
    assert _analytics(db, capsys, "solar-panel-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "loaded": 1},
        "consignments_by_module_kind": {"monocrystalline": 1, "polycrystalline": 1},
        "module_count": 732,
        "freight_cents": 1_979_200,
        "flash_tests_by_state": {"failed": 1, "passed": 2},
        "flash_tests_pass_bp": 6667,
        "shipped_lot_weight_grams": 26_100_000,
        "despatched_bundle_grams_by_structure": {"single_axis_tracker": 59_500_000},
        "inverter_crates_by_kind": {"string": 1},
    }
    assert _position(db, capsys, "solar-panel-consignment-position", parent["id"]) == {
        "reference": "SOL-614",
        "module_kind": "monocrystalline",
        "pallet_count": 3960,
        "module_count": 732,
        "shipped_modules": 209,
        "shipped_lot_cents": 270_700,
        "shipped_module_bp": 2855,
        "stored_pallets": 95,
        "confirmed_warranty_serials": 243,
        "microcrack_pass_bp": 10_000,
        "failed_microcrack_inspections": 0,
    }


def test_spice_trade_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "spice_consignment",
        "reference=SPC-631|spice_kind=cardamom|pack_form=vacuum_pack|bag_count=816|"
        "freight_cents=22795.00|ship_on=2028-05-03",
    )
    assert parent["id"] == "spice_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_279_500)
    cancelled = _seed(
        db,
        capsys,
        "spice_consignment",
        "reference=SPC-634|spice_kind=turmeric|pack_form=carton|bag_count=1140|"
        "freight_cents=13538.00|ship_on=2028-07-14",
    )
    _move(db, capsys, "spice_consignment", cancelled["id"], "cancelled")
    ref = f"spice_consignment={parent['id']}|"
    bag_lot = _seed(
        db,
        capsys,
        "spice_bag_lot",
        ref
        + "code=SBL-23|grade_name=MG1|bag_count=327|lot_weight_grams=24800000|"
        + "lot_cents=3310.00|packed_on=2028-06-13",
    )
    steam_sterilisation_run = _seed(
        db,
        capsys,
        "spice_steam_sterilisation_run",
        ref
        + "code=SSSR-26|plant_name=Kochi Sterilisation Plant|batch_grams=76300000|run_hours=18|"
        + "sterilisation_cents=7601.00|run_on=2028-04-20",
    )
    residue_test = _seed(
        db,
        capsys,
        "spice_residue_test",
        ref
        + "code=SRT-29|analyte_count=212|detection_bp=12|sample_count=196|test_cents=2692.00|"
        + "tested_on=2028-02-01",
    )
    residue_test_failed = _seed(
        db,
        capsys,
        "spice_residue_test",
        ref
        + "code=SRT-31|analyte_count=214|detection_bp=12|sample_count=250|test_cents=6978.00|"
        + "tested_on=2028-06-23",
    )
    residue_test_again = _seed(
        db,
        capsys,
        "spice_residue_test",
        ref
        + "code=SRT-33|analyte_count=216|detection_bp=12|sample_count=304|test_cents=2064.00|"
        + "tested_on=2028-01-19",
    )
    grinding_batch = _seed(
        db,
        capsys,
        "spice_grinding_batch",
        ref
        + "code=SGB-32|mesh_size_mm=2|batch_grams=36800000|volatile_oil_bp=310|"
        + "grinding_cents=6983.00|ground_on=2028-09-08",
    )
    auction_lot = _seed(
        db,
        capsys,
        "spice_auction_lot",
        ref
        + "code=SAL-35|auction_centre=Kochi Auction Centre|bag_count=223|"
        + "lot_weight_grams=18000000|hammer_cents=2074.00|auctioned_on=2028-07-15",
    )
    warehouse_receipt = _seed(
        db,
        capsys,
        "spice_warehouse_receipt",
        ref
        + "code=SWR-38|warehouse_name=Spice Warehouse 3|pallet_count=102|"
        + "stored_weight_grams=35700000|storage_cents=6365.00|received_on=2028-05-22",
    )
    origin_certificate = _seed(
        db,
        capsys,
        "spice_origin_certificate",
        ref
        + "code=SOC-41|origin_region=Malabar Coast|farm_count=361|certificate_cents=8817.00|"
        + "issued_on=2028-09-26",
    )
    _move(db, capsys, "spice_consignment", parent["id"], "packed")
    _move(db, capsys, "spice_bag_lot", bag_lot["id"], "graded", "bagged", "shipped")
    _move(
        db,
        capsys,
        "spice_steam_sterilisation_run",
        steam_sterilisation_run["id"],
        "sterilising",
        "cooled",
        "passed",
    )
    _move(db, capsys, "spice_residue_test", residue_test["id"], "analysed", "passed")
    _move(db, capsys, "spice_residue_test", residue_test_failed["id"], "analysed", "failed")
    _move(db, capsys, "spice_residue_test", residue_test_again["id"], "analysed", "passed")
    _move(db, capsys, "spice_grinding_batch", grinding_batch["id"], "grinding", "sieved", "packed")
    _move(db, capsys, "spice_auction_lot", auction_lot["id"], "bid", "sold", "settled")
    _move(db, capsys, "spice_warehouse_receipt", warehouse_receipt["id"], "received", "stored")
    _move(db, capsys, "spice_origin_certificate", origin_certificate["id"], "verified", "issued")
    assert _get(db, capsys, "spice_consignment", parent["id"])["state"] == "packed"
    assert _get(db, capsys, "spice_consignment", cancelled["id"])["state"] == "cancelled"
    assert _get(db, capsys, "spice_residue_test", residue_test["id"])["state"] == "passed"
    assert _get(db, capsys, "spice_residue_test", residue_test_failed["id"])["state"] == "failed"
    _reports(
        db,
        capsys,
        {
            "spice-trade-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "packed": 1},
                "spice_bag_lot_by_grade_name": {"MG1": 1},
                "spice_residue_test_by_state": {"failed": 1, "passed": 2},
            },
            "spice-trade-logistics-by-spice-kind": {
                "freight_cents_by_spice_kind": {"cardamom": 2_279_500},
                "freight_total_cents": 3_633_300,
                "freight_known": 2,
            },
            "spice-trade-logistics-bag-lot-costs": {
                "shipped_spice_bag_lot_totals": {"lot_cents": 331_000, "bag_count": 327},
                "test_cents_by_state": {"failed": 697_800, "passed": 475_600},
            },
        },
    )
    assert _analytics(db, capsys, "spice-trade-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "packed": 1},
        "consignments_by_spice_kind": {"cardamom": 1, "turmeric": 1},
        "bag_count": 816,
        "freight_cents": 2_279_500,
        "residue_tests_by_state": {"failed": 1, "passed": 2},
        "residue_tests_pass_bp": 6667,
        "shipped_lot_weight_grams": 24_800_000,
        "passed_batch_grams_by_plant": {"Kochi Sterilisation Plant": 76_300_000},
        "consignments_by_pack_form": {"carton": 1, "vacuum_pack": 1},
    }
    assert _position(db, capsys, "spice-consignment-position", parent["id"]) == {
        "reference": "SPC-631",
        "spice_kind": "cardamom",
        "pack_form": "vacuum_pack",
        "bag_count": 816,
        "shipped_bags": 327,
        "shipped_lot_cents": 331_000,
        "shipped_bag_bp": 4007,
        "stored_pallets": 102,
        "auction_hammer_cents": 207_400,
        "residue_test_pass_bp": 6667,
        "failed_residue_tests": 1,
    }


def test_tobacco_leaf_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "tobacco_leaf_consignment",
        "reference=TOB-648|leaf_kind=cigar_leaf|pack_form=hogshead|case_count=900|"
        "freight_cents=9798.00|ship_on=2028-09-08",
    )
    assert parent["id"] == "tobacco_leaf_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 979_800)
    cancelled = _seed(
        db,
        capsys,
        "tobacco_leaf_consignment",
        "reference=TOB-651|leaf_kind=flue_cured|pack_form=case|case_count=1224|"
        "freight_cents=16541.00|ship_on=2028-02-19",
    )
    _move(db, capsys, "tobacco_leaf_consignment", cancelled["id"], "cancelled")
    ref = f"tobacco_leaf_consignment={parent['id']}|"
    leaf_case_pack = _seed(
        db,
        capsys,
        "tobacco_leaf_case_pack",
        ref
        + "code=TLCP-23|grade_name=L1L|case_count=334|pack_weight_grams=57300000|"
        + "packing_cents=3913.00|packed_on=2028-01-18",
    )
    leaf_moisture_test = _seed(
        db,
        capsys,
        "tobacco_leaf_moisture_test",
        ref
        + "code=TLMT-26|moisture_bp=720|sample_count=213|test_cents=6365.00|"
        + "tested_on=2028-05-22",
    )
    leaf_moisture_test_failed = _seed(
        db,
        capsys,
        "tobacco_leaf_moisture_test",
        ref
        + "code=TLMT-28|moisture_bp=720|sample_count=267|test_cents=1451.00|"
        + "tested_on=2028-09-18",
    )
    leaf_moisture_test_again = _seed(
        db,
        capsys,
        "tobacco_leaf_moisture_test",
        ref
        + "code=TLMT-30|moisture_bp=720|sample_count=321|test_cents=5737.00|"
        + "tested_on=2028-04-14",
    )
    leaf_redrying_run = _seed(
        db,
        capsys,
        "tobacco_leaf_redrying_run",
        ref
        + "code=TLRR-29|plant_name=Lilongwe Redrying Plant|throughput_grams=52500000|"
        + "run_hours=18|redrying_cents=3295.00|run_on=2028-06-06",
    )
    leaf_auction_lot = _seed(
        db,
        capsys,
        "tobacco_leaf_auction_lot",
        ref
        + "code=TLAL-32|auction_floor=Lilongwe Auction Floor|bale_count=351|"
        + "lot_weight_grams=34600000|hammer_cents=7586.00|auctioned_on=2028-04-13",
    )
    leaf_fumigation_treatment = _seed(
        db,
        capsys,
        "tobacco_leaf_fumigation_treatment",
        ref
        + "code=TLFT-35|fumigant=sulfuryl_fluoride|exposure_hours=72|treatment_cents=838.00|"
        + "treated_on=2028-08-17",
    )
    leaf_bonded_warehouse_receipt = _seed(
        db,
        capsys,
        "tobacco_leaf_bonded_warehouse_receipt",
        ref
        + "code=TLBWR-38|warehouse_name=Bonded Leaf Store|case_count=109|"
        + "stored_weight_grams=68200000|storage_cents=6968.00|received_on=2028-09-01",
    )
    leaf_excise_movement = _seed(
        db,
        capsys,
        "tobacco_leaf_excise_movement",
        ref
        + "code=TLEM-41|guarantee_cents=5742.00|duty_bp=2400|movement_cents=9420.00|"
        + "declared_on=2028-04-05",
    )
    _move(db, capsys, "tobacco_leaf_consignment", parent["id"], "packed")
    _move(db, capsys, "tobacco_leaf_case_pack", leaf_case_pack["id"], "pressed", "cased", "shipped")
    _move(db, capsys, "tobacco_leaf_moisture_test", leaf_moisture_test["id"], "measured", "passed")
    _move(
        db,
        capsys,
        "tobacco_leaf_moisture_test",
        leaf_moisture_test_failed["id"],
        "measured",
        "failed",
    )
    _move(
        db,
        capsys,
        "tobacco_leaf_moisture_test",
        leaf_moisture_test_again["id"],
        "measured",
        "passed",
    )
    _move(
        db,
        capsys,
        "tobacco_leaf_redrying_run",
        leaf_redrying_run["id"],
        "redrying",
        "conditioned",
        "released",
    )
    _move(db, capsys, "tobacco_leaf_auction_lot", leaf_auction_lot["id"], "bid", "sold", "settled")
    _move(
        db,
        capsys,
        "tobacco_leaf_fumigation_treatment",
        leaf_fumigation_treatment["id"],
        "sealed",
        "treated",
        "aerated",
    )
    _move(
        db,
        capsys,
        "tobacco_leaf_bonded_warehouse_receipt",
        leaf_bonded_warehouse_receipt["id"],
        "received",
        "stored",
    )
    _move(
        db,
        capsys,
        "tobacco_leaf_excise_movement",
        leaf_excise_movement["id"],
        "despatched",
        "in_transit",
        "received",
        "discharged",
    )
    assert _get(db, capsys, "tobacco_leaf_consignment", parent["id"])["state"] == "packed"
    assert _get(db, capsys, "tobacco_leaf_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "tobacco_leaf_moisture_test", leaf_moisture_test["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "tobacco_leaf_moisture_test", leaf_moisture_test_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "tobacco-leaf-logistics-pipeline": {
                "consignments_by_state": {"cancelled": 1, "packed": 1},
                "tobacco_leaf_case_pack_by_grade_name": {"L1L": 1},
                "tobacco_leaf_moisture_test_by_state": {"failed": 1, "passed": 2},
            },
            "tobacco-leaf-logistics-by-leaf-kind": {
                "freight_cents_by_leaf_kind": {"cigar_leaf": 979_800},
                "freight_total_cents": 2_633_900,
                "freight_known": 2,
            },
            "tobacco-leaf-logistics-case-pack-costs": {
                "shipped_tobacco_leaf_case_pack_totals": {
                    "packing_cents": 391_300,
                    "case_count": 334,
                },
                "test_cents_by_state": {"failed": 145_100, "passed": 1_210_200},
            },
        },
    )
    assert _analytics(db, capsys, "tobacco-leaf-logistics-health") == {
        "consignments_by_state": {"cancelled": 1, "packed": 1},
        "consignments_by_leaf_kind": {"cigar_leaf": 1, "flue_cured": 1},
        "case_count": 900,
        "freight_cents": 979_800,
        "moisture_tests_by_state": {"failed": 1, "passed": 2},
        "moisture_tests_pass_bp": 6667,
        "shipped_pack_weight_grams": 57_300_000,
        "sold_lot_grams_by_floor": {"Lilongwe Auction Floor": 34_600_000},
        "fumigation_treatments_by_fumigant": {"sulfuryl_fluoride": 1},
    }
    assert _position(db, capsys, "tobacco-leaf-consignment-position", parent["id"]) == {
        "reference": "TOB-648",
        "leaf_kind": "cigar_leaf",
        "pack_form": "hogshead",
        "case_count": 900,
        "shipped_cases": 334,
        "case_packing_cents": 391_300,
        "shipped_case_bp": 3711,
        "bonded_stored_cases": 109,
        "discharged_excise_cents": 942_000,
        "moisture_test_pass_bp": 6667,
        "failed_moisture_tests": 1,
    }


def test_wool_trade_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "wool_consignment",
        "reference=WOL-665|wool_kind=merino|micron_class=ultrafine|bale_count=984|"
        "freight_cents=12801.00|ship_on=2028-04-13",
    )
    assert parent["id"] == "wool_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 1_280_100)
    cancelled = _seed(
        db,
        capsys,
        "wool_consignment",
        "reference=WOL-668|wool_kind=crossbred|micron_class=superfine|bale_count=1308|"
        "freight_cents=19544.00|ship_on=2028-06-24",
    )
    _move(db, capsys, "wool_consignment", cancelled["id"], "cancelled")
    ref = f"wool_consignment={parent['id']}|"
    bale_lot = _seed(
        db,
        capsys,
        "wool_bale_lot",
        ref
        + "code=WBL-23|brand_name=Highfield|bale_count=341|lot_weight_grams=16700000|"
        + "lot_cents=4516.00|packed_on=2028-05-23",
    )
    core_test_certificate = _seed(
        db,
        capsys,
        "wool_core_test_certificate",
        ref
        + "code=WCTC-26|yield_bp=6800|vegetable_matter_bp=90|sample_count=331|"
        + "test_cents=8807.00|tested_on=2028-03-04",
    )
    core_test_certificate_failed = _seed(
        db,
        capsys,
        "wool_core_test_certificate",
        ref
        + "code=WCTC-28|yield_bp=6800|vegetable_matter_bp=90|sample_count=385|"
        + "test_cents=3893.00|tested_on=2028-07-26",
    )
    core_test_certificate_again = _seed(
        db,
        capsys,
        "wool_core_test_certificate",
        ref
        + "code=WCTC-30|yield_bp=6800|vegetable_matter_bp=90|sample_count=59|"
        + "test_cents=8179.00|tested_on=2028-02-22",
    )
    auction_lot = _seed(
        db,
        capsys,
        "wool_auction_lot",
        ref
        + "code=WAL-29|sale_centre=Melbourne Sale Centre|bale_count=99|"
        + "lot_weight_grams=50300000|hammer_cents=3898.00|auctioned_on=2028-01-11",
    )
    scouring_run = _seed(
        db,
        capsys,
        "wool_scouring_run",
        ref
        + "code=WSR-32|scour_name=Geelong Scour|greasy_grams=28700000|clean_grams=67100000|"
        + "scouring_cents=8189.00|run_on=2028-08-18",
    )
    mulesing_declaration = _seed(
        db,
        capsys,
        "wool_mulesing_declaration",
        ref
        + "code=WMD-35|status_kind=pain_relief|farm_count=237|declaration_cents=1441.00|"
        + "declared_on=2028-03-22",
    )
    warehouse_receipt = _seed(
        db,
        capsys,
        "wool_warehouse_receipt",
        ref
        + "code=WWR-38|warehouse_name=Wool Warehouse 5|bale_count=116|"
        + "stored_weight_grams=27600000|storage_cents=7571.00|received_on=2028-04-06",
    )
    dumping_order = _seed(
        db,
        capsys,
        "wool_dumping_order",
        ref
        + "code=WDO-41|bale_count=264|dumped_weight_grams=79100000|dumping_cents=823.00|"
        + "ordered_on=2028-08-10",
    )
    _move(db, capsys, "wool_consignment", parent["id"], "baled")
    _move(db, capsys, "wool_bale_lot", bale_lot["id"], "pressed", "baled", "shipped")
    _move(db, capsys, "wool_core_test_certificate", core_test_certificate["id"], "tested", "passed")
    _move(
        db,
        capsys,
        "wool_core_test_certificate",
        core_test_certificate_failed["id"],
        "tested",
        "failed",
    )
    _move(
        db,
        capsys,
        "wool_core_test_certificate",
        core_test_certificate_again["id"],
        "tested",
        "passed",
    )
    _move(db, capsys, "wool_auction_lot", auction_lot["id"], "bid", "sold", "settled")
    _move(db, capsys, "wool_scouring_run", scouring_run["id"], "scouring", "dried", "baled")
    _move(
        db, capsys, "wool_mulesing_declaration", mulesing_declaration["id"], "declared", "verified"
    )
    _move(db, capsys, "wool_warehouse_receipt", warehouse_receipt["id"], "received", "stored")
    _move(db, capsys, "wool_dumping_order", dumping_order["id"], "dumped", "banded", "despatched")
    assert _get(db, capsys, "wool_consignment", parent["id"])["state"] == "baled"
    assert _get(db, capsys, "wool_consignment", cancelled["id"])["state"] == "cancelled"
    assert (
        _get(db, capsys, "wool_core_test_certificate", core_test_certificate["id"])["state"]
        == "passed"
    )
    assert (
        _get(db, capsys, "wool_core_test_certificate", core_test_certificate_failed["id"])["state"]
        == "failed"
    )
    _reports(
        db,
        capsys,
        {
            "wool-trade-logistics-pipeline": {
                "consignments_by_state": {"baled": 1, "cancelled": 1},
                "wool_bale_lot_by_brand_name": {"Highfield": 1},
                "wool_core_test_certificate_by_state": {"failed": 1, "passed": 2},
            },
            "wool-trade-logistics-by-wool-kind": {
                "freight_cents_by_wool_kind": {"merino": 1_280_100},
                "freight_total_cents": 3_234_500,
                "freight_known": 2,
            },
            "wool-trade-logistics-bale-lot-costs": {
                "shipped_wool_bale_lot_totals": {"lot_cents": 451_600, "bale_count": 341},
                "test_cents_by_state": {"failed": 389_300, "passed": 1_698_600},
            },
        },
    )
    assert _analytics(db, capsys, "wool-trade-logistics-health") == {
        "consignments_by_state": {"baled": 1, "cancelled": 1},
        "consignments_by_wool_kind": {"crossbred": 1, "merino": 1},
        "bale_count": 984,
        "freight_cents": 1_280_100,
        "core_test_certificates_by_state": {"failed": 1, "passed": 2},
        "core_test_certificates_pass_bp": 6667,
        "shipped_lot_weight_grams": 16_700_000,
        "sold_lot_grams_by_sale_centre": {"Melbourne Sale Centre": 50_300_000},
        "mulesing_declarations_by_status": {"pain_relief": 1},
    }
    assert _position(db, capsys, "wool-consignment-position", parent["id"]) == {
        "reference": "WOL-665",
        "wool_kind": "merino",
        "micron_class": "ultrafine",
        "bale_count": 984,
        "shipped_bales": 341,
        "shipped_lot_cents": 451_600,
        "shipped_bale_bp": 3465,
        "stored_bales": 116,
        "scoured_clean_grams": 67_100_000,
        "core_test_pass_bp": 6667,
        "failed_core_tests": 1,
    }
