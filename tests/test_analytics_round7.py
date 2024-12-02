"""Round-6 analytics health (remaining areas): exact seeded aggregates."""

from __future__ import annotations

from conftest import ACTOR, child_walker, seed_pair
from manifestline.analytics_round6a import (
    fertilizer_logistics_health,
    plastic_resin_logistics_health,
    polar_shipping_health,
    subsea_cable_logistics_health,
)
from manifestline.analytics_round6b import (
    cosmetics_logistics_health,
    equine_transport_health,
    footwear_logistics_health,
    seafood_cold_chain_health,
)
from manifestline.analytics_round6c import (
    chassis_pooling_health,
    dry_dock_operations_health,
    port_state_control_health,
    shore_power_operations_health,
)
from manifestline.analytics_round6d import (
    aluminium_logistics_health,
    cotton_trade_health,
    cruise_ship_supply_health,
    glass_ceramics_logistics_health,
)
from manifestline.engine import Engine


def test_subsea_cable_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "subsea_cable_project",
        {
            "reference": "SC-610-A",
            "cable_kind": "fibre_optic",
            "route_zone": "atlantic",
            "segment_count": 14,
            "freight_cents": 2840000,
        },
        {
            "reference": "SC-610-B",
            "cable_kind": "hvdc",
            "route_zone": "pacific",
            "segment_count": 9,
            "freight_cents": 1960000,
        },
    )
    walk = child_walker(engine, seed, "subsea_cable_project", pid)
    walk("subsea_cable_armour_inspection", "passed")
    walk("subsea_cable_armour_inspection", "failed")
    walk("subsea_cable_drum_load", "shipped", cable_length_mm=185000000)
    walk(
        "subsea_cable_route_survey",
        "approved",
        survey_vessel="RV Meridian",
        track_length_mm=192500000,
    )
    seed("subsea_cable_jointing", subsea_cable_project=pid, joint_kind="field")
    assert subsea_cable_logistics_health(engine, ACTOR) == {
        "projects_by_state": {"booked": 1, "cancelled": 1},
        "projects_by_cable_kind": {"fibre_optic": 1, "hvdc": 1},
        "segment_count": 14,
        "freight_cents": 2840000,
        "armour_inspections_by_state": {"passed": 1, "failed": 1},
        "armour_inspection_pass_bp": 5000,
        "shipped_cable_length_mm": 185000000,
        "track_length_mm_by_survey_vessel": {"RV Meridian": 192500000},
        "jointing_by_joint_kind": {"field": 1},
    }


def test_polar_shipping_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "polar_voyage",
        {
            "reference": "PV-240-A",
            "vessel_class": "pc5",
            "route_zone": "northeast_passage",
            "container_count": 180,
            "freight_cents": 1425000,
        },
        {
            "reference": "PV-240-B",
            "vessel_class": "pc7",
            "route_zone": "antarctic",
            "container_count": 120,
            "freight_cents": 980000,
        },
    )
    walk = child_walker(engine, seed, "polar_voyage", pid)
    walk("polar_hull_ice_inspection", "passed")
    walk("polar_hull_ice_inspection", "failed")
    walk("polar_cold_weather_kit", "deployed", kit_kind="survival", kit_weight_grams=845000)
    walk("polar_ice_escort", "escorting", escort_vessel="Icebreaker Aurora", escort_cents=615000)
    seed("polar_cold_weather_kit", polar_voyage=pid, kit_kind="heating", kit_weight_grams=320000)
    assert polar_shipping_health(engine, ACTOR) == {
        "voyages_by_state": {"booked": 1, "cancelled": 1},
        "voyages_by_vessel_class": {"pc5": 1, "pc7": 1},
        "container_count": 180,
        "freight_cents": 1425000,
        "hull_inspections_by_state": {"passed": 1, "failed": 1},
        "hull_inspection_pass_bp": 5000,
        "deployed_kit_weight_grams": 845000,
        "escort_cents_by_escort_vessel": {"Icebreaker Aurora": 615000},
        "cold_weather_kits_by_kit_kind": {"survival": 1, "heating": 1},
    }


