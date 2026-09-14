"""specialist position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_materials_trade as svc
from manifestline.engine import Engine


def test_aluminium_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "aluminium_consignment",
        reference="ALU-710",
        product_form="ingot",
        alloy_series="series_6000",
        bundle_count=50,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "aluminium_consignment", pid)
    walk("aluminium_coil_inspection", "passed")
    walk("aluminium_coil_inspection", "passed")
    walk("aluminium_coil_inspection", "failed")
    walk("aluminium_ingot_bundle", "shipped", ingot_count=1250, bundle_cents=210000)
    walk("aluminium_ingot_bundle", "assembled", ingot_count=999, bundle_cents=999)
    walk("aluminium_warehouse_receipt", "stored", pallet_count=44)
    walk("aluminium_warehouse_receipt", "expected", pallet_count=999)
    walk("aluminium_scrap_bale", "shipped", bale_count=18)
    walk("aluminium_scrap_bale", "collected", bale_count=999)
    assert svc.aluminium_consignment_position(engine, ACTOR, pid) == {
        "reference": "ALU-710",
        "product_form": "ingot",
        "alloy_series": "series_6000",
        "bundle_count": 50,
        "shipped_ingots": 1250,
        "shipped_bundle_cents": 210000,
        "stored_pallets": 44,
        "shipped_scrap_bales": 18,
        "coil_inspection_pass_bp": 6667,
        "failed_coil_inspections": 1,
    }


def test_cotton_contract_position(engine: Engine, seed) -> None:
    parent = seed(
        "cotton_contract",
        reference="COT-220",
        staple_class="long",
        origin_region="west_africa",
        bale_count=480,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "cotton_contract", pid)
    walk("cotton_fibre_test", "certified")
    walk("cotton_fibre_test", "certified")
    walk("cotton_fibre_test", "failed")
    walk("cotton_bale_lot", "shipped", bale_count=360, lot_cents=888000)
    walk("cotton_bale_lot", "assembled", bale_count=999, lot_cents=999)
    walk("cotton_warehouse_receipt", "stored", bale_count=96)
    walk("cotton_warehouse_receipt", "expected", bale_count=999)
    walk("cotton_gin_run", "completed", seed_cotton_grams=54000000)
    walk("cotton_gin_run", "scheduled", seed_cotton_grams=999)
    assert svc.cotton_contract_position(engine, ACTOR, pid) == {
        "reference": "COT-220",
        "staple_class": "long",
        "origin_region": "west_africa",
        "bale_count": 480,
        "shipped_bales": 360,
        "shipped_lot_cents": 888000,
        "stored_bales": 96,
        "ginned_seed_cotton_grams": 54000000,
        "shipped_bale_bp": 7500,
        "failed_fibre_tests": 1,
    }


def test_glass_ceramic_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "glass_ceramic_consignment",
        reference="GLS-330",
        product_family="float_glass",
        fragility="fragile",
        crate_count=320,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "glass_ceramic_consignment", pid)
    walk("glass_ceramic_breakage_inspection", "passed")
    walk("glass_ceramic_breakage_inspection", "passed")
    walk("glass_ceramic_breakage_inspection", "passed")
    walk("glass_ceramic_breakage_inspection", "failed")
    walk("glass_ceramic_crate_pack", "shipped", crate_count=288, packing_cents=691200)
    walk("glass_ceramic_crate_pack", "planned", crate_count=999, packing_cents=999)
    walk("glass_ceramic_kiln_batch", "graded", tile_count=12400)
    walk("glass_ceramic_kiln_batch", "queued", tile_count=999)
    walk("glass_ceramic_showroom_delivery", "signed", piece_count=640)
    walk("glass_ceramic_showroom_delivery", "planned", piece_count=999)
    assert svc.glass_ceramic_consignment_position(engine, ACTOR, pid) == {
        "reference": "GLS-330",
        "product_family": "float_glass",
        "fragility": "fragile",
        "crate_count": 320,
        "shipped_crates": 288,
        "crate_packing_cents": 691200,
        "graded_tiles": 12400,
        "delivered_showroom_pieces": 640,
        "breakage_inspection_pass_bp": 7500,
        "failed_breakage_inspections": 1,
    }


def test_cruise_supply_order_position(engine: Engine, seed) -> None:
    parent = seed(
        "cruise_supply_order",
        reference="CRU-440",
        supply_category="provisions",
        service_window="turnaround",
        pallet_count=86,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "cruise_supply_order", pid)
    walk("cruise_supply_cold_chain_check", "passed")
    walk("cruise_supply_cold_chain_check", "failed")
    walk("cruise_supply_provision_lot", "accepted", case_count=1720, lot_cents=1247000)
    walk("cruise_supply_provision_lot", "picked", case_count=999, lot_cents=999)
    walk("cruise_supply_bonded_store_issue", "reconciled", bottle_count=960)
    walk("cruise_supply_bonded_store_issue", "requested", bottle_count=999)
    walk("cruise_supply_waste_offload", "certified", waste_grams=8400000)
    walk("cruise_supply_waste_offload", "declared", waste_grams=999)
    assert svc.cruise_supply_order_position(engine, ACTOR, pid) == {
        "reference": "CRU-440",
        "supply_category": "provisions",
        "service_window": "turnaround",
        "pallet_count": 86,
        "loaded_provision_cases": 1720,
        "loaded_provision_cents": 1247000,
        "issued_bonded_bottles": 960,
        "offloaded_waste_grams": 8400000,
        "cold_chain_pass_bp": 5000,
        "failed_cold_chain_checks": 1,
    }


def test_steel_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "steel_shipment",
        reference="STL-550",
        product_form="coil",
        grade_name="s355",
        weight_grams=48000000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "steel_shipment", pid)
    walk("mill_certificate", "verified")
    walk("mill_certificate", "verified")
    walk("mill_certificate", "rejected")
    walk("steel_coil", "loaded", weight_grams=36000000, value_cents=2840000)
    walk("steel_coil", "received", weight_grams=999, value_cents=999)
    walk("steel_bundle", "delivered", piece_count=840)
    walk("steel_bundle", "packed", piece_count=999)
    walk("steel_storage_lot", "overdue", bay_count=12)
    walk("steel_storage_lot", "booked", bay_count=999)
    assert svc.steel_shipment_position(engine, ACTOR, pid) == {
        "reference": "STL-550",
        "product_form": "coil",
        "grade_name": "s355",
        "weight_grams": 48000000,
        "loaded_coil_weight_grams": 36000000,
        "loaded_coil_value_cents": 2840000,
        "loaded_bundle_pieces": 840,
        "stored_bays": 12,
        "loaded_weight_bp": 7500,
        "rejected_mill_certificates": 1,
    }


def test_timber_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "timber_shipment",
        reference="TIM-660",
        species="pine",
        origin_forest="north_concession",
        log_count=2400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "timber_shipment", pid)
    walk("timber_grading_report", "final")
    walk("timber_grading_report", "final")
    walk("timber_grading_report", "disputed")
    walk("log_yard_receipt", "stored", received_log_count=1800, storage_cents=432000)
    walk("log_yard_receipt", "booked", received_log_count=999, storage_cents=999)
    walk("kiln_drying_batch", "reached_target", duration_hours=96, drying_cents=1533600)
    walk("kiln_drying_batch", "scheduled", duration_hours=999, drying_cents=999)
    walk("log_scaling_record", "closed", log_count=2350)
    walk("log_scaling_record", "recorded", log_count=999)
    assert svc.timber_shipment_position(engine, ACTOR, pid) == {
        "reference": "TIM-660",
        "species": "pine",
        "origin_forest": "north_concession",
        "log_count": 2400,
        "received_logs": 1800,
        "yard_storage_cents": 432000,
        "kiln_drying_hours": 96,
        "kiln_drying_cents": 1533600,
        "scaled_logs": 2350,
        "received_log_bp": 7500,
        "grading_final_bp": 6667,
        "disputed_grading_reports": 1,
    }


def test_produce_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "produce_shipment",
        reference="PRO-770",
        commodity="mango",
        variety="keitt",
        freight_cents=1454600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "produce_shipment", pid)
    walk("packhouse_grading_record", "completed")
    walk("packhouse_grading_record", "disputed")
    walk("produce_harvest_lot", "shipped", crate_count=1750, net_grams=26400000)
    walk("produce_harvest_lot", "registered", crate_count=999, net_grams=999)
    walk("produce_precooling_record", "reached_target", duration_minutes=420, cost_cents=186000)
    walk("produce_precooling_record", "scheduled", duration_minutes=999, cost_cents=999)
    walk("produce_dispatch_note", "arrived", crate_count=1400)
    walk("produce_dispatch_note", "drafted", crate_count=999)
    assert svc.produce_shipment_position(engine, ACTOR, pid) == {
        "reference": "PRO-770",
        "commodity": "mango",
        "variety": "keitt",
        "freight_cents": 1454600,
        "shipped_harvest_crates": 1750,
        "shipped_harvest_grams": 26400000,
        "precooling_minutes": 420,
        "precooling_cents": 186000,
        "dispatched_crates": 1400,
        "dispatched_crate_bp": 8000,
        "disputed_grading_records": 1,
    }


def test_wine_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "wine_shipment",
        reference="WIN-880",
        beverage_type="wine",
        case_count=800,
        bottle_count=9600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "wine_shipment", pid)
    walk("wine_cellar_temperature_check", "passed")
    walk("wine_cellar_temperature_check", "passed")
    walk("wine_cellar_temperature_check", "failed")
    walk("wine_case_lot", "dispatched", case_count=600, bottle_count=7200)
    walk("wine_case_lot", "received", case_count=999, bottle_count=999)
    walk("spirits_excise_record", "approved", duty_cents=1740480)
    walk("spirits_excise_record", "drafted", duty_cents=999)
    walk("wine_distribution_order", "delivered", case_count=540)
    walk("wine_distribution_order", "drafted", case_count=999)
    assert svc.wine_shipment_position(engine, ACTOR, pid) == {
        "reference": "WIN-880",
        "beverage_type": "wine",
        "case_count": 800,
        "bottle_count": 9600,
        "dispatched_cases": 600,
        "dispatched_bottles": 7200,
        "approved_excise_duty_cents": 1740480,
        "delivered_distribution_cases": 540,
        "dispatched_bottle_bp": 7500,
        "cellar_temperature_pass_bp": 6667,
        "failed_temperature_checks": 1,
    }
