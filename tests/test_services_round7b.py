"""specialist position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_recycling_emissions as svc
from manifestline.engine import Engine


def test_leather_hide_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "leather_hide_consignment",
        reference="LEA-710",
        hide_kind="bovine",
        process_stage="wet_blue",
        pallet_count=26,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "leather_hide_consignment", pid)
    walk("leather_hide_grading_inspection", "passed")
    walk("leather_hide_grading_inspection", "passed")
    walk("leather_hide_grading_inspection", "passed")
    walk("leather_hide_grading_inspection", "failed")
    walk("leather_hide_pallet_lot", "shipped", hide_count=12500, lot_cents=8000000)
    walk("leather_hide_pallet_lot", "sorted", hide_count=999, lot_cents=999)
    walk("leather_warehouse_receipt", "stored", pallet_count=20)
    walk("leather_warehouse_receipt", "expected", pallet_count=999)
    walk("leather_wet_blue_drum_batch", "graded", hide_count=9000)
    walk("leather_wet_blue_drum_batch", "queued", hide_count=999)
    assert svc.leather_hide_consignment_position(engine, ACTOR, pid) == {
        "reference": "LEA-710",
        "hide_kind": "bovine",
        "process_stage": "wet_blue",
        "pallet_count": 26,
        "shipped_hides": 12500,
        "shipped_lot_cents": 8000000,
        "stored_pallets": 20,
        "stored_pallet_bp": 7692,
        "graded_wet_blue_hides": 9000,
        "grading_pass_bp": 7500,
        "failed_grading_inspections": 1,
    }


def test_natural_rubber_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "natural_rubber_consignment",
        reference="RUB-220",
        rubber_grade="tsr20",
        pack_form="bale",
        bale_count=1100,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "natural_rubber_consignment", pid)
    walk("natural_rubber_dirt_content_test", "passed")
    walk("natural_rubber_dirt_content_test", "passed")
    walk("natural_rubber_dirt_content_test", "failed")
    walk("natural_rubber_bale_lot", "shipped", bale_count=825, lot_cents=3465000)
    walk("natural_rubber_bale_lot", "pressed", bale_count=999, lot_cents=999)
    walk("natural_rubber_warehouse_receipt", "stored", pallet_count=40)
    walk("natural_rubber_warehouse_receipt", "expected", pallet_count=999)
    walk("natural_rubber_latex_tank_loading", "sealed", loaded_grams=18000000)
    walk("natural_rubber_latex_tank_loading", "inspected", loaded_grams=999)
    assert svc.natural_rubber_consignment_position(engine, ACTOR, pid) == {
        "reference": "RUB-220",
        "rubber_grade": "tsr20",
        "pack_form": "bale",
        "bale_count": 1100,
        "shipped_bales": 825,
        "shipped_lot_cents": 3465000,
        "shipped_bale_bp": 7500,
        "stored_pallets": 40,
        "sealed_latex_grams": 18000000,
        "dirt_test_pass_bp": 6667,
        "failed_dirt_tests": 1,
    }


def test_ship_recycling_project_position(engine: Engine, seed) -> None:
    parent = seed(
        "ship_recycling_project",
        reference="REC-330",
        vessel_kind="bulk_carrier",
        yard_name="North Yard",
        lightweight_grams=18400000000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "ship_recycling_project", pid)
    walk("ship_recycling_inventory", "passed")
    walk("ship_recycling_inventory", "passed")
    walk("ship_recycling_inventory", "passed")
    walk("ship_recycling_inventory", "failed")
    walk(
        "ship_recycling_steel_lot",
        "shipped",
        lot_weight_grams=13800000000,
        lot_cents=531300000,
    )
    walk("ship_recycling_steel_lot", "cut", lot_weight_grams=999, lot_cents=999)
    walk(
        "ship_recycling_waste_disposal",
        "certified",
        waste_grams=640000000,
        disposal_cents=39040000,
    )
    walk("ship_recycling_waste_disposal", "collected", waste_grams=999, disposal_cents=999)
    walk("ship_recycling_equipment_resale", "sold", resale_cents=48500000)
    walk("ship_recycling_equipment_resale", "listed", resale_cents=999)
    assert svc.ship_recycling_project_position(engine, ACTOR, pid) == {
        "reference": "REC-330",
        "vessel_kind": "bulk_carrier",
        "yard_name": "North Yard",
        "lightweight_grams": 18400000000,
        "shipped_steel_grams": 13800000000,
        "shipped_steel_cents": 531300000,
        "recovered_steel_bp": 7500,
        "certified_waste_grams": 640000000,
        "waste_disposal_cents": 39040000,
        "equipment_resale_cents": 48500000,
        "inventory_pass_bp": 7500,
        "failed_inventories": 1,
    }


def test_emissions_voyage_account_position(engine: Engine, seed) -> None:
    parent = seed(
        "emissions_voyage_account",
        reference="EMI-440",
        scheme="eu_ets",
        vessel_name="MV Aurora",
        voyage_count=12,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "emissions_voyage_account", pid)
    walk("emissions_surcharge_invoice", "overdue")
    walk("emissions_surcharge_invoice", "overdue")
    walk("emissions_surcharge_invoice", "issued")
    walk(
        "emissions_allowance_purchase",
        "settled",
        allowance_count=9000,
        purchase_cents=75600000,
    )
    walk("emissions_allowance_purchase", "ordered", allowance_count=999, purchase_cents=999)
    walk("emissions_monitoring_report", "passed", co2_grams=12480000000)
    walk("emissions_monitoring_report", "drafted", co2_grams=999)
    walk(
        "emissions_allowance_surrender",
        "accepted",
        allowance_count=6750,
        shortfall_count=250,
    )
    walk("emissions_allowance_surrender", "calculated", allowance_count=999, shortfall_count=999)
    assert svc.emissions_voyage_account_position(engine, ACTOR, pid) == {
        "reference": "EMI-440",
        "scheme": "eu_ets",
        "vessel_name": "MV Aurora",
        "voyage_count": 12,
        "settled_allowances": 9000,
        "allowance_purchase_cents": 75600000,
        "verified_co2_grams": 12480000000,
        "surrendered_allowances": 6750,
        "surrender_shortfall": 250,
        "surrendered_bp": 7500,
        "overdue_surcharge_invoices": 2,
    }


def test_solar_panel_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "solar_panel_consignment",
        reference="SOL-550",
        module_kind="monocrystalline",
        pallet_count=594,
        module_count=18400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "solar_panel_consignment", pid)
    walk("solar_panel_microcrack_inspection", "passed")
    walk("solar_panel_microcrack_inspection", "passed")
    walk("solar_panel_microcrack_inspection", "passed")
    walk("solar_panel_microcrack_inspection", "failed")
    walk("solar_panel_pallet_lot", "shipped", module_count=13800, lot_cents=94530000)
    walk("solar_panel_pallet_lot", "stacked", module_count=999, lot_cents=999)
    walk("solar_panel_warehouse_receipt", "stored", pallet_count=120)
    walk("solar_panel_warehouse_receipt", "expected", pallet_count=999)
    walk("solar_panel_warranty_registration", "confirmed", serial_count=13800)
    walk("solar_panel_warranty_registration", "drafted", serial_count=999)
    assert svc.solar_panel_consignment_position(engine, ACTOR, pid) == {
        "reference": "SOL-550",
        "module_kind": "monocrystalline",
        "pallet_count": 594,
        "module_count": 18400,
        "shipped_modules": 13800,
        "shipped_lot_cents": 94530000,
        "shipped_module_bp": 7500,
        "stored_pallets": 120,
        "confirmed_warranty_serials": 13800,
        "microcrack_pass_bp": 7500,
        "failed_microcrack_inspections": 1,
    }


def test_spice_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "spice_consignment",
        reference="SPI-660",
        spice_kind="black_pepper",
        pack_form="jute_bag",
        bag_count=3200,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "spice_consignment", pid)
    walk("spice_residue_test", "passed")
    walk("spice_residue_test", "passed")
    walk("spice_residue_test", "failed")
    walk("spice_bag_lot", "shipped", bag_count=2400, lot_cents=3480000)
    walk("spice_bag_lot", "cleaned", bag_count=999, lot_cents=999)
    walk("spice_warehouse_receipt", "stored", pallet_count=90)
    walk("spice_warehouse_receipt", "expected", pallet_count=999)
    walk("spice_auction_lot", "settled", hammer_cents=5200000)
    walk("spice_auction_lot", "offered", hammer_cents=999)
    assert svc.spice_consignment_position(engine, ACTOR, pid) == {
        "reference": "SPI-660",
        "spice_kind": "black_pepper",
        "pack_form": "jute_bag",
        "bag_count": 3200,
        "shipped_bags": 2400,
        "shipped_lot_cents": 3480000,
        "shipped_bag_bp": 7500,
        "stored_pallets": 90,
        "auction_hammer_cents": 5200000,
        "residue_test_pass_bp": 6667,
        "failed_residue_tests": 1,
    }


def test_tobacco_leaf_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "tobacco_leaf_consignment",
        reference="TOB-770",
        leaf_kind="flue_cured",
        pack_form="case",
        case_count=840,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "tobacco_leaf_consignment", pid)
    walk("tobacco_leaf_moisture_test", "passed")
    walk("tobacco_leaf_moisture_test", "passed")
    walk("tobacco_leaf_moisture_test", "passed")
    walk("tobacco_leaf_moisture_test", "failed")
    walk("tobacco_leaf_case_pack", "shipped", case_count=630, packing_cents=2425500)
    walk("tobacco_leaf_case_pack", "graded", case_count=999, packing_cents=999)
    walk("tobacco_leaf_bonded_warehouse_receipt", "stored", case_count=210)
    walk("tobacco_leaf_bonded_warehouse_receipt", "expected", case_count=999)
    walk("tobacco_leaf_excise_movement", "discharged", movement_cents=460800)
    walk("tobacco_leaf_excise_movement", "declared", movement_cents=999)
    assert svc.tobacco_leaf_consignment_position(engine, ACTOR, pid) == {
        "reference": "TOB-770",
        "leaf_kind": "flue_cured",
        "pack_form": "case",
        "case_count": 840,
        "shipped_cases": 630,
        "case_packing_cents": 2425500,
        "shipped_case_bp": 7500,
        "bonded_stored_cases": 210,
        "discharged_excise_cents": 460800,
        "moisture_test_pass_bp": 7500,
        "failed_moisture_tests": 1,
    }


def test_wool_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "wool_consignment",
        reference="WOL-880",
        wool_kind="merino",
        micron_class="superfine",
        bale_count=480,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "wool_consignment", pid)
    walk("wool_core_test_certificate", "passed")
    walk("wool_core_test_certificate", "passed")
    walk("wool_core_test_certificate", "failed")
    walk("wool_bale_lot", "shipped", bale_count=360, lot_cents=8640000)
    walk("wool_bale_lot", "classed", bale_count=999, lot_cents=999)
    walk("wool_warehouse_receipt", "stored", bale_count=96)
    walk("wool_warehouse_receipt", "expected", bale_count=999)
    walk("wool_scouring_run", "baled", clean_grams=15252000)
    walk("wool_scouring_run", "queued", clean_grams=999)
    assert svc.wool_consignment_position(engine, ACTOR, pid) == {
        "reference": "WOL-880",
        "wool_kind": "merino",
        "micron_class": "superfine",
        "bale_count": 480,
        "shipped_bales": 360,
        "shipped_lot_cents": 8640000,
        "shipped_bale_bp": 7500,
        "stored_bales": 96,
        "scoured_clean_grams": 15252000,
        "core_test_pass_bp": 6667,
        "failed_core_tests": 1,
    }