def test_fertilizer_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "fertilizer_consignment",
        {
            "reference": "FZ-480-A",
            "product_kind": "urea",
            "form": "granular",
            "load_grams": 18500000000,
            "freight_cents": 925000,
        },
        {
            "reference": "FZ-480-B",
            "product_kind": "dap",
            "form": "prilled",
            "load_grams": 12000000000,
            "freight_cents": 640000,
        },
    )
    walk = child_walker(engine, seed, "fertilizer_consignment", pid)
    walk("fertilizer_nutrient_assay", "certified")
    walk("fertilizer_nutrient_assay", "rejected")
    walk("fertilizer_bagging_line", "completed", bag_count=370000)
    walk(
        "fertilizer_silo_allocation",
        "stored",
        silo_name="Silo 4 North",
        allocated_grams=14200000000,
    )
    seed("fertilizer_caking_treatment", fertilizer_consignment=pid, coating_kind="polymer")
    assert fertilizer_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_product_kind": {"urea": 1, "dap": 1},
        "load_grams": 18500000000,
        "freight_cents": 925000,
        "nutrient_assays_by_state": {"certified": 1, "rejected": 1},
        "assay_certified_bp": 5000,
        "completed_bag_count": 370000,
        "allocated_grams_by_silo": {"Silo 4 North": 14200000000},
        "caking_treatments_by_coating_kind": {"polymer": 1},
    }


def test_plastic_resin_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "resin_consignment",
        {
            "reference": "RS-350-A",
            "polymer_kind": "polyethylene",
            "form": "pellets",
            "load_grams": 9600000000,
            "freight_cents": 432000,
        },
        {
            "reference": "RS-350-B",
            "polymer_kind": "polypropylene",
            "form": "flakes",
            "load_grams": 7200000000,
            "freight_cents": 318000,
        },
    )
    walk = child_walker(engine, seed, "resin_consignment", pid)
    walk("resin_contamination_check", "passed")
    walk("resin_contamination_check", "failed")
    walk("resin_bagging_run", "completed", bag_count=384000)
    walk(
        "resin_converter_delivery",
        "delivered",
        converter_name="Polypack Industries",
        delivered_grams=5800000000,
    )
    seed("resin_recycled_content_claim", resin_consignment=pid, claim_kind="mass_balance")
    assert plastic_resin_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_polymer_kind": {"polyethylene": 1, "polypropylene": 1},
        "load_grams": 9600000000,
        "freight_cents": 432000,
        "contamination_checks_by_state": {"passed": 1, "failed": 1},
        "contamination_pass_bp": 5000,
        "completed_bag_count": 384000,
        "delivered_grams_by_converter": {"Polypack Industries": 5800000000},
        "recycled_content_claims_by_kind": {"mass_balance": 1},
    }


def test_equine_transport_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "equine_consignment",
        {
            "reference": "EQ-170-A",
            "horse_class": "racehorse",
            "journey_kind": "competition",
            "horse_count": 18,
            "freight_cents": 540000,
        },
        {
            "reference": "EQ-170-B",
            "horse_class": "sport_horse",
            "journey_kind": "relocation",
            "horse_count": 12,
            "freight_cents": 288000,
        },
    )
    walk = child_walker(engine, seed, "equine_consignment", pid)
    walk("equine_vet_check", "passed")
    walk("equine_vet_check", "failed")
    walk("equine_stable_allocation", "occupied", stall_count=18)
    walk("equine_feed_supply", "fed", feed_kind="haylage", feed_grams=4500000)
    seed("equine_passport_check", equine_consignment=pid, document_kind="health_certificate")
    assert equine_transport_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_horse_class": {"racehorse": 1, "sport_horse": 1},
        "horse_count": 18,
        "freight_cents": 540000,
        "equine_vet_check_by_state": {"passed": 1, "failed": 1},
        "check_pass_bp": 5000,
        "occupied_stalls": 18,
        "feed_grams_by_kind": {"haylage": 4500000},
        "passport_checks_by_document": {"health_certificate": 1},
    }


