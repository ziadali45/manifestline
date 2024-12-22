"""Round-7 analytics health: exact seeded aggregates for the sixteen areas."""

from __future__ import annotations

from conftest import ACTOR, child_walker, seed_pair
from manifestline.analytics_round7a import (
    agricultural_machinery_logistics_health,
    clinical_trial_logistics_health,
    edible_oil_logistics_health,
    flexitank_liquid_logistics_health,
)
from manifestline.analytics_round7b import (
    frozen_meat_logistics_health,
    general_average_adjustment_health,
    granite_marble_logistics_health,
    leather_hide_logistics_health,
)
from manifestline.analytics_round7c import (
    natural_rubber_logistics_health,
    nickel_logistics_health,
    ship_recycling_operations_health,
    shipping_emissions_trading_health,
)
from manifestline.analytics_round7d import (
    solar_panel_logistics_health,
    spice_trade_logistics_health,
    tobacco_leaf_logistics_health,
    wool_trade_logistics_health,
)
from manifestline.engine import Engine


def test_agricultural_machinery_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "farm_machinery_consignment",
        {
            "reference": "FM-810-A",
            "machine_kind": "combine_harvester",
            "unit_count": 14,
            "freight_cents": 868000,
        },
        {
            "reference": "FM-810-B",
            "machine_kind": "tractor",
            "unit_count": 22,
            "freight_cents": 704000,
        },
    )
    walk = child_walker(engine, seed, "farm_machinery_consignment", pid)
    walk("farm_machinery_plant_health_inspection", "passed", soil_residue_bp=120)
    walk("farm_machinery_plant_health_inspection", "failed", soil_residue_bp=940)
    walk("farm_machinery_wheel_set", "delivered", tyre_size="710/70R42", set_weight_grams=18400000)
    walk(
        "farm_machinery_dealer_delivery",
        "delivered",
        dealer_name="Prairie Ag Centre",
        delivery_cents=142000,
    )
    seed("farm_machinery_spare_parts_kit", farm_machinery_consignment=pid, kit_kind="hydraulics")
    assert agricultural_machinery_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_machine_kind": {"combine_harvester": 1, "tractor": 1},
        "unit_count": 14,
        "freight_cents": 868000,
        "plant_health_inspections_by_state": {"passed": 1, "failed": 1},
        "plant_health_inspections_pass_bp": 5000,
        "delivered_set_weight_grams": 18400000,
        "delivery_cents_by_dealer": {"Prairie Ag Centre": 142000},
        "spare_parts_kits_by_kind": {"hydraulics": 1},
    }


def test_clinical_trial_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "clinical_trial_shipment",
        {
            "reference": "CT-260-A",
            "material_kind": "investigational_product",
            "temperature_band": "refrigerated",
            "shipper_count": 96,
            "freight_cents": 412800,
        },
        {
            "reference": "CT-260-B",
            "material_kind": "lab_kit",
            "temperature_band": "frozen",
            "shipper_count": 140,
            "freight_cents": 266000,
        },
    )
    walk = child_walker(engine, seed, "clinical_trial_shipment", pid)
    walk("clinical_trial_temperature_excursion", "passed", peak_temp_c=7, affected_kits=0)
    walk("clinical_trial_temperature_excursion", "failed", peak_temp_c=14, affected_kits=9)
    walk("clinical_trial_kit_pack", "despatched", kit_count=480, pack_weight_grams=3120000)
    walk(
        "clinical_trial_site_delivery",
        "delivered",
        site_name="St Aldhelm Research Unit",
        delivery_cents=68500,
    )
    assert clinical_trial_logistics_health(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "shipments_by_material_kind": {"investigational_product": 1, "lab_kit": 1},
        "shipper_count": 96,
        "freight_cents": 412800,
        "temperature_excursions_by_state": {"passed": 1, "failed": 1},
        "temperature_excursions_pass_bp": 5000,
        "despatched_pack_weight_grams": 3120000,
        "delivery_cents_by_site": {"St Aldhelm Research Unit": 68500},
        "shipments_by_temperature_band": {"refrigerated": 1, "frozen": 1},
    }


