"""specialist/8b position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR, child_walker
from manifestline import services_battery_minerals as svc_a
from manifestline import services_chemical_bulk as svc_b
from manifestline.engine import Engine


def test_lithium_brine_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "lithium_brine_consignment",
        reference="LIT-810",
        brine_kind="geothermal",
        product_form="hydroxide",
        tanker_count=48,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "lithium_brine_consignment", pid)
    walk("lithium_brine_assay_certificate", "passed")
    walk("lithium_brine_assay_certificate", "passed")
    walk("lithium_brine_assay_certificate", "passed")
    walk("lithium_brine_assay_certificate", "failed")
    walk("lithium_carbonate_lot", "shipped", bag_count=30, lot_cents=4725000)
    walk("lithium_carbonate_lot", "palletised", bag_count=999, lot_cents=999)
    walk("lithium_brine_tank_receipt", "stored", tank_count=14)
    walk("lithium_brine_tank_receipt", "released", tank_count=6)
    walk("lithium_brine_tank_receipt", "expected", tank_count=999)
    walk("lithium_hydroxide_conversion_run", "bagged", output_grams=18500000)
    walk("lithium_hydroxide_conversion_run", "queued", output_grams=999)
    assert svc_a.lithium_brine_consignment_position(engine, ACTOR, pid) == {
        "reference": "LIT-810",
        "brine_kind": "geothermal",
        "product_form": "hydroxide",
        "tanker_count": 48,
        "shipped_bag_count": 30,
        "shipped_lot_cents": 4725000,
        "shipped_bag_count_bp": 6250,
        "stored_tank_count": 20,
        "bagged_output_grams": 18500000,
        "assay_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_rare_earth_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "rare_earth_consignment",
        reference="RAR-820",
        oxide_kind="dysprosium",
        separation_stage="separated_oxide",
        drum_count=640,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "rare_earth_consignment", pid)
    walk("rare_earth_purity_assay", "passed")
    walk("rare_earth_purity_assay", "passed")
    walk("rare_earth_purity_assay", "failed")
    walk("rare_earth_oxide_lot", "shipped", drum_count=480, lot_cents=38400000)
    walk("rare_earth_oxide_lot", "sealed", drum_count=999, lot_cents=999)
    walk("rare_earth_bonded_warehouse_receipt", "stored", drum_count=90)
    walk("rare_earth_bonded_warehouse_receipt", "released", drum_count=30)
    walk("rare_earth_bonded_warehouse_receipt", "expected", drum_count=999)
    walk("rare_earth_separation_run", "drummed", oxide_grams=9600000)
    walk("rare_earth_separation_run", "queued", oxide_grams=999)
    assert svc_a.rare_earth_consignment_position(engine, ACTOR, pid) == {
        "reference": "RAR-820",
        "oxide_kind": "dysprosium",
        "separation_stage": "separated_oxide",
        "drum_count": 640,
        "shipped_drum_count": 480,
        "shipped_lot_cents": 38400000,
        "shipped_drum_count_bp": 7500,
        "stored_drum_count": 120,
        "drummed_oxide_grams": 9600000,
        "assay_pass_bp": 6667,
        "failed_assays": 1,
    }


def test_graphite_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "graphite_consignment",
        reference="GRA-830",
        graphite_kind="synthetic",
        mesh_class="micronised",
        bag_count=2400,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "graphite_consignment", pid)
    walk("graphite_carbon_assay", "passed")
    walk("graphite_carbon_assay", "passed")
    walk("graphite_carbon_assay", "passed")
    walk("graphite_carbon_assay", "passed")
    walk("graphite_carbon_assay", "failed")
    walk("graphite_flake_lot", "shipped", bag_count=1500, lot_cents=6750000)
    walk("graphite_flake_lot", "palletised", bag_count=999, lot_cents=999)
    walk("graphite_warehouse_receipt", "stored", pallet_count=75)
    walk("graphite_warehouse_receipt", "released", pallet_count=25)
    walk("graphite_warehouse_receipt", "expected", pallet_count=999)
    walk("graphite_spheronisation_run", "classified", spherical_grams=22500000)
    walk("graphite_spheronisation_run", "queued", spherical_grams=999)
    assert svc_a.graphite_consignment_position(engine, ACTOR, pid) == {
        "reference": "GRA-830",
        "graphite_kind": "synthetic",
        "mesh_class": "micronised",
        "bag_count": 2400,
        "shipped_bag_count": 1500,
        "shipped_lot_cents": 6750000,
        "shipped_bag_count_bp": 6250,
        "stored_pallet_count": 100,
        "classified_spherical_grams": 22500000,
        "assay_pass_bp": 8000,
        "failed_assays": 1,
    }


def test_phosphate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "phosphate_consignment",
        reference="PHO-840",
        phosphate_kind="dap",
        grade_class="premium",
        parcel_count=36,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "phosphate_consignment", pid)
    walk("phosphate_p2o5_assay", "passed")
    walk("phosphate_p2o5_assay", "passed")
    walk("phosphate_p2o5_assay", "passed")
    walk("phosphate_p2o5_assay", "passed")
    walk("phosphate_p2o5_assay", "passed")
    walk("phosphate_p2o5_assay", "failed")
    walk("phosphate_rock_lot", "shipped", parcel_count=27, lot_cents=9180000)
    walk("phosphate_rock_lot", "loaded", parcel_count=999, lot_cents=999)
    walk("phosphate_silo_storage_receipt", "stored", cell_count=11)
    walk("phosphate_silo_storage_receipt", "released", cell_count=4)
    walk("phosphate_silo_storage_receipt", "expected", cell_count=999)
    walk("phosphate_beneficiation_run", "dried", concentrate_grams=40500000)
    walk("phosphate_beneficiation_run", "queued", concentrate_grams=999)
    assert svc_a.phosphate_consignment_position(engine, ACTOR, pid) == {
        "reference": "PHO-840",
        "phosphate_kind": "dap",
        "grade_class": "premium",
        "parcel_count": 36,
        "shipped_parcel_count": 27,
        "shipped_lot_cents": 9180000,
        "shipped_parcel_count_bp": 7500,
        "stored_cell_count": 15,
        "dried_concentrate_grams": 40500000,
        "assay_pass_bp": 8333,
        "failed_assays": 1,
    }


def test_potash_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "potash_consignment",
        reference="POT-850",
        potash_kind="sop",
        grade_class="granular",
        bag_count=9000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "potash_consignment", pid)
    walk("potash_k2o_assay", "passed")
    walk("potash_k2o_assay", "passed")
    walk("potash_k2o_assay", "passed")
    walk("potash_k2o_assay", "failed")
    walk("potash_k2o_assay", "failed")
    walk("potash_granular_lot", "shipped", wagon_count=6750, lot_cents=25650000)
    walk("potash_granular_lot", "loaded", wagon_count=999, lot_cents=999)
    walk("potash_warehouse_receipt", "stored", bay_count=18)
    walk("potash_warehouse_receipt", "released", bay_count=7)
    walk("potash_warehouse_receipt", "expected", bay_count=999)
    walk("potash_flotation_run", "dried", concentrate_grams=33750000)
    walk("potash_flotation_run", "queued", concentrate_grams=999)
    assert svc_a.potash_consignment_position(engine, ACTOR, pid) == {
        "reference": "POT-850",
        "potash_kind": "sop",
        "grade_class": "granular",
        "bag_count": 9000,
        "shipped_wagon_count": 6750,
        "shipped_lot_cents": 25650000,
        "shipped_wagon_count_bp": 7500,
        "stored_bay_count": 25,
        "dried_concentrate_grams": 33750000,
        "assay_pass_bp": 6000,
        "failed_assays": 2,
    }


def test_ammonia_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "ammonia_consignment",
        reference="AMM-860",
        ammonia_kind="blue",
        cargo_form="refrigerated",
        tank_count=24,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "ammonia_consignment", pid)
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "passed")
    walk("ammonia_purity_assay", "failed")
    walk("ammonia_purity_assay", "failed")
    walk("ammonia_refrigerated_lot", "shipped", tank_count=15, lot_cents=14250000)
    walk("ammonia_refrigerated_lot", "loaded", tank_count=999, lot_cents=999)
    walk("ammonia_sphere_storage_receipt", "stored", sphere_count=9)
    walk("ammonia_sphere_storage_receipt", "released", sphere_count=3)
    walk("ammonia_sphere_storage_receipt", "expected", sphere_count=999)
    walk("ammonia_synthesis_run", "stored", ammonia_grams=27000000)
    walk("ammonia_synthesis_run", "queued", ammonia_grams=999)
    assert svc_a.ammonia_consignment_position(engine, ACTOR, pid) == {
        "reference": "AMM-860",
        "ammonia_kind": "blue",
        "cargo_form": "refrigerated",
        "tank_count": 24,
        "shipped_tank_count": 15,
        "shipped_lot_cents": 14250000,
        "shipped_tank_count_bp": 6250,
        "stored_sphere_count": 12,
        "stored_ammonia_grams": 27000000,
        "assay_pass_bp": 7778,
        "failed_assays": 2,
    }


def test_methanol_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "methanol_consignment",
        reference="MET-870",
        grade_kind="bio_methanol",
        carriage_kind="chemical_tanker",
        tank_count=40,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "methanol_consignment", pid)
    walk("methanol_purity_assay", "passed")
    walk("methanol_purity_assay", "passed")
    walk("methanol_purity_assay", "failed")
    walk("methanol_shore_tank_lot", "loaded", tank_count=30, lot_cents=10800000)
    walk("methanol_shore_tank_lot", "stored", tank_count=999, lot_cents=999)
    walk("methanol_tank_farm_receipt", "stored", tank_count=13)
    walk("methanol_tank_farm_receipt", "released", tank_count=5)
    walk("methanol_tank_farm_receipt", "expected", tank_count=999)
    walk("methanol_vapour_recovery_record", "completed", recovered_grams=450000)
    walk("methanol_vapour_recovery_record", "recovering", recovered_grams=999)
    assert svc_b.methanol_consignment_position(engine, ACTOR, pid) == {
        "reference": "MET-870",
        "grade_kind": "bio_methanol",
        "carriage_kind": "chemical_tanker",
        "tank_count": 40,
        "loaded_tank_count": 30,
        "loaded_lot_cents": 10800000,
        "loaded_tank_count_bp": 7500,
        "stored_tank_count": 18,
        "recovered_vapour_grams": 450000,
        "purity_assays_pass_bp": 6667,
        "failed_purity_assays": 1,
    }


def test_soda_ash_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "soda_ash_consignment",
        reference="SOD-880",
        soda_kind="dense",
        pack_kind="big_bag",
        bag_count=8000,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "soda_ash_consignment", pid)
    walk("soda_ash_assay_certificate", "passed")
    walk("soda_ash_assay_certificate", "passed")
    walk("soda_ash_assay_certificate", "passed")
    walk("soda_ash_assay_certificate", "failed")
    walk("soda_ash_silo_lot", "loaded", bag_count=5000, lot_cents=8750000)
    walk("soda_ash_silo_lot", "siloed", bag_count=999, lot_cents=999)
    walk("soda_ash_warehouse_receipt", "stored", bag_count=1200)
    walk("soda_ash_warehouse_receipt", "released", bag_count=300)
    walk("soda_ash_warehouse_receipt", "expected", bag_count=999)
    walk("soda_ash_bagging_run", "palletised", filled_grams=12500000)
    walk("soda_ash_bagging_run", "queued", filled_grams=999)
    assert svc_b.soda_ash_consignment_position(engine, ACTOR, pid) == {
        "reference": "SOD-880",
        "soda_kind": "dense",
        "pack_kind": "big_bag",
        "bag_count": 8000,
        "loaded_bag_count": 5000,
        "loaded_lot_cents": 8750000,
        "loaded_bag_count_bp": 6250,
        "stored_bag_count": 1500,
        "palletised_filled_grams": 12500000,
        "assays_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_salt_bulk_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "salt_bulk_consignment",
        reference="SAL-890",
        salt_kind="solar_salt",
        grade_kind="chlor_alkali",
        hold_count=8,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "salt_bulk_consignment", pid)
    walk("salt_purity_assay", "passed")
    walk("salt_purity_assay", "passed")
    walk("salt_purity_assay", "passed")
    walk("salt_purity_assay", "passed")
    walk("salt_purity_assay", "passed")
    walk("salt_purity_assay", "failed")
    walk("salt_purity_assay", "failed")
    walk("salt_stockpile_lot", "loaded", pile_count=6, lot_cents=3240000)
    walk("salt_stockpile_lot", "stockpiled", pile_count=999, lot_cents=999)
    walk("salt_silo_receipt", "stored", cell_count=14)
    walk("salt_silo_receipt", "released", cell_count=6)
    walk("salt_silo_receipt", "expected", cell_count=999)
    walk("salt_washing_run", "dried", washed_grams=19800000)
    walk("salt_washing_run", "queued", washed_grams=999)
    assert svc_b.salt_bulk_consignment_position(engine, ACTOR, pid) == {
        "reference": "SAL-890",
        "salt_kind": "solar_salt",
        "grade_kind": "chlor_alkali",
        "hold_count": 8,
        "loaded_pile_count": 6,
        "loaded_lot_cents": 3240000,
        "loaded_pile_count_bp": 7500,
        "stored_cell_count": 20,
        "dried_washed_grams": 19800000,
        "purity_assays_pass_bp": 7143,
        "failed_purity_assays": 2,
    }


def test_gypsum_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "gypsum_consignment",
        reference="GYP-900",
        gypsum_kind="fgd_gypsum",
        end_use_kind="plasterboard",
        wagon_count=320,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "gypsum_consignment", pid)
    walk("gypsum_purity_assay", "passed")
    walk("gypsum_purity_assay", "passed")
    walk("gypsum_purity_assay", "passed")
    walk("gypsum_purity_assay", "passed")
    walk("gypsum_purity_assay", "failed")
    walk("gypsum_quarry_lot", "loaded", wagon_count=200, lot_cents=5600000)
    walk("gypsum_quarry_lot", "screened", wagon_count=999, lot_cents=999)
    walk("gypsum_stockpile_receipt", "stored", pile_count=22)
    walk("gypsum_stockpile_receipt", "released", pile_count=8)
    walk("gypsum_stockpile_receipt", "expected", pile_count=999)
    walk("gypsum_calcining_run", "milled", stucco_grams=16400000)
    walk("gypsum_calcining_run", "queued", stucco_grams=999)
    assert svc_b.gypsum_consignment_position(engine, ACTOR, pid) == {
        "reference": "GYP-900",
        "gypsum_kind": "fgd_gypsum",
        "end_use_kind": "plasterboard",
        "wagon_count": 320,
        "loaded_wagon_count": 200,
        "loaded_lot_cents": 5600000,
        "loaded_wagon_count_bp": 6250,
        "stored_pile_count": 30,
        "milled_stucco_grams": 16400000,
        "purity_assays_pass_bp": 8000,
        "failed_purity_assays": 1,
    }


def test_copper_concentrate_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "copper_concentrate_consignment",
        reference="COP-910",
        concentrate_kind="chalcopyrite",
        destination_kind="smelter",
        hold_count=12,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "copper_concentrate_consignment", pid)
    walk("copper_concentrate_assay_certificate", "passed")
    walk("copper_concentrate_assay_certificate", "passed")
    walk("copper_concentrate_assay_certificate", "passed")
    walk("copper_concentrate_assay_certificate", "failed")
    walk("copper_concentrate_stockpile_lot", "loaded", pile_count=9, lot_cents=47250000)
    walk("copper_concentrate_stockpile_lot", "stockpiled", pile_count=999, lot_cents=999)
    walk("copper_concentrate_warehouse_receipt", "stored", bay_count=16)
    walk("copper_concentrate_warehouse_receipt", "released", bay_count=4)
    walk("copper_concentrate_warehouse_receipt", "expected", bay_count=999)
    walk("copper_concentrate_blending_run", "loaded", blended_grams=31500000)
    walk("copper_concentrate_blending_run", "homogenised", blended_grams=999)
    assert svc_b.copper_concentrate_consignment_position(engine, ACTOR, pid) == {
        "reference": "COP-910",
        "concentrate_kind": "chalcopyrite",
        "destination_kind": "smelter",
        "hold_count": 12,
        "loaded_pile_count": 9,
        "loaded_lot_cents": 47250000,
        "loaded_pile_count_bp": 7500,
        "stored_bay_count": 20,
        "loaded_blended_grams": 31500000,
        "assays_pass_bp": 7500,
        "failed_assays": 1,
    }


def test_manganese_ore_consignment_position(engine: Engine, seed) -> None:
    parent = seed(
        "manganese_ore_consignment",
        reference="MAN-920",
        ore_kind="lump_ore",
        grade_class="high_grade",
        hold_count=10,
    )
    pid = parent["id"]
    walk = child_walker(engine, seed, "manganese_ore_consignment", pid)
    walk("manganese_ore_assay_certificate", "passed")
    walk("manganese_ore_assay_certificate", "passed")
    walk("manganese_ore_assay_certificate", "failed")
    walk("manganese_ore_stockpile_lot", "loaded", pile_count=7, lot_cents=12600000)
    walk("manganese_ore_stockpile_lot", "screened", pile_count=999, lot_cents=999)
    walk("manganese_ore_port_stockyard_receipt", "stored", pile_count=19)
    walk("manganese_ore_port_stockyard_receipt", "released", pile_count=6)
    walk("manganese_ore_port_stockyard_receipt", "expected", pile_count=999)
    walk("manganese_ore_sintering_run", "crushed", sinter_grams=23800000)
    walk("manganese_ore_sintering_run", "queued", sinter_grams=999)
    assert svc_b.manganese_ore_consignment_position(engine, ACTOR, pid) == {
        "reference": "MAN-920",
        "ore_kind": "lump_ore",
        "grade_class": "high_grade",
        "hold_count": 10,
        "loaded_pile_count": 7,
        "loaded_lot_cents": 12600000,
        "loaded_pile_count_bp": 7000,
        "stored_pile_count": 25,
        "crushed_sinter_grams": 23800000,
        "assays_pass_bp": 6667,
        "failed_assays": 1,
    }