def test_seafood_cold_chain_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "seafood_consignment",
        {
            "reference": "SF-560-A",
            "species": "salmon",
            "product_form": "fillet",
            "crate_count": 1450,
            "freight_cents": 652500,
        },
        {
            "reference": "SF-560-B",
            "species": "cod",
            "product_form": "whole",
            "crate_count": 980,
            "freight_cents": 294000,
        },
    )
    walk = child_walker(engine, seed, "seafood_consignment", pid)
    walk("seafood_temperature_check", "passed")
    walk("seafood_temperature_check", "failed")
    walk("seafood_ice_supply", "loaded", ice_grams=8700000)
    walk(
        "seafood_market_delivery",
        "weighed",
        market_name="Billingsgate Market",
        delivered_crates=1380,
    )
    seed("seafood_hygiene_audit", seafood_consignment=pid, audit_kind="haccp")
    assert seafood_cold_chain_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_species": {"salmon": 1, "cod": 1},
        "crate_count": 1450,
        "freight_cents": 652500,
        "seafood_temperature_check_by_state": {"passed": 1, "failed": 1},
        "check_pass_bp": 5000,
        "loaded_ice_grams": 8700000,
        "crates_by_market": {"Billingsgate Market": 1380},
        "audits_by_kind": {"haccp": 1},
    }


def test_cosmetics_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cosmetics_consignment",
        {
            "reference": "CS-290-A",
            "product_family": "skincare",
            "temperature_class": "cool",
            "carton_count": 3200,
            "freight_cents": 384000,
        },
        {
            "reference": "CS-290-B",
            "product_family": "fragrance",
            "temperature_class": "ambient",
            "carton_count": 2100,
            "freight_cents": 462000,
        },
    )
    walk = child_walker(engine, seed, "cosmetics_consignment", pid)
    walk("cosmetics_expiry_check", "passed")
    walk("cosmetics_expiry_check", "failed")
    walk("cosmetics_sample_kit", "shipped", campaign_name="Spring Launch", kit_count=850)
    walk("cosmetics_label_compliance", "approved", market="eu", label_count=12400)
    seed(
        "cosmetics_sample_kit",
        cosmetics_consignment=pid,
        campaign_name="Autumn Preview",
        kit_count=400,
    )
    assert cosmetics_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_product_family": {"skincare": 1, "fragrance": 1},
        "carton_count": 3200,
        "freight_cents": 384000,
        "inspections_by_state": {"passed": 1, "failed": 1},
        "inspection_pass_bp": 5000,
        "dispatched_kit_count": 850,
        "label_count_by_market": {"eu": 12400},
        "cosmetics_sample_kit_by_campaign_name": {"Spring Launch": 1, "Autumn Preview": 1},
    }


def test_footwear_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "footwear_consignment",
        {
            "reference": "FW-730-A",
            "footwear_kind": "running",
            "season": "summer",
            "pair_count": 48000,
            "freight_cents": 576000,
        },
        {
            "reference": "FW-730-B",
            "footwear_kind": "boots",
            "season": "winter",
            "pair_count": 26000,
            "freight_cents": 468000,
        },
    )
    walk = child_walker(engine, seed, "footwear_consignment", pid)
    walk("footwear_carton_qc", "passed")
    walk("footwear_carton_qc", "failed")
    walk(
        "footwear_store_allocation",
        "shipped",
        store_name="Stride Central",
        allocated_pair_count=31500,
    )
    seed("footwear_moisture_test", footwear_consignment=pid, method="sensor")
    assert footwear_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_footwear_kind": {"running": 1, "boots": 1},
        "pair_count": 48000,
        "freight_cents": 576000,
        "inspections_by_state": {"passed": 1, "failed": 1},
        "inspection_pass_bp": 5000,
        "dispatched_allocated_pair_count": 31500,
        "allocated_pair_count_by_store_name": {"Stride Central": 31500},
        "footwear_moisture_test_by_method": {"sensor": 1},
    }