def test_edible_oil_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "edible_oil_shipment",
        {
            "reference": "EO-540-A",
            "oil_kind": "sunflower",
            "parcel_form": "bulk_tanker",
            "parcel_grams": 18500000000,
            "freight_cents": 925000,
        },
        {
            "reference": "EO-540-B",
            "oil_kind": "palm",
            "parcel_form": "flexitank",
            "parcel_grams": 9200000000,
            "freight_cents": 552000,
        },
    )
    walk = child_walker(engine, seed, "edible_oil_shipment", pid)
    walk("edible_oil_quality_certificate", "passed", free_fatty_acid_bp=86)
    walk("edible_oil_quality_certificate", "failed", free_fatty_acid_bp=410)
    walk("edible_oil_flexitank_loading", "sealed", container_count=38, loaded_grams=874000000)
    walk(
        "edible_oil_shore_tank_allocation",
        "stored",
        terminal_name="Northbank Tank Farm",
        allocated_grams=12400000000,
    )
    seed("edible_oil_heating_order", edible_oil_shipment=pid, heating_medium="steam_coil")
    assert edible_oil_logistics_health(engine, ACTOR) == {
        "shipments_by_state": {"contracted": 1, "cancelled": 1},
        "shipments_by_oil_kind": {"sunflower": 1, "palm": 1},
        "parcel_grams": 18500000000,
        "freight_cents": 925000,
        "quality_certificates_by_state": {"passed": 1, "failed": 1},
        "quality_certificates_pass_bp": 5000,
        "sealed_loaded_grams": 874000000,
        "stored_grams_by_terminal": {"Northbank Tank Farm": 12400000000},
        "heating_orders_by_medium": {"steam_coil": 1},
    }


def test_flexitank_liquid_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "flexitank_shipment",
        {
            "reference": "FX-330-A",
            "liquid_kind": "base_oil",
            "tank_count": 42,
            "freight_cents": 378000,
        },
        {
            "reference": "FX-330-B",
            "liquid_kind": "latex",
            "tank_count": 27,
            "freight_cents": 297000,
        },
    )
    walk = child_walker(engine, seed, "flexitank_shipment", pid)
    walk("flexitank_container_suitability_check", "passed", checked_count=42, defect_count=0)
    walk("flexitank_container_suitability_check", "failed", checked_count=27, defect_count=5)
    walk("flexitank_loading_record", "sealed", loaded_grams=961000000, fill_share_bp=9150)
    walk(
        "flexitank_disposal_certificate",
        "certified",
        disposal_kind="recycled",
        disposal_cents=96400,
    )
    seed(
        "flexitank_disposal_certificate",
        flexitank_shipment=pid,
        disposal_kind="landfill",
        disposal_cents=41200,
    )
    assert flexitank_liquid_logistics_health(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "shipments_by_liquid_kind": {"base_oil": 1, "latex": 1},
        "tank_count": 42,
        "freight_cents": 378000,
        "suitability_checks_by_state": {"passed": 1, "failed": 1},
        "suitability_checks_pass_bp": 5000,
        "sealed_loaded_grams": 961000000,
        "certified_disposal_cents_by_kind": {"recycled": 96400},
        "disposal_certificates_by_kind": {"recycled": 1, "landfill": 1},
    }


def test_frozen_meat_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "frozen_meat_consignment",
        {
            "reference": "FZ-690-A",
            "meat_kind": "beef",
            "cut_form": "boxed_cuts",
            "carton_count": 8600,
            "freight_cents": 688000,
        },
        {
            "reference": "FZ-690-B",
            "meat_kind": "poultry",
            "cut_form": "trim",
            "carton_count": 11200,
            "freight_cents": 448000,
        },
    )
    walk = child_walker(engine, seed, "frozen_meat_consignment", pid)
    walk("frozen_meat_temperature_excursion", "passed", peak_temp_c=16, affected_cartons=0)
    walk("frozen_meat_temperature_excursion", "failed", peak_temp_c=7, affected_cartons=64)
    walk("frozen_meat_carton_lot", "shipped", lot_form="vacuum_pack", lot_weight_grams=214000000)
    walk(
        "frozen_meat_cold_store_receipt",
        "stored",
        cold_store_name="Harbour Cold Store 3",
        stored_weight_grams=186500000,
    )
    seed("frozen_meat_quota_licence", frozen_meat_consignment=pid, quota_kind="tariff_rate")
    assert frozen_meat_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_meat_kind": {"beef": 1, "poultry": 1},
        "carton_count": 8600,
        "freight_cents": 688000,
        "temperature_excursions_by_state": {"passed": 1, "failed": 1},
        "temperature_excursions_pass_bp": 5000,
        "shipped_lot_weight_grams": 214000000,
        "stored_grams_by_cold_store": {"Harbour Cold Store 3": 186500000},
        "quota_licences_by_kind": {"tariff_rate": 1},
    }


