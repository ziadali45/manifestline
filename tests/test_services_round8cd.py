"""specialist/8d position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_nut_oil as svc_d
from manifestline import services_ore_grain as svc_c
from manifestline.engine import Engine


def test_iron_ore_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "iron_ore_shipment",
        reference="IRO-810",
        ore_kind="magnetite",
        grade_class="sinter_fines",
        wagon_count=240,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "iron_ore_shipment", pid)
    walk("iron_ore_assay_certificate", "passed")
    walk("iron_ore_assay_certificate", "passed")
    walk("iron_ore_assay_certificate", "passed")
    walk("iron_ore_assay_certificate", "failed")
    walk("iron_ore_stockpile_lot", "loaded", wagon_count=180, handling_cents=4320000)
    walk("iron_ore_stockpile_lot", "sampled", wagon_count=999, handling_cents=999)
    walk("iron_ore_port_stockyard_receipt", "stored", wagon_count=70)
    walk("iron_ore_port_stockyard_receipt", "reclaimed", wagon_count=50)
    walk("iron_ore_port_stockyard_receipt", "expected", wagon_count=999)
    walk("iron_ore_ship_loader_run", "completed", loaded_grams=54000000000)
    walk("iron_ore_ship_loader_run", "queued", loaded_grams=999)
    assert svc_c.iron_ore_shipment_position(engine, ACTOR, pid) == {
        "reference": "IRO-810",
        "ore_kind": "magnetite",
        "grade_class": "sinter_fines",
        "wagon_count": 240,
        "loaded_lot_wagon_count": 180,
        "loaded_lot_cents": 4320000,
        "loaded_lot_bp": 7500,
        "stored_wagon_count": 120,
        "loaded_grams": 54000000000,
        "assay_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_coking_coal_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "coking_coal_shipment",
        reference="COK-820",
        coal_kind="semi_hard",
        rank_class="premium",
        wagon_count=320,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "coking_coal_shipment", pid)
    walk("coking_coal_quality_certificate", "passed")
    walk("coking_coal_quality_certificate", "passed")
    walk("coking_coal_quality_certificate", "failed")
    walk("coking_coal_wash_lot", "stockpiled", wagon_count=240, washing_cents=2880000)
    walk("coking_coal_wash_lot", "washed", wagon_count=999, washing_cents=999)
    walk("coking_coal_stockpile_receipt", "stored", wagon_count=90)
    walk("coking_coal_stockpile_receipt", "reclaimed", wagon_count=60)
    walk("coking_coal_stockpile_receipt", "expected", wagon_count=999)
    walk("coking_coal_port_loading_order", "completed", loaded_grams=38400000000)
    walk("coking_coal_port_loading_order", "requested", loaded_grams=999)
    assert svc_c.coking_coal_shipment_position(engine, ACTOR, pid) == {
        "reference": "COK-820",
        "coal_kind": "semi_hard",
        "rank_class": "premium",
        "wagon_count": 320,
        "stockpiled_lot_wagon_count": 240,
        "stockpiled_lot_cents": 2880000,
        "stockpiled_lot_bp": 7500,
        "stored_wagon_count": 150,
        "loaded_grams": 38400000000,
        "assay_pass_bp": 6667,
        "failed_assays": 1,
    }


def test_wood_pellet_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "wood_pellet_shipment",
        reference="WPL-830",
        pellet_kind="torrefied",
        certification_class="enplus_a2",
        bag_count=8000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "wood_pellet_shipment", pid)
    walk("wood_pellet_quality_certificate", "passed")
    walk("wood_pellet_quality_certificate", "passed")
    walk("wood_pellet_quality_certificate", "passed")
    walk("wood_pellet_quality_certificate", "failed")
    walk("wood_pellet_production_lot", "bagged", bag_count=6000, production_cents=5400000)
    walk("wood_pellet_production_lot", "screened", bag_count=999, production_cents=999)
    walk("wood_pellet_silo_receipt", "stored", bag_count=1500)
    walk("wood_pellet_silo_receipt", "released", bag_count=500)
    walk("wood_pellet_silo_receipt", "expected", bag_count=999)
    walk("wood_pellet_bagging_run", "palletised", bagged_grams=90000000)
    walk("wood_pellet_bagging_run", "queued", bagged_grams=999)
    assert svc_c.wood_pellet_shipment_position(engine, ACTOR, pid) == {
        "reference": "WPL-830",
        "pellet_kind": "torrefied",
        "certification_class": "enplus_a2",
        "bag_count": 8000,
        "bagged_lot_bag_count": 6000,
        "bagged_lot_cents": 5400000,
        "bagged_lot_bp": 7500,
        "stored_bag_count": 2000,
        "bagged_grams": 90000000,
        "assay_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_wheat_export_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "wheat_export_shipment",
        reference="WHT-840",
        wheat_kind="durum",
        grade_class="grade_two",
        wagon_count=400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "wheat_export_shipment", pid)
    walk("wheat_quality_certificate", "passed")
    walk("wheat_quality_certificate", "passed")
    walk("wheat_quality_certificate", "failed")
    walk("wheat_elevator_lot", "shipped", wagon_count=300, handling_cents=1800000)
    walk("wheat_elevator_lot", "cleaned", wagon_count=999, handling_cents=999)
    walk("wheat_silo_receipt", "stored", wagon_count=110)
    walk("wheat_silo_receipt", "released", wagon_count=70)
    walk("wheat_silo_receipt", "expected", wagon_count=999)
    walk("wheat_barge_loading_order", "completed", loaded_grams=27000000000)
    walk("wheat_barge_loading_order", "requested", loaded_grams=999)
    assert svc_c.wheat_export_shipment_position(engine, ACTOR, pid) == {
        "reference": "WHT-840",
        "wheat_kind": "durum",
        "grade_class": "grade_two",
        "wagon_count": 400,
        "shipped_lot_wagon_count": 300,
        "shipped_lot_cents": 1800000,
        "shipped_lot_bp": 7500,
        "stored_wagon_count": 180,
        "loaded_grams": 27000000000,
        "assay_pass_bp": 6667,
        "failed_assays": 1,
    }


def test_rice_export_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "rice_export_shipment",
        reference="RIC-850",
        rice_kind="basmati",
        grade_class="premium",
        bag_count=12000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "rice_export_shipment", pid)
    walk("rice_quality_certificate", "passed")
    walk("rice_quality_certificate", "passed")
    walk("rice_quality_certificate", "passed")
    walk("rice_quality_certificate", "failed")
    walk("rice_milling_lot", "bagged", bag_count=9000, milling_cents=6300000)
    walk("rice_milling_lot", "polished", bag_count=999, milling_cents=999)
    walk("rice_warehouse_receipt", "stored", bag_count=2000)
    walk("rice_warehouse_receipt", "released", bag_count=1000)
    walk("rice_warehouse_receipt", "expected", bag_count=999)
    walk("rice_container_stuffing_order", "despatched", stuffed_grams=450000000)
    walk("rice_container_stuffing_order", "requested", stuffed_grams=999)
    assert svc_c.rice_export_shipment_position(engine, ACTOR, pid) == {
        "reference": "RIC-850",
        "rice_kind": "basmati",
        "grade_class": "premium",
        "bag_count": 12000,
        "bagged_lot_bag_count": 9000,
        "bagged_lot_cents": 6300000,
        "bagged_lot_bp": 7500,
        "stored_bag_count": 3000,
        "stuffed_grams": 450000000,
        "assay_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_barley_malt_shipment_position(engine: Engine, seed) -> None:
    parent = seed(
        "barley_malt_shipment",
        reference="BAR-860",
        malt_kind="pilsner",
        barley_class="two_row",
        bag_count=6000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "barley_malt_shipment", pid)
    walk("barley_malt_analysis_certificate", "passed")
    walk("barley_malt_analysis_certificate", "passed")
    walk("barley_malt_analysis_certificate", "failed")
    walk("barley_malting_lot", "bagged", bag_count=4500, malting_cents=3600000)
    walk("barley_malting_lot", "kilned", bag_count=999, malting_cents=999)
    walk("barley_malt_silo_receipt", "stored", bag_count=1200)
    walk("barley_malt_silo_receipt", "released", bag_count=600)
    walk("barley_malt_silo_receipt", "expected", bag_count=999)
    walk("barley_kilning_run", "cooled", kilned_grams=225000000)
    walk("barley_kilning_run", "queued", kilned_grams=999)
    assert svc_c.barley_malt_shipment_position(engine, ACTOR, pid) == {
        "reference": "BAR-860",
        "malt_kind": "pilsner",
        "barley_class": "two_row",
        "bag_count": 6000,
        "bagged_lot_bag_count": 4500,
        "bagged_lot_cents": 3600000,
        "bagged_lot_bp": 7500,
        "stored_bag_count": 1800,
        "kilned_grams": 225000000,
        "assay_pass_bp": 6667,
        "failed_assays": 1,
    }


def test_cashew_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "cashew_consignment",
        reference="CSH-870",
        kernel_grade="w320",
        process_kind="roasted",
        carton_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "cashew_consignment", pid)
    walk("cashew_kernel_grading", "passed")
    walk("cashew_kernel_grading", "passed")
    walk("cashew_kernel_grading", "passed")
    walk("cashew_kernel_grading", "failed")
    walk("cashew_raw_nut_lot", "peeled", bag_count=1400, lot_cents=8400000)
    walk("cashew_raw_nut_lot", "shelled", bag_count=999, lot_cents=999)
    walk("cashew_warehouse_receipt", "stored", carton_count=400)
    walk("cashew_warehouse_receipt", "released", carton_count=200)
    walk("cashew_warehouse_receipt", "expected", carton_count=999)
    walk("cashew_vacuum_packing_run", "cartoned", carton_count=1500, packed_grams=15000000)
    walk("cashew_vacuum_packing_run", "sealed", carton_count=999, packed_grams=999)
    assert svc_d.cashew_consignment_position(engine, ACTOR, pid) == {
        "reference": "CSH-870",
        "kernel_grade": "w320",
        "process_kind": "roasted",
        "carton_count": 2000,
        "peeled_bags": 1400,
        "peeled_lot_cents": 8400000,
        "cartoned_cartons": 1500,
        "cartoned_packed_grams": 15000000,
        "cartoned_cartons_bp": 7500,
        "stored_cartons": 600,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }


def test_pistachio_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "pistachio_consignment",
        reference="PST-880",
        variety_kind="kerman",
        format_kind="roasted_salted",
        pack_count=10000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "pistachio_consignment", pid)
    walk("pistachio_aflatoxin_assay", "passed")
    walk("pistachio_aflatoxin_assay", "passed")
    walk("pistachio_aflatoxin_assay", "failed")
    walk("pistachio_harvest_lot", "sorted", bin_count=640, lot_cents=9600000)
    walk("pistachio_harvest_lot", "dried", bin_count=999, lot_cents=999)
    walk("pistachio_cold_store_receipt", "chilled", pallet_count=80)
    walk("pistachio_cold_store_receipt", "released", pallet_count=40)
    walk("pistachio_cold_store_receipt", "expected", pallet_count=999)
    walk("pistachio_retail_packing_order", "despatched", pack_count=7500, packed_grams=3750000)
    walk("pistachio_retail_packing_order", "sealed", pack_count=999, packed_grams=999)
    assert svc_d.pistachio_consignment_position(engine, ACTOR, pid) == {
        "reference": "PST-880",
        "variety_kind": "kerman",
        "format_kind": "roasted_salted",
        "pack_count": 10000,
        "sorted_bins": 640,
        "sorted_lot_cents": 9600000,
        "despatched_packs": 7500,
        "despatched_packed_grams": 3750000,
        "despatched_packs_bp": 7500,
        "chilled_pallets": 120,
        "test_pass_bp": 6667,
        "failed_tests": 1,
    }


def test_olive_oil_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "olive_oil_consignment",
        reference="OLV-890",
        oil_grade="extra_virgin",
        harvest_kind="early",
        bottle_count=24000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "olive_oil_consignment", pid)
    walk("olive_oil_acidity_assay", "passed")
    walk("olive_oil_acidity_assay", "passed")
    walk("olive_oil_acidity_assay", "passed")
    walk("olive_oil_acidity_assay", "failed")
    walk("olive_pressing_batch", "settled", oil_grams=18000000, pressing_cents=5400000)
    walk("olive_pressing_batch", "pressed", oil_grams=999, pressing_cents=999)
    walk("olive_oil_tank_storage", "stored", tank_count=12)
    walk("olive_oil_tank_storage", "drawn", tank_count=6)
    walk("olive_oil_tank_storage", "expected", tank_count=999)
    walk("olive_oil_bottling_run", "labelled", bottle_count=18000, filled_grams=13500000)
    walk("olive_oil_bottling_run", "capped", bottle_count=999, filled_grams=999)
    assert svc_d.olive_oil_consignment_position(engine, ACTOR, pid) == {
        "reference": "OLV-890",
        "oil_grade": "extra_virgin",
        "harvest_kind": "early",
        "bottle_count": 24000,
        "settled_oil_grams": 18000000,
        "settled_lot_cents": 5400000,
        "labelled_bottles": 18000,
        "labelled_filled_grams": 13500000,
        "labelled_bottles_bp": 7500,
        "stored_tanks": 18,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }


def test_honey_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "honey_consignment",
        reference="HON-900",
        honey_kind="acacia",
        format_kind="bulk_drum",
        drum_count=400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "honey_consignment", pid)
    walk("honey_moisture_assay", "passed")
    walk("honey_moisture_assay", "passed")
    walk("honey_moisture_assay", "failed")
    walk("honey_harvest_lot", "settled", frame_count=3200, lot_cents=4800000)
    walk("honey_harvest_lot", "strained", frame_count=999, lot_cents=999)
    walk("honey_warehouse_receipt", "stored", pallet_count=60)
    walk("honey_warehouse_receipt", "released", pallet_count=30)
    walk("honey_warehouse_receipt", "expected", pallet_count=999)
    walk("honey_drum_filling_run", "labelled", drum_count=300, filled_grams=90000000)
    walk("honey_drum_filling_run", "sealed", drum_count=999, filled_grams=999)
    assert svc_d.honey_consignment_position(engine, ACTOR, pid) == {
        "reference": "HON-900",
        "honey_kind": "acacia",
        "format_kind": "bulk_drum",
        "drum_count": 400,
        "settled_frames": 3200,
        "settled_lot_cents": 4800000,
        "labelled_drums": 300,
        "labelled_filled_grams": 90000000,
        "labelled_drums_bp": 7500,
        "stored_pallets": 90,
        "test_pass_bp": 6667,
        "failed_tests": 1,
    }


def test_cork_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "cork_consignment",
        reference="CRK-910",
        cork_kind="natural_stopper",
        grade_kind="premium",
        bale_count=1600,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "cork_consignment", pid)
    walk("cork_tca_screening_certificate", "passed")
    walk("cork_tca_screening_certificate", "passed")
    walk("cork_tca_screening_certificate", "passed")
    walk("cork_tca_screening_certificate", "failed")
    walk("cork_bark_harvest_lot", "graded", plank_count=12000, lot_cents=7200000)
    walk("cork_bark_harvest_lot", "dried", plank_count=999, lot_cents=999)
    walk("cork_warehouse_receipt", "stored", bale_count=500)
    walk("cork_warehouse_receipt", "released", bale_count=250)
    walk("cork_warehouse_receipt", "expected", bale_count=999)
    walk("cork_bale_pressing_order", "despatched", bale_count=1200, pressed_grams=48000000)
    walk("cork_bale_pressing_order", "banded", bale_count=999, pressed_grams=999)
    assert svc_d.cork_consignment_position(engine, ACTOR, pid) == {
        "reference": "CRK-910",
        "cork_kind": "natural_stopper",
        "grade_kind": "premium",
        "bale_count": 1600,
        "graded_planks": 12000,
        "graded_lot_cents": 7200000,
        "despatched_bales": 1200,
        "despatched_pressed_grams": 48000000,
        "despatched_bales_bp": 7500,
        "stored_bales": 750,
        "test_pass_bp": 7500,
        "failed_tests": 1,
    }


def test_jute_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "jute_consignment",
        reference="JUT-920",
        fibre_kind="tossa",
        product_kind="hessian",
        bale_count=2000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "jute_consignment", pid)
    walk("jute_moisture_assay", "passed")
    walk("jute_moisture_assay", "passed")
    walk("jute_moisture_assay", "failed")
    walk("jute_fibre_lot", "spun", bale_count=1350, lot_cents=4050000)
    walk("jute_fibre_lot", "softened", bale_count=999, lot_cents=999)
    walk("jute_warehouse_receipt", "stored", bale_count=600)
    walk("jute_warehouse_receipt", "released", bale_count=300)
    walk("jute_warehouse_receipt", "expected", bale_count=999)
    walk("jute_baling_order", "despatched", bale_count=1500, baled_grams=67500000)
    walk("jute_baling_order", "banded", bale_count=999, baled_grams=999)
    assert svc_d.jute_consignment_position(engine, ACTOR, pid) == {
        "reference": "JUT-920",
        "fibre_kind": "tossa",
        "product_kind": "hessian",
        "bale_count": 2000,
        "spun_bales": 1350,
        "spun_lot_cents": 4050000,
        "despatched_bales": 1500,
        "despatched_baled_grams": 67500000,
        "despatched_bales_bp": 7500,
        "stored_bales": 900,
        "test_pass_bp": 6667,
        "failed_tests": 1,
    }