def test_chassis_pooling_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "chassis_pool_agreement",
        {
            "reference": "CP-410-A",
            "pool_model": "cooperative",
            "region": "north",
            "chassis_count": 240,
            "freight_cents": 720000,
        },
        {
            "reference": "CP-410-B",
            "pool_model": "grey_pool",
            "region": "south",
            "chassis_count": 160,
            "freight_cents": 384000,
        },
    )
    walk = child_walker(engine, seed, "chassis_pool_agreement", pid)
    walk("chassis_pool_inspection", "passed")
    walk("chassis_pool_inspection", "failed")
    walk("chassis_pool_unit", "available", axle_count=2)
    walk("chassis_pool_unit", "available", axle_count=3)
    walk("chassis_pool_billing", "paid", billing_cents=186000)
    assert chassis_pooling_health(engine, ACTOR) == {
        "agreements_by_state": {"booked": 1, "cancelled": 1},
        "agreements_by_pool_model": {"cooperative": 1, "grey_pool": 1},
        "chassis_count": 240,
        "freight_cents": 720000,
        "units_by_state": {"available": 2},
        "available_axle_count": 5,
        "inspections_by_state": {"passed": 1, "failed": 1},
        "inspection_pass_bp": 5000,
        "billing_cents_by_state": {"paid": 186000},
    }


def test_dry_dock_operations_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "drydock_booking",
        {
            "reference": "DD-880-A",
            "vessel_kind": "bulk_carrier",
            "dock_kind": "graving",
            "displacement_grams": 42000000000,
            "freight_cents": 1850000,
        },
        {
            "reference": "DD-880-B",
            "vessel_kind": "tanker",
            "dock_kind": "floating",
            "displacement_grams": 68000000000,
            "freight_cents": 2400000,
        },
    )
    walk = child_walker(engine, seed, "drydock_booking", pid)
    walk("drydock_hull_survey", "passed")
    walk("drydock_hull_survey", "failed")
    walk("drydock_coating_run", "cured", panel_count=1280)
    walk("drydock_ballast_discharge", "discharged", discharge_grams=9500000000)
    assert dry_dock_operations_health(engine, ACTOR) == {
        "bookings_by_state": {"booked": 1, "cancelled": 1},
        "bookings_by_vessel_kind": {"bulk_carrier": 1, "tanker": 1},
        "displacement_grams": 42000000000,
        "freight_cents": 1850000,
        "coating_runs_by_state": {"cured": 1},
        "cured_panel_count": 1280,
        "hull_surveys_by_state": {"passed": 1, "failed": 1},
        "hull_survey_pass_bp": 5000,
        "discharge_grams_by_state": {"discharged": 9500000000},
    }


def test_port_state_control_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "port_state_inspection",
        {
            "reference": "PSC-520-A",
            "regime": "paris_mou",
            "vessel_kind": "bulk_carrier",
            "inspector_count": 6,
            "freight_cents": 180000,
        },
        {
            "reference": "PSC-520-B",
            "regime": "tokyo_mou",
            "vessel_kind": "tanker",
            "inspector_count": 4,
            "freight_cents": 132000,
        },
    )
    walk = child_walker(engine, seed, "port_state_inspection", pid)
    walk("port_state_reinspection", "passed")
    walk("port_state_reinspection", "failed")
    walk("port_state_detention_order", "lifted", detention_days=9)
    walk("port_state_deficiency", "verified", category="fire_safety", rectification_cents=245000)
    seed("port_state_certificate_check", port_state_inspection=pid, certificate_kind="marpol")
    assert port_state_control_health(engine, ACTOR) == {
        "inspections_by_state": {"scheduled": 1, "cancelled": 1},
        "inspections_by_regime": {"paris_mou": 1, "tokyo_mou": 1},
        "inspector_count": 6,
        "freight_cents": 180000,
        "reinspections_by_state": {"passed": 1, "failed": 1},
        "reinspection_pass_bp": 5000,
        "lifted_detention_days": 9,
        "rectification_cents_by_category": {"fire_safety": 245000},
        "certificate_checks_by_kind": {"marpol": 1},
    }