def test_general_average_adjustment_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "general_average_case",
        {
            "reference": "GA-120-A",
            "casualty_kind": "grounding",
            "vessel_name": "MV Kestrel Wind",
            "bill_count": 214,
            "freight_cents": 1640000,
        },
        {
            "reference": "GA-120-B",
            "casualty_kind": "fire",
            "vessel_name": "MV Coral Empress",
            "bill_count": 167,
            "freight_cents": 1295000,
        },
    )
    walk = child_walker(engine, seed, "general_average_case", pid)
    walk("general_average_expenditure", "passed", expense_kind="salvage", claimed_cents=4820000)
    walk("general_average_expenditure", "failed", expense_kind="repairs", claimed_cents=936000)
    walk(
        "general_average_contribution", "paid", contributor_kind="cargo", contribution_cents=1275000
    )
    walk(
        "general_average_salvage_award",
        "awarded",
        salvor_name="Meridian Salvage BV",
        award_cents=3860000,
    )
    seed("general_average_bond", general_average_case=pid, bond_kind="insurer_guarantee")
    assert general_average_adjustment_health(engine, ACTOR) == {
        "cases_by_state": {"declared": 1, "cancelled": 1},
        "cases_by_casualty_kind": {"grounding": 1, "fire": 1},
        "bill_count": 214,
        "freight_cents": 1640000,
        "expenditure_claims_by_state": {"passed": 1, "failed": 1},
        "expenditure_claims_pass_bp": 5000,
        "paid_contribution_cents": 1275000,
        "award_cents_by_salvor": {"Meridian Salvage BV": 3860000},
        "bonds_by_bond_kind": {"insurer_guarantee": 1},
    }


def test_granite_marble_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "stone_consignment",
        {
            "reference": "ST-470-A",
            "stone_kind": "granite",
            "product_form": "slab",
            "crate_count": 148,
            "freight_cents": 592000,
        },
        {
            "reference": "ST-470-B",
            "stone_kind": "marble",
            "product_form": "tile",
            "crate_count": 260,
            "freight_cents": 468000,
        },
    )
    walk = child_walker(engine, seed, "stone_consignment", pid)
    walk("stone_slab_inspection", "passed", slab_length_mm=3050, crack_count=0)
    walk("stone_slab_inspection", "failed", slab_length_mm=2440, crack_count=3)
    walk("stone_slab_crate", "shipped", finish="polished", crate_weight_grams=96200000)
    walk(
        "stone_block_quarry_lot",
        "shipped",
        quarry_name="Blackhill Quarry",
        lot_weight_grams=148000000,
    )
    seed("stone_resin_treatment_batch", stone_consignment=pid, resin_kind="epoxy")
    assert granite_marble_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_stone_kind": {"granite": 1, "marble": 1},
        "crate_count": 148,
        "freight_cents": 592000,
        "slab_inspections_by_state": {"passed": 1, "failed": 1},
        "slab_inspections_pass_bp": 5000,
        "shipped_crate_weight_grams": 96200000,
        "shipped_lot_grams_by_quarry": {"Blackhill Quarry": 148000000},
        "resin_batches_by_resin_kind": {"epoxy": 1},
    }


def test_leather_hide_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "leather_hide_consignment",
        {
            "reference": "LH-280-A",
            "hide_kind": "bovine",
            "process_stage": "wet_blue",
            "pallet_count": 96,
            "freight_cents": 384000,
        },
        {
            "reference": "LH-280-B",
            "hide_kind": "sheep",
            "process_stage": "crust",
            "pallet_count": 58,
            "freight_cents": 261000,
        },
    )
    walk = child_walker(engine, seed, "leather_hide_consignment", pid)
    walk("leather_hide_grading_inspection", "passed", defect_count=2, thickness_mm=14)
    walk("leather_hide_grading_inspection", "failed", defect_count=19, thickness_mm=9)
    walk("leather_hide_pallet_lot", "shipped", grade_name="TR1", lot_weight_grams=72400000)
    walk(
        "leather_wet_blue_drum_batch",
        "graded",
        tannery_name="Riverbend Tannery",
        tanning_cents=218000,
    )
    assert leather_hide_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_hide_kind": {"bovine": 1, "sheep": 1},
        "pallet_count": 96,
        "freight_cents": 384000,
        "grading_inspections_by_state": {"passed": 1, "failed": 1},
        "grading_inspections_pass_bp": 5000,
        "shipped_lot_weight_grams": 72400000,
        "graded_tanning_cents_by_tannery": {"Riverbend Tannery": 218000},
        "consignments_by_process_stage": {"wet_blue": 1, "crust": 1},
    }


