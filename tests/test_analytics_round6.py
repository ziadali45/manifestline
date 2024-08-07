"""Round-6 analytics health: exact aggregates over seeded rows."""

from __future__ import annotations

from conftest import ACTOR, child_walker, seed_pair
from manifestline.analytics_round6a import (
    canal_transit_operations_health,
    livestock_shipping_health,
    offshore_wind_logistics_health,
    sugar_bulk_trade_health,
)
from manifestline.analytics_round6b import (
    beverage_logistics_health,
    floriculture_logistics_health,
    rail_wagon_leasing_health,
    tyre_logistics_health,
)
from manifestline.analytics_round6c import (
    inland_container_depot_health,
    lng_terminal_operations_health,
    oil_spill_response_health,
    vessel_chartering_health,
)
from manifestline.engine import Engine


def test_offshore_wind_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "offshore_wind_campaign",
        {
            "reference": "OWC-610-A",
            "turbine_model": "vestas_v236",
            "site_zone": "north_sea",
            "turbine_count": 24,
            "freight_cents": 4820000,
        },
        {
            "reference": "OWC-610-B",
            "turbine_model": "siemens_sg14",
            "site_zone": "baltic",
            "turbine_count": 18,
            "freight_cents": 3610000,
        },
    )
    walk = child_walker(engine, seed, "offshore_wind_campaign", pid)
    walk("offshore_wind_foundation_install", "accepted")
    walk("offshore_wind_foundation_install", "rejected")
    walk("offshore_wind_blade_lift", "inspected", lift_weight_grams=42000000)
    walk(
        "offshore_wind_nacelle_delivery",
        "stored",
        deck_name="Main deck bay 2",
        nacelle_weight_grams=412000000,
    )
    seed("offshore_wind_weather_window", offshore_wind_campaign=pid, limit_kind="wind_speed")
    assert offshore_wind_logistics_health(engine, ACTOR) == {
        "campaigns_by_state": {"booked": 1, "cancelled": 1},
        "campaigns_by_turbine_model": {"vestas_v236": 1, "siemens_sg14": 1},
        "turbine_count": 24,
        "freight_cents": 4820000,
        "foundations_by_state": {"accepted": 1, "rejected": 1},
        "foundation_accept_bp": 5000,
        "inspected_lift_weight_grams": 42000000,
        "nacelle_weight_grams_by_deck": {"Main deck bay 2": 412000000},
        "weather_windows_by_limit_kind": {"wind_speed": 1},
    }


def test_canal_transit_operations_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "canal_transit_booking",
        {
            "reference": "CTB-830-A",
            "vessel_kind": "container",
            "canal_name": "suez",
            "hold_count": 9,
            "freight_cents": 735000,
        },
        {
            "reference": "CTB-830-B",
            "vessel_kind": "tanker",
            "canal_name": "panama",
            "hold_count": 12,
            "freight_cents": 910000,
        },
    )
    walk = child_walker(engine, seed, "canal_transit_booking", pid)
    walk("canal_transit_draft_survey", "cleared")
    walk("canal_transit_draft_survey", "restricted")
    walk("canal_transit_pilot_assignment", "completed", pilot_count=3)
    walk("canal_transit_lockage", "exiting", lock_name="Gatun upper", lockage_cents=182000)
    seed("canal_transit_delay_notice", canal_transit_booking=pid, cause_kind="congestion")
    assert canal_transit_operations_health(engine, ACTOR) == {
        "bookings_by_state": {"booked": 1, "cancelled": 1},
        "bookings_by_vessel_kind": {"container": 1, "tanker": 1},
        "hold_count": 9,
        "freight_cents": 735000,
        "draft_surveys_by_state": {"cleared": 1, "restricted": 1},
        "draft_clearance_bp": 5000,
        "completed_pilot_count": 3,
        "lockage_cents_by_lock": {"Gatun upper": 182000},
        "delay_notices_by_cause_kind": {"congestion": 1},
    }