def test_shore_power_operations_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "shore_power_connection",
        {
            "reference": "SP-640-A",
            "supply_kind": "ac_60hz",
            "vessel_kind": "cruise",
            "cable_count": 4,
            "freight_cents": 960000,
        },
        {
            "reference": "SP-640-B",
            "supply_kind": "ac_50hz",
            "vessel_kind": "ferry",
            "cable_count": 2,
            "freight_cents": 420000,
        },
    )
    walk = child_walker(engine, seed, "shore_power_connection", pid)
    walk("shore_power_cable_inspection", "passed")
    walk("shore_power_cable_inspection", "failed")
    walk("shore_power_meter_reading", "invoiced", energy_units_count=184500)
    walk("shore_power_fault_report", "closed", fault_kind="connector_damage", repair_cents=78000)
    seed("shore_power_tariff_contract", shore_power_connection=pid, tariff_kind="demand")
    assert shore_power_operations_health(engine, ACTOR) == {
        "connections_by_state": {"booked": 1, "cancelled": 1},
        "connections_by_supply_kind": {"ac_60hz": 1, "ac_50hz": 1},
        "cable_count": 4,
        "freight_cents": 960000,
        "cable_inspections_by_state": {"passed": 1, "failed": 1},
        "cable_inspection_pass_bp": 5000,
        "invoiced_energy_units": 184500,
        "repair_cents_by_fault_kind": {"connector_damage": 78000},
        "tariff_contracts_by_kind": {"demand": 1},
    }


def test_aluminium_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "aluminium_consignment",
        {
            "reference": "AL-310-A",
            "product_form": "coil",
            "alloy_series": "series_3000",
            "bundle_count": 320,
            "freight_cents": 512000,
        },
        {
            "reference": "AL-310-B",
            "product_form": "ingot",
            "alloy_series": "series_6000",
            "bundle_count": 540,
            "freight_cents": 648000,
        },
    )
    walk = child_walker(engine, seed, "aluminium_consignment", pid)
    walk("aluminium_coil_inspection", "passed")
    walk("aluminium_coil_inspection", "failed")
    walk("aluminium_ingot_bundle", "shipped", bundle_weight_grams=625000000)
    walk(
        "aluminium_extrusion_pack",
        "despatched",
        profile_name="Window frame 60mm",
        pack_weight_grams=184000000,
    )
    seed("aluminium_mill_certificate", aluminium_consignment=pid, test_kind="tensile")
    assert aluminium_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_product_form": {"coil": 1, "ingot": 1},
        "bundle_count": 320,
        "freight_cents": 512000,
        "coil_inspections_by_state": {"passed": 1, "failed": 1},
        "coil_inspection_pass_bp": 5000,
        "shipped_bundle_weight_grams": 625000000,
        "despatched_pack_grams_by_profile": {"Window frame 60mm": 184000000},
        "mill_certificates_by_test_kind": {"tensile": 1},
    }


def test_cotton_trade_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cotton_contract",
        {
            "reference": "CT-450-A",
            "staple_class": "long",
            "origin_region": "west_africa",
            "bale_count": 2400,
            "freight_cents": 720000,
        },
        {
            "reference": "CT-450-B",
            "staple_class": "medium",
            "origin_region": "central_asia",
            "bale_count": 1800,
            "freight_cents": 486000,
        },
    )
    walk = child_walker(engine, seed, "cotton_contract", pid)
    walk("cotton_fibre_test", "certified")
    walk("cotton_fibre_test", "failed")
    walk(
        "cotton_bale_lot",
        "shipped",
        grade="strict_middling",
        gin_name="Delta Gin Co",
        lot_weight_grams=512000000,
    )
    seed(
        "cotton_bale_lot",
        cotton_contract=pid,
        grade="middling",
        gin_name="Riverbend Gin",
        lot_weight_grams=96000000,
    )
    assert cotton_trade_health(engine, ACTOR) == {
        "contracts_by_state": {"agreed": 1, "cancelled": 1},
        "contracts_by_staple_class": {"long": 1, "medium": 1},
        "bale_count": 2400,
        "freight_cents": 720000,
        "fibre_tests_by_state": {"certified": 1, "failed": 1},
        "fibre_test_certified_bp": 5000,
        "shipped_lot_weight_grams": 512000000,
        "shipped_lot_grams_by_gin": {"Delta Gin Co": 512000000},
        "bale_lots_by_grade": {"strict_middling": 1, "middling": 1},
    }