def test_natural_rubber_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "natural_rubber_consignment",
        {
            "reference": "NR-610-A",
            "rubber_grade": "tsr20",
            "pack_form": "bale",
            "bale_count": 3240,
            "freight_cents": 486000,
        },
        {
            "reference": "NR-610-B",
            "rubber_grade": "rss3",
            "pack_form": "pallet_box",
            "bale_count": 1980,
            "freight_cents": 356400,
        },
    )
    walk = child_walker(engine, seed, "natural_rubber_consignment", pid)
    walk("natural_rubber_dirt_content_test", "passed", dirt_content_bp=42)
    walk("natural_rubber_dirt_content_test", "failed", dirt_content_bp=186)
    walk("natural_rubber_bale_lot", "shipped", wrap_kind="polythene", lot_weight_grams=108400000)
    walk(
        "natural_rubber_smokehouse_run",
        "graded",
        smokehouse_name="Kampong Smokehouse 2",
        smoking_cents=87400,
    )
    seed("natural_rubber_price_fixation", natural_rubber_consignment=pid, exchange="sicom")
    assert natural_rubber_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_rubber_grade": {"tsr20": 1, "rss3": 1},
        "bale_count": 3240,
        "freight_cents": 486000,
        "dirt_content_tests_by_state": {"passed": 1, "failed": 1},
        "dirt_content_tests_pass_bp": 5000,
        "shipped_lot_weight_grams": 108400000,
        "graded_smoking_cents_by_smokehouse": {"Kampong Smokehouse 2": 87400},
        "price_fixations_by_exchange": {"sicom": 1},
    }


def test_nickel_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "nickel_consignment",
        {
            "reference": "NI-390-A",
            "product_form": "cathode",
            "purity_grade": "class_one",
            "drum_count": 640,
            "freight_cents": 704000,
        },
        {
            "reference": "NI-390-B",
            "product_form": "ferronickel",
            "purity_grade": "class_two",
            "drum_count": 410,
            "freight_cents": 492000,
        },
    )
    walk = child_walker(engine, seed, "nickel_consignment", pid)
    walk(
        "nickel_assay_certificate",
        "passed",
        laboratory_name="Assay North Lab",
        nickel_content_bp=9942,
    )
    walk(
        "nickel_assay_certificate",
        "failed",
        laboratory_name="Portside Assay Co",
        nickel_content_bp=9618,
    )
    walk("nickel_cathode_bundle", "shipped", bundle_form="full_plate", bundle_weight_grams=48600000)
    walk(
        "nickel_ferronickel_lot",
        "shipped",
        furnace_name="Furnace 4 East",
        lot_weight_grams=72400000,
    )
    seed("nickel_drum_pack", nickel_consignment=pid, drum_kind="steel_open_head")
    assert nickel_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_product_form": {"cathode": 1, "ferronickel": 1},
        "drum_count": 640,
        "freight_cents": 704000,
        "assay_certificates_by_state": {"passed": 1, "failed": 1},
        "assay_certificates_pass_bp": 5000,
        "shipped_bundle_weight_grams": 48600000,
        "shipped_lot_grams_by_furnace": {"Furnace 4 East": 72400000},
        "drum_packs_by_drum_kind": {"steel_open_head": 1},
    }