def test_livestock_shipping_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "livestock_consignment",
        {
            "reference": "LS-410-A",
            "species": "cattle",
            "route_mode": "sea",
            "head_count": 840,
            "freight_cents": 1260000,
        },
        {
            "reference": "LS-410-B",
            "species": "sheep",
            "route_mode": "road",
            "head_count": 620,
            "freight_cents": 540000,
        },
    )
    walk = child_walker(engine, seed, "livestock_consignment", pid)
    walk("livestock_welfare_inspection", "passed")
    walk("livestock_welfare_inspection", "failed")
    walk("livestock_disembarkation_record", "completed", landed_count=836)
    walk("livestock_feed_reserve", "issued", feed_kind="hay", reserve_grams=48000000)
    seed("livestock_health_certificate", livestock_consignment=pid)
    assert livestock_shipping_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_species": {"cattle": 1, "sheep": 1},
        "head_count": 840,
        "freight_cents": 1260000,
        "welfare_inspections_by_state": {"passed": 1, "failed": 1},
        "welfare_pass_bp": 5000,
        "landed_count": 836,
        "feed_reserve_grams_by_kind": {"hay": 48000000},
        "health_certificates_by_state": {"drafted": 1},
    }


def test_sugar_bulk_trade_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "sugar_consignment",
        {
            "reference": "SG-720-A",
            "grade": "raw",
            "packing": "bulk",
            "load_grams": 25000000000,
            "freight_cents": 1875000,
        },
        {
            "reference": "SG-720-B",
            "grade": "refined",
            "packing": "bags",
            "load_grams": 12000000000,
            "freight_cents": 960000,
        },
    )
    walk = child_walker(engine, seed, "sugar_consignment", pid)
    walk("sugar_hold_inspection", "passed")
    walk("sugar_hold_inspection", "failed")
    walk("sugar_warehouse_receipt", "pledged", stored_grams=24500000000)
    walk(
        "sugar_refinery_intake",
        "melted",
        refinery_name="Delta Sugar",
        intake_grams=9800000000,
    )
    seed("sugar_polarisation_test", sugar_consignment=pid, method="hplc")
    assert sugar_bulk_trade_health(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "consignments_by_grade": {"raw": 1, "refined": 1},
        "load_grams": 25000000000,
        "freight_cents": 1875000,
        "hold_inspections_by_state": {"passed": 1, "failed": 1},
        "hold_inspection_pass_bp": 5000,
        "stored_grams": 24500000000,
        "intake_grams_by_refinery": {"Delta Sugar": 9800000000},
        "polarisation_tests_by_method": {"hplc": 1},
    }


def test_tyre_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tyre_consignment",
        {
            "reference": "TY-260-A",
            "tyre_class": "truck",
            "season": "winter",
            "pallet_count": 96,
            "freight_cents": 384000,
        },
        {
            "reference": "TY-260-B",
            "tyre_class": "passenger",
            "season": "summer",
            "pallet_count": 140,
            "freight_cents": 210000,
        },
    )
    walk = child_walker(engine, seed, "tyre_consignment", pid)
    walk("tyre_batch_inspection", "passed")
    walk("tyre_batch_inspection", "failed")
    walk("tyre_retread_run", "dispatched", tread_rubber_grams=12500000)
    walk(
        "tyre_warehouse_allocation",
        "picked",
        warehouse_name="Northgate Tyre Store",
        pallet_positions=88,
    )
    seed("tyre_warranty_claim", tyre_consignment=pid, claim_kind="sidewall")
    assert tyre_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_tyre_class": {"truck": 1, "passenger": 1},
        "pallet_count": 96,
        "freight_cents": 384000,
        "tyre_batch_inspection_by_state": {"passed": 1, "failed": 1},
        "check_pass_bp": 5000,
        "dispatched_tread_rubber_grams": 12500000,
        "pallet_positions_by_warehouse": {"Northgate Tyre Store": 88},
        "warranty_claims_by_kind": {"sidewall": 1},
    }


def test_floriculture_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "floriculture_consignment",
        {
            "reference": "FL-540-A",
            "flower_kind": "rose",
            "channel": "auction",
            "stem_count": 45000,
            "freight_cents": 675000,
        },
        {
            "reference": "FL-540-B",
            "flower_kind": "tulip",
            "channel": "wholesale",
            "stem_count": 38000,
            "freight_cents": 456000,
        },
    )
    walk = child_walker(engine, seed, "floriculture_consignment", pid)
    walk("floriculture_quality_grade", "passed")
    walk("floriculture_quality_grade", "failed")
    walk("floriculture_cold_room", "dispatched", crate_count=320)
    walk(
        "floriculture_delivery_round",
        "signed",
        florist_name="Bloom and Co",
        bucket_count=145,
    )
    seed(
        "floriculture_phytosanitary_certificate",
        floriculture_consignment=pid,
        pest_kind="thrips",
    )
    assert floriculture_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_flower_kind": {"rose": 1, "tulip": 1},
        "stem_count": 45000,
        "freight_cents": 675000,
        "floriculture_quality_grade_by_state": {"passed": 1, "failed": 1},
        "check_pass_bp": 5000,
        "dispatched_crates": 320,
        "buckets_by_florist": {"Bloom and Co": 145},
        "certificates_by_pest": {"thrips": 1},
    }