def test_glass_ceramics_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "glass_ceramic_consignment",
        {
            "reference": "GC-770-A",
            "product_family": "ceramic_tile",
            "fragility": "fragile",
            "crate_count": 860,
            "freight_cents": 430000,
        },
        {
            "reference": "GC-770-B",
            "product_family": "float_glass",
            "fragility": "oversize_fragile",
            "crate_count": 420,
            "freight_cents": 378000,
        },
    )
    walk = child_walker(engine, seed, "glass_ceramic_consignment", pid)
    walk("glass_ceramic_breakage_inspection", "passed")
    walk("glass_ceramic_breakage_inspection", "failed")
    walk(
        "glass_ceramic_crate_pack",
        "shipped",
        packing_kind="timber_crate",
        pack_weight_grams=96500000,
    )
    walk("glass_ceramic_kiln_batch", "graded", kiln_name="Kiln 2", batch_weight_grams=48000000)
    seed(
        "glass_ceramic_crate_pack",
        glass_ceramic_consignment=pid,
        packing_kind="foam_lined",
        pack_weight_grams=12000000,
    )
    assert glass_ceramics_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_product_family": {"ceramic_tile": 1, "float_glass": 1},
        "crate_count": 860,
        "freight_cents": 430000,
        "breakage_inspections_by_state": {"passed": 1, "failed": 1},
        "breakage_inspection_pass_bp": 5000,
        "shipped_pack_weight_grams": 96500000,
        "graded_batch_grams_by_kiln": {"Kiln 2": 48000000},
        "crate_packs_by_packing_kind": {"timber_crate": 1, "foam_lined": 1},
    }


def test_cruise_ship_supply_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cruise_supply_order",
        {
            "reference": "CR-190-A",
            "supply_category": "provisions",
            "service_window": "turnaround",
            "pallet_count": 180,
            "freight_cents": 540000,
        },
        {
            "reference": "CR-190-B",
            "supply_category": "beverage",
            "service_window": "overnight",
            "pallet_count": 120,
            "freight_cents": 288000,
        },
    )
    walk = child_walker(engine, seed, "cruise_supply_order", pid)
    walk("cruise_supply_cold_chain_check", "passed")
    walk("cruise_supply_cold_chain_check", "failed")
    walk(
        "cruise_supply_provision_lot",
        "accepted",
        storage_zone="chilled",
        lot_weight_grams=42500000,
    )
    walk(
        "cruise_supply_bonded_store_issue",
        "issued",
        store_name="Bonded Store A",
        issue_weight_grams=6800000,
    )
    seed(
        "cruise_supply_provision_lot",
        cruise_supply_order=pid,
        storage_zone="frozen",
        lot_weight_grams=18000000,
    )
    assert cruise_ship_supply_health(engine, ACTOR) == {
        "orders_by_state": {"ordered": 1, "cancelled": 1},
        "orders_by_supply_category": {"provisions": 1, "beverage": 1},
        "pallet_count": 180,
        "freight_cents": 540000,
        "cold_chain_checks_by_state": {"passed": 1, "failed": 1},
        "cold_chain_pass_bp": 5000,
        "accepted_lot_weight_grams": 42500000,
        "issued_store_grams_by_store": {"Bonded Store A": 6800000},
        "provision_lots_by_storage_zone": {"chilled": 1, "frozen": 1},
    }