def test_ship_recycling_operations_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ship_recycling_project",
        {
            "reference": "SR-150-A",
            "vessel_kind": "bulk_carrier",
            "yard_name": "Alang Plot 84",
            "lightweight_grams": 12400000000,
            "freight_cents": 1980000,
        },
        {
            "reference": "SR-150-B",
            "vessel_kind": "ferry",
            "yard_name": "Aliaga Yard 7",
            "lightweight_grams": 6800000000,
            "freight_cents": 1156000,
        },
    )
    walk = child_walker(engine, seed, "ship_recycling_project", pid)
    walk("ship_recycling_inventory", "passed", hazard_count=46, asbestos_grams=12400000)
    walk("ship_recycling_inventory", "failed", hazard_count=71, asbestos_grams=28600000)
    walk("ship_recycling_steel_lot", "shipped", steel_form="rerollable", lot_weight_grams=964000000)
    walk("ship_recycling_waste_disposal", "treated", waste_kind="oily_sludge", waste_grams=38400000)
    seed(
        "ship_recycling_equipment_resale", ship_recycling_project=pid, equipment_kind="main_engine"
    )
    assert ship_recycling_operations_health(engine, ACTOR) == {
        "projects_by_state": {"contracted": 1, "cancelled": 1},
        "projects_by_vessel_kind": {"bulk_carrier": 1, "ferry": 1},
        "lightweight_grams": 12400000000,
        "freight_cents": 1980000,
        "hazard_inventories_by_state": {"passed": 1, "failed": 1},
        "hazard_inventories_pass_bp": 5000,
        "shipped_lot_weight_grams": 964000000,
        "treated_waste_grams_by_kind": {"oily_sludge": 38400000},
        "equipment_resales_by_kind": {"main_engine": 1},
    }


def test_shipping_emissions_trading_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "emissions_voyage_account",
        {
            "reference": "EM-720-A",
            "scheme": "eu_ets",
            "vessel_name": "MV Atlantic Pioneer",
            "voyage_count": 38,
            "freight_cents": 836000,
        },
        {
            "reference": "EM-720-B",
            "scheme": "fuel_eu",
            "vessel_name": "MV Baltic Runner",
            "voyage_count": 24,
            "freight_cents": 456000,
        },
    )
    walk = child_walker(engine, seed, "emissions_voyage_account", pid)
    walk("emissions_monitoring_report", "passed", fuel_grams=842000000, co2_grams=2618000000)
    walk("emissions_monitoring_report", "failed", fuel_grams=391000000, co2_grams=1216000000)
    walk(
        "emissions_surcharge_invoice",
        "issued",
        customer_name="Nordwind Retail Group",
        invoice_cents=294600,
    )
    seed("emissions_biofuel_claim", emissions_voyage_account=pid, fuel_kind="bio_methanol")
    assert shipping_emissions_trading_health(engine, ACTOR) == {
        "accounts_by_state": {"opened": 1, "cancelled": 1},
        "accounts_by_scheme": {"eu_ets": 1, "fuel_eu": 1},
        "voyage_count": 38,
        "freight_cents": 836000,
        "monitoring_reports_by_state": {"passed": 1, "failed": 1},
        "monitoring_reports_pass_bp": 5000,
        "passed_co2_grams": 2618000000,
        "surcharge_invoice_cents_by_customer": {"Nordwind Retail Group": 294600},
        "biofuel_claims_by_fuel_kind": {"bio_methanol": 1},
    }


def test_solar_panel_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "solar_panel_consignment",
        {
            "reference": "SP-880-A",
            "module_kind": "bifacial",
            "pallet_count": 214,
            "module_count": 12840,
            "freight_cents": 642000,
        },
        {
            "reference": "SP-880-B",
            "module_kind": "thin_film",
            "pallet_count": 132,
            "module_count": 7920,
            "freight_cents": 356400,
        },
    )
    walk = child_walker(engine, seed, "solar_panel_consignment", pid)
    walk("solar_panel_flash_test", "passed", rated_watts=585, measured_watts=589)
    walk("solar_panel_flash_test", "failed", rated_watts=545, measured_watts=498)
    walk("solar_panel_pallet_lot", "shipped", module_count=1860, lot_weight_grams=52100000)
    walk(
        "solar_mounting_structure_bundle",
        "despatched",
        structure_kind="single_axis_tracker",
        bundle_weight_grams=68400000,
    )
    seed("solar_inverter_crate", solar_panel_consignment=pid, inverter_kind="string")
    assert solar_panel_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_module_kind": {"bifacial": 1, "thin_film": 1},
        "module_count": 12840,
        "freight_cents": 642000,
        "flash_tests_by_state": {"passed": 1, "failed": 1},
        "flash_tests_pass_bp": 5000,
        "shipped_lot_weight_grams": 52100000,
        "despatched_bundle_grams_by_structure": {"single_axis_tracker": 68400000},
        "inverter_crates_by_kind": {"string": 1},
    }