def test_beverage_logistics_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "beverage_consignment",
        {
            "reference": "BV-190-A",
            "beverage_kind": "beer",
            "channel": "on_trade",
            "case_count": 2400,
            "freight_cents": 288000,
        },
        {
            "reference": "BV-190-B",
            "beverage_kind": "wine",
            "channel": "retail",
            "case_count": 1800,
            "freight_cents": 342000,
        },
    )
    walk = child_walker(engine, seed, "beverage_consignment", pid)
    walk("beverage_bottle_inspection", "passed")
    walk("beverage_bottle_inspection", "failed")
    walk("beverage_keg_pool", "dispatched", keg_count=260)
    walk(
        "beverage_route_delivery",
        "invoiced",
        outlet_name="Harbour Arms",
        crate_count=175,
    )
    seed("beverage_cold_chain_audit", beverage_consignment=pid, auditor_name="Mina Adel")
    assert beverage_logistics_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_beverage_kind": {"beer": 1, "wine": 1},
        "case_count": 2400,
        "freight_cents": 288000,
        "inspections_by_state": {"passed": 1, "failed": 1},
        "inspection_pass_bp": 5000,
        "dispatched_keg_count": 260,
        "crate_count_by_outlet_name": {"Harbour Arms": 175},
        "beverage_cold_chain_audit_by_auditor_name": {"Mina Adel": 1},
    }


def test_rail_wagon_leasing_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rail_wagon_lease",
        {
            "reference": "RW-680-A",
            "wagon_kind": "tank",
            "lease_term": "annual",
            "wagon_count": 42,
            "freight_cents": 924000,
        },
        {
            "reference": "RW-680-B",
            "wagon_kind": "hopper",
            "lease_term": "spot",
            "wagon_count": 30,
            "freight_cents": 510000,
        },
    )
    walk = child_walker(engine, seed, "rail_wagon_lease", pid)
    walk("rail_wagon_inspection", "passed")
    walk("rail_wagon_inspection", "failed")
    walk("rail_wagon_maintenance_job", "completed", parts_count=137)
    walk(
        "rail_wagon_hire_invoice",
        "paid",
        billing_period="2027-08",
        invoice_cents=462000,
    )
    seed("rail_wagon_cleaning_certificate", rail_wagon_lease=pid, cleaning_kind="steam")
    assert rail_wagon_leasing_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_wagon_kind": {"tank": 1, "hopper": 1},
        "wagon_count": 42,
        "freight_cents": 924000,
        "inspections_by_state": {"passed": 1, "failed": 1},
        "inspection_pass_bp": 5000,
        "dispatched_parts_count": 137,
        "invoice_cents_by_billing_period": {"2027-08": 462000},
        "rail_wagon_cleaning_certificate_by_cleaning_kind": {"steam": 1},
    }


def test_inland_container_depot_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "inland_depot_consignment",
        {
            "reference": "ICD-330-A",
            "container_kind": "reefer",
            "transport_mode": "rail",
            "container_count": 64,
            "freight_cents": 512000,
        },
        {
            "reference": "ICD-330-B",
            "container_kind": "dry",
            "transport_mode": "road",
            "container_count": 48,
            "freight_cents": 288000,
        },
    )
    walk = child_walker(engine, seed, "inland_depot_consignment", pid)
    walk("inland_depot_customs_hold", "cleared")
    walk("inland_depot_customs_hold", "seized")
    walk("inland_depot_lift", "completed", lift_count=59)
    walk("inland_depot_storage_invoice", "paid", storage_cents=76800)
    assert inland_container_depot_health(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "consignments_by_container_kind": {"reefer": 1, "dry": 1},
        "container_count": 64,
        "freight_cents": 512000,
        "lifts_by_state": {"completed": 1},
        "completed_lift_count": 59,
        "customs_holds_by_state": {"cleared": 1, "seized": 1},
        "customs_clearance_bp": 5000,
        "storage_cents_by_state": {"paid": 76800},
    }