def test_spice_trade_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "spice_consignment",
        {
            "reference": "SC-230-A",
            "spice_kind": "cardamom",
            "pack_form": "vacuum_pack",
            "bag_count": 1840,
            "freight_cents": 552000,
        },
        {
            "reference": "SC-230-B",
            "spice_kind": "turmeric",
            "pack_form": "jute_bag",
            "bag_count": 2600,
            "freight_cents": 390000,
        },
    )
    walk = child_walker(engine, seed, "spice_consignment", pid)
    walk("spice_residue_test", "passed", analyte_count=214, detection_bp=12)
    walk("spice_residue_test", "failed", analyte_count=198, detection_bp=340)
    walk("spice_bag_lot", "shipped", grade_name="8mm bold", lot_weight_grams=46200000)
    walk(
        "spice_steam_sterilisation_run",
        "passed",
        plant_name="Malabar Steam Plant 1",
        batch_grams=18400000,
    )
    assert spice_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_spice_kind": {"cardamom": 1, "turmeric": 1},
        "bag_count": 1840,
        "freight_cents": 552000,
        "residue_tests_by_state": {"passed": 1, "failed": 1},
        "residue_tests_pass_bp": 5000,
        "shipped_lot_weight_grams": 46200000,
        "passed_batch_grams_by_plant": {"Malabar Steam Plant 1": 18400000},
        "consignments_by_pack_form": {"vacuum_pack": 1, "jute_bag": 1},
    }


def test_tobacco_leaf_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tobacco_leaf_consignment",
        {
            "reference": "TB-560-A",
            "leaf_kind": "flue_cured",
            "pack_form": "case",
            "case_count": 1240,
            "freight_cents": 496000,
        },
        {
            "reference": "TB-560-B",
            "leaf_kind": "burley",
            "pack_form": "bale",
            "case_count": 860,
            "freight_cents": 301000,
        },
    )
    walk = child_walker(engine, seed, "tobacco_leaf_consignment", pid)
    walk("tobacco_leaf_moisture_test", "passed", moisture_bp=1240)
    walk("tobacco_leaf_moisture_test", "failed", moisture_bp=1980)
    walk("tobacco_leaf_case_pack", "shipped", grade_name="L1L", pack_weight_grams=248000000)
    walk(
        "tobacco_leaf_auction_lot",
        "sold",
        auction_floor="Lilongwe Floor 2",
        lot_weight_grams=96400000,
    )
    seed("tobacco_leaf_fumigation_treatment", tobacco_leaf_consignment=pid, fumigant="phosphine")
    assert tobacco_leaf_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_leaf_kind": {"flue_cured": 1, "burley": 1},
        "case_count": 1240,
        "freight_cents": 496000,
        "moisture_tests_by_state": {"passed": 1, "failed": 1},
        "moisture_tests_pass_bp": 5000,
        "shipped_pack_weight_grams": 248000000,
        "sold_lot_grams_by_floor": {"Lilongwe Floor 2": 96400000},
        "fumigation_treatments_by_fumigant": {"phosphine": 1},
    }


def test_wool_trade_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wool_consignment",
        {
            "reference": "WL-940-A",
            "wool_kind": "merino",
            "micron_class": "superfine",
            "bale_count": 1480,
            "freight_cents": 444000,
        },
        {
            "reference": "WL-940-B",
            "wool_kind": "crossbred",
            "micron_class": "medium",
            "bale_count": 1960,
            "freight_cents": 392000,
        },
    )
    walk = child_walker(engine, seed, "wool_consignment", pid)
    walk("wool_core_test_certificate", "passed", yield_bp=6840, vegetable_matter_bp=120)
    walk("wool_core_test_certificate", "failed", yield_bp=5210, vegetable_matter_bp=860)
    walk("wool_bale_lot", "shipped", brand_name="Kowhai Downs", lot_weight_grams=264000000)
    walk(
        "wool_auction_lot", "sold", sale_centre="Melbourne Sale Centre", lot_weight_grams=118600000
    )
    seed("wool_mulesing_declaration", wool_consignment=pid, status_kind="non_mulesed")
    assert wool_trade_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_wool_kind": {"merino": 1, "crossbred": 1},
        "bale_count": 1480,
        "freight_cents": 444000,
        "core_test_certificates_by_state": {"passed": 1, "failed": 1},
        "core_test_certificates_pass_bp": 5000,
        "shipped_lot_weight_grams": 264000000,
        "sold_lot_grams_by_sale_centre": {"Melbourne Sale Centre": 118600000},
        "mulesing_declarations_by_status": {"non_mulesed": 1},
    }