def test_vessel_chartering_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "vessel_charter_fixture",
        {
            "reference": "VC-470-A",
            "charter_kind": "time",
            "vessel_kind": "tanker",
            "deadweight_grams": 85000000000,
            "freight_cents": 2400000,
        },
        {
            "reference": "VC-470-B",
            "charter_kind": "voyage",
            "vessel_kind": "bulk",
            "deadweight_grams": 60000000000,
            "freight_cents": 1350000,
        },
    )
    walk = child_walker(engine, seed, "vessel_charter_fixture", pid)
    walk("vessel_charter_redelivery_survey", "passed")
    walk("vessel_charter_redelivery_survey", "failed")
    walk("vessel_charter_hire_statement", "paid", hire_day_count=27)
    walk(
        "vessel_charter_offhire_event",
        "credited",
        cause="breakdown",
        offhire_cents=180000,
    )
    assert vessel_chartering_health(engine, ACTOR) == {
        "fixtures_by_state": {"negotiated": 1, "cancelled": 1},
        "fixtures_by_charter_kind": {"time": 1, "voyage": 1},
        "deadweight_grams": 85000000000,
        "freight_cents": 2400000,
        "hire_statements_by_state": {"paid": 1},
        "paid_hire_day_count": 27,
        "redelivery_surveys_by_state": {"passed": 1, "failed": 1},
        "redelivery_pass_bp": 5000,
        "offhire_cents_by_cause": {"breakdown": 180000},
    }


def test_oil_spill_response_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "oil_spill_incident",
        {
            "reference": "OS-920-A",
            "oil_kind": "crude",
            "source": "vessel",
            "spill_grams": 4200000000,
            "freight_cents": 860000,
        },
        {
            "reference": "OS-920-B",
            "oil_kind": "diesel",
            "source": "terminal",
            "spill_grams": 900000000,
            "freight_cents": 210000,
        },
    )
    walk = child_walker(engine, seed, "oil_spill_incident", pid)
    walk("oil_spill_wildlife_rescue", "released")
    walk("oil_spill_wildlife_rescue", "died")
    walk("oil_spill_skimmer_run", "completed", recovered_grams=2600000000)
    walk(
        "oil_spill_waste_disposal",
        "disposed",
        waste_kind="oiled_sand",
        waste_grams=5400000000,
    )
    seed("oil_spill_claim", oil_spill_incident=pid, claim_kind="fisheries")
    assert oil_spill_response_health(engine, ACTOR) == {
        "incidents_by_state": {"reported": 1, "cancelled": 1},
        "incidents_by_oil_kind": {"crude": 1, "diesel": 1},
        "spill_grams": 4200000000,
        "freight_cents": 860000,
        "wildlife_rescues_by_state": {"released": 1, "died": 1},
        "wildlife_release_bp": 5000,
        "recovered_grams": 2600000000,
        "disposed_waste_grams_by_kind": {"oiled_sand": 5400000000},
        "claims_by_kind": {"fisheries": 1},
    }


def test_lng_terminal_operations_health_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lng_cargo",
        {
            "reference": "LNG-150-A",
            "trade_kind": "term",
            "operation": "import",
            "parcel_grams": 68000000000,
            "freight_cents": 3100000,
        },
        {
            "reference": "LNG-150-B",
            "trade_kind": "spot",
            "operation": "export",
            "parcel_grams": 45000000000,
            "freight_cents": 2250000,
        },
    )
    walk = child_walker(engine, seed, "lng_cargo", pid)
    walk("lng_loading_arm_inspection", "passed")
    walk("lng_loading_arm_inspection", "failed")
    walk("lng_regasification_run", "completed", sendout_grams=39500000000)
    walk(
        "lng_truck_loading",
        "dispatched",
        haulier_name="North Haulage",
        loaded_grams=1250000000,
    )
    seed("lng_gas_quality_test", lng_cargo=pid, sample_kind="sendout")
    assert lng_terminal_operations_health(engine, ACTOR) == {
        "cargoes_by_state": {"nominated": 1, "cancelled": 1},
        "cargoes_by_trade_kind": {"term": 1, "spot": 1},
        "parcel_grams": 68000000000,
        "freight_cents": 3100000,
        "loading_arm_inspections_by_state": {"passed": 1, "failed": 1},
        "loading_arm_pass_bp": 5000,
        "completed_sendout_grams": 39500000000,
        "dispatched_truck_grams_by_haulier": {"North Haulage": 1250000000},
        "gas_quality_tests_by_sample_kind": {"sendout": 1},
    }
