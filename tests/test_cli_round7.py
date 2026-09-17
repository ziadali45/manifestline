"""End-to-end CLI scenarios, round 6c: cable, polar, fertilizer, resin, equine,
seafood, cosmetics, footwear, chassis, dry dock, port state, shore power.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "specialist.db")


def test_subsea_cable_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "subsea_cable_project",
        "reference=SCL-720|cable_kind=hvdc|route_zone=north_sea|"
        "segment_count=14|freight_cents=69400.00|sail_on=2027-09-02",
    )
    assert parent["id"] == "subsea_cable_project-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 6_940_000)
    ref = "subsea_cable_project=subsea_cable_project-000001|"
    drum = _seed(
        db,
        capsys,
        "subsea_cable_drum_load",
        ref + "code=SCD-32|drum_kind=carousel|cable_length_mm=48000000|"
        "drum_count=3|loading_cents=2140.00|loaded_on=2027-09-04",
    )
    lay = _seed(
        db,
        capsys,
        "subsea_cable_lay_operation",
        ref + "code=SCLAY-47|burial_depth_mm=1500|cable_weight_grams=92000000|"
        "joint_count=5|lay_cents=8420.00|laid_on=2027-09-06",
    )
    _move(db, capsys, "subsea_cable_project", parent["id"], "surveyed")
    _move(
        db,
        capsys,
        "subsea_cable_drum_load",
        drum["id"],
        "spooled",
        "secured",
        "loaded",
        "shipped",
    )
    _move(
        db,
        capsys,
        "subsea_cable_lay_operation",
        lay["id"],
        "paying_out",
        "buried",
        "inspected",
        "completed",
    )
    assert _get(db, capsys, "subsea_cable_project", parent["id"])["state"] == "surveyed"
    _reports(
        db,
        capsys,
        {
            "subsea-cable-logistics-drum-load-costs": {
                "shipped_subsea_cable_drum_load_totals": {
                    "loading_cents": 214_000,
                    "drum_count": 3,
                },
                "lay_cents_by_state": {"completed": 842_000},
            }
        },
    )
    assert _analytics(db, capsys, "subsea-cable-logistics-health") == {
        "projects_by_state": {"surveyed": 1},
        "projects_by_cable_kind": {"hvdc": 1},
        "segment_count": 14,
        "freight_cents": 6_940_000,
        "armour_inspections_by_state": {},
        "armour_inspection_pass_bp": None,
        "shipped_cable_length_mm": 48_000_000,
        "track_length_mm_by_survey_vessel": {},
        "jointing_by_joint_kind": {},
    }


def test_polar_shipping_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "polar_voyage",
        "reference=POL-940|vessel_class=pc5|route_zone=northeast_passage|"
        "container_count=420|freight_cents=238000.00|sail_on=2027-11-02",
    )
    assert parent["id"] == "polar_voyage-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 23_800_000)
    ref = "polar_voyage=polar_voyage-000001|"
    kit = _seed(
        db,
        capsys,
        "polar_cold_weather_kit",
        ref + "code=PCK-37|kit_kind=survival|suit_count=28|"
        "kit_weight_grams=1840000|kit_cents=920.00|packed_on=2027-11-01",
    )
    cache = _seed(
        db,
        capsys,
        "polar_fuel_cache",
        ref + "code=PFC-53|fuel_grams=480000000|drum_count=240|"
        "cache_cents=3560.00|staged_on=2027-11-04",
    )
    _move(db, capsys, "polar_voyage", parent["id"], "provisioned")
    _move(db, capsys, "polar_cold_weather_kit", kit["id"], "checked", "loaded", "deployed")
    _move(
        db,
        capsys,
        "polar_fuel_cache",
        cache["id"],
        "inspected",
        "loaded",
        "delivered",
        "verified",
    )
    assert _get(db, capsys, "polar_voyage", parent["id"])["state"] == "provisioned"
    _reports(
        db,
        capsys,
        {
            "polar-shipping-kit-costs": {
                "deployed_polar_cold_weather_kit_totals": {"kit_cents": 92_000, "suit_count": 28},
                "cache_cents_by_state": {"verified": 356_000},
            }
        },
    )
    assert _analytics(db, capsys, "polar-shipping-health") == {
        "voyages_by_state": {"provisioned": 1},
        "voyages_by_vessel_class": {"pc5": 1},
        "container_count": 420,
        "freight_cents": 23_800_000,
        "hull_inspections_by_state": {},
        "hull_inspection_pass_bp": None,
        "deployed_kit_weight_grams": 1_840_000,
        "escort_cents_by_escort_vessel": {},
        "cold_weather_kits_by_kit_kind": {"survival": 1},
    }


def test_fertilizer_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "fertilizer_consignment",
        "reference=FZ-815|product_kind=urea|form=granular|"
        "load_grams=24000000000|freight_cents=31200.00|ship_on=2027-10-11",
    )
    assert parent["id"] == "fertilizer_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 3_120_000)
    ref = "fertilizer_consignment=fertilizer_consignment-000001|"
    bagging = _seed(
        db,
        capsys,
        "fertilizer_bagging_line",
        ref + "code=FBL-19|bag_count=480000|bag_weight_grams=50000|"
        "seal_failure_bp=8|bagging_cents=9240.00|bagged_on=2027-10-09",
    )
    assay = _seed(
        db,
        capsys,
        "fertilizer_nutrient_assay",
        ref + "code=FNA-58|method=titration|nitrogen_bp=4620|sample_count=12|"
        "assay_cents=940.00|sampled_on=2027-10-07",
    )
    _move(db, capsys, "fertilizer_consignment", parent["id"], "blended")
    _move(db, capsys, "fertilizer_bagging_line", bagging["id"], "running", "completed")
    _move(db, capsys, "fertilizer_nutrient_assay", assay["id"], "analysed", "certified")
    assert _get(db, capsys, "fertilizer_consignment", parent["id"])["state"] == "blended"
    _reports(
        db,
        capsys,
        {
            "fertilizer-logistics-bagging-costs": {
                "completed_fertilizer_bagging_line_totals": {
                    "bagging_cents": 924_000,
                    "bag_count": 480_000,
                },
                "assay_cents_by_state": {"certified": 94_000},
            }
        },
    )
    assert _analytics(db, capsys, "fertilizer-logistics-health") == {
        "consignments_by_state": {"blended": 1},
        "consignments_by_product_kind": {"urea": 1},
        "load_grams": 24_000_000_000,
        "freight_cents": 3_120_000,
        "nutrient_assays_by_state": {"certified": 1},
        "assay_certified_bp": 10_000,
        "completed_bag_count": 480_000,
        "allocated_grams_by_silo": {},
        "caking_treatments_by_coating_kind": {},
    }


def test_plastic_resin_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "resin_consignment",
        "reference=PR-660|polymer_kind=polyethylene|form=pellets|"
        "load_grams=19500000000|freight_cents=27450.00|ship_on=2027-12-02",
    )
    assert parent["id"] == "resin_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_745_000)
    ref = "resin_consignment=resin_consignment-000001|"
    bagging = _seed(
        db,
        capsys,
        "resin_bagging_run",
        ref + "code=RBR-24|bag_count=390000|bag_weight_grams=25000|"
        "film_thickness_mm=120|bagging_cents=6550.00|bagged_on=2027-12-01",
    )
    check = _seed(
        db,
        capsys,
        "resin_contamination_check",
        ref + "code=RCC-76|inspector_name=J. Lindqvist|foreign_particle_count=4|"
        "contamination_bp=18|check_cents=970.00|checked_on=2027-11-30",
    )
    _move(db, capsys, "resin_consignment", parent["id"], "packed")
    _move(db, capsys, "resin_bagging_run", bagging["id"], "running", "completed")
    _move(db, capsys, "resin_contamination_check", check["id"], "inspected", "passed")
    assert _get(db, capsys, "resin_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "plastic-resin-logistics-bagging-costs": {
                "completed_resin_bagging_run_totals": {
                    "bagging_cents": 655_000,
                    "bag_count": 390_000,
                },
                "check_cents_by_state": {"passed": 97_000},
            }
        },
    )
    assert _analytics(db, capsys, "plastic-resin-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_polymer_kind": {"polyethylene": 1},
        "load_grams": 19_500_000_000,
        "freight_cents": 2_745_000,
        "contamination_checks_by_state": {"passed": 1},
        "contamination_pass_bp": 10_000,
        "completed_bag_count": 390_000,
        "delivered_grams_by_converter": {},
        "recycled_content_claims_by_kind": {},
    }


def test_equine_transport_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "equine_consignment",
        "reference=EQN-420|horse_class=racehorse|journey_kind=competition|"
        "horse_count=6|freight_cents=23800.00|ship_on=2027-09-10",
    )
    assert parent["id"] == "equine_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_380_000)
    ref = "equine_consignment=equine_consignment-000001|"
    vet = _seed(
        db,
        capsys,
        "equine_vet_check",
        ref + "code=EVC-28|check_kind=export|examined_count=6|sample_count=12|"
        "check_cents=720.00|examined_on=2027-09-08",
    )
    passport = _seed(
        db,
        capsys,
        "equine_passport_check",
        ref + "code=EPC-47|document_kind=passport|page_count=32|"
        "discrepancy_count=1|verification_cents=210.00|submitted_on=2027-09-07",
    )
    _move(db, capsys, "equine_consignment", parent["id"], "loaded")
    _move(db, capsys, "equine_vet_check", vet["id"], "examined", "passed")
    _move(db, capsys, "equine_passport_check", passport["id"], "verified", "endorsed")
    assert _get(db, capsys, "equine_consignment", parent["id"])["state"] == "loaded"
    _reports(
        db,
        capsys,
        {
            "equine-transport-vet-check-costs": {
                "passed_equine_vet_check_totals": {"check_cents": 72_000, "examined_count": 6},
                "verification_cents_by_state": {"endorsed": 21_000},
            }
        },
    )
    assert _analytics(db, capsys, "equine-transport-health") == {
        "consignments_by_state": {"loaded": 1},
        "consignments_by_horse_class": {"racehorse": 1},
        "horse_count": 6,
        "freight_cents": 2_380_000,
        "equine_vet_check_by_state": {"passed": 1},
        "check_pass_bp": 10_000,
        "occupied_stalls": 0,
        "feed_grams_by_kind": {},
        "passport_checks_by_document": {"passport": 1},
    }


def test_seafood_cold_chain_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "seafood_consignment",
        "reference=SEA-540|species=salmon|product_form=fillet|crate_count=420|"
        "freight_cents=19200.00|ship_on=2027-11-18",
    )
    assert parent["id"] == "seafood_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_920_000)
    ref = "seafood_consignment=seafood_consignment-000001|"
    temperature = _seed(
        db,
        capsys,
        "seafood_temperature_check",
        ref + "code=STC-33|probe_kind=core|sample_count=36|excursion_bp=90|"
        "check_cents=440.00|checked_on=2027-11-17",
    )
    audit = _seed(
        db,
        capsys,
        "seafood_hygiene_audit",
        ref + "code=SHA-27|audit_kind=haccp|finding_count=2|score_bp=9400|"
        "audit_cents=730.00|audited_on=2027-11-16",
    )
    _move(db, capsys, "seafood_consignment", parent["id"], "chilled")
    _move(db, capsys, "seafood_temperature_check", temperature["id"], "probed", "passed")
    _move(db, capsys, "seafood_hygiene_audit", audit["id"], "audited", "passed", "closed")
    assert _get(db, capsys, "seafood_consignment", parent["id"])["state"] == "chilled"
    _reports(
        db,
        capsys,
        {
            "seafood-cold-chain-temperature-check-costs": {
                "passed_seafood_temperature_check_totals": {
                    "check_cents": 44_000,
                    "sample_count": 36,
                },
                "audit_cents_by_state": {"closed": 73_000},
            }
        },
    )
    assert _analytics(db, capsys, "seafood-cold-chain-health") == {
        "consignments_by_state": {"chilled": 1},
        "consignments_by_species": {"salmon": 1},
        "crate_count": 420,
        "freight_cents": 1_920_000,
        "seafood_temperature_check_by_state": {"passed": 1},
        "check_pass_bp": 10_000,
        "loaded_ice_grams": 0,
        "crates_by_market": {},
        "audits_by_kind": {"haccp": 1},
    }


def test_cosmetics_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "cosmetics_consignment",
        "reference=COS-320|product_family=skincare|temperature_class=cool|"
        "carton_count=420|freight_cents=13250.00|ship_on=2027-09-08",
    )
    assert parent["id"] == "cosmetics_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_325_000)
    ref = "cosmetics_consignment=cosmetics_consignment-000001|"
    kit = _seed(
        db,
        capsys,
        "cosmetics_sample_kit",
        ref + "code=CSK-47|campaign_name=Autumn glow launch|kit_count=2400|"
        "sample_count=9600|kit_cents=2880.00|packed_on=2027-09-07",
    )
    expiry = _seed(
        db,
        capsys,
        "cosmetics_expiry_check",
        ref + "code=CEC-14|warehouse_name=Eastvale beauty hub|batch_count=58|"
        "near_expiry_count=6|check_cents=890.00|checked_on=2027-09-06",
    )
    _move(db, capsys, "cosmetics_consignment", parent["id"], "packed")
    _move(db, capsys, "cosmetics_sample_kit", kit["id"], "packed", "shipped")
    _move(db, capsys, "cosmetics_expiry_check", expiry["id"], "checked", "passed")
    assert _get(db, capsys, "cosmetics_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "cosmetics-logistics-sample-kit-costs": {
                "shipped_cosmetics_sample_kit_totals": {"kit_cents": 288_000, "kit_count": 2400},
                "check_cents_by_state": {"passed": 89_000},
            }
        },
    )
    assert _analytics(db, capsys, "cosmetics-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_product_family": {"skincare": 1},
        "carton_count": 420,
        "freight_cents": 1_325_000,
        "inspections_by_state": {"passed": 1},
        "inspection_pass_bp": 10_000,
        "dispatched_kit_count": 2400,
        "label_count_by_market": {},
        "cosmetics_sample_kit_by_campaign_name": {"Autumn glow launch": 1},
    }


def test_footwear_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "footwear_consignment",
        "reference=FTW-540|footwear_kind=running|season=autumn|pair_count=8400|"
        "freight_cents=16800.00|ship_on=2027-10-11",
    )
    assert parent["id"] == "footwear_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_680_000)
    ref = "footwear_consignment=footwear_consignment-000001|"
    allocation = _seed(
        db,
        capsys,
        "footwear_store_allocation",
        ref + "code=FSA-84|store_name=High Street flagship|"
        "allocated_pair_count=1260|allocation_cents=2140.00|allocated_on=2027-10-10",
    )
    qc = _seed(
        db,
        capsys,
        "footwear_carton_qc",
        ref + "code=FCQ-39|factory_name=Portside shoe works|carton_count=700|"
        "defect_count=18|qc_cents=1320.00|inspected_on=2027-10-09",
    )
    _move(db, capsys, "footwear_consignment", parent["id"], "sorted")
    _move(
        db,
        capsys,
        "footwear_store_allocation",
        allocation["id"],
        "allocated",
        "picked",
        "shipped",
    )
    _move(db, capsys, "footwear_carton_qc", qc["id"], "inspected", "passed")
    assert _get(db, capsys, "footwear_consignment", parent["id"])["state"] == "sorted"
    _reports(
        db,
        capsys,
        {
            "footwear-logistics-allocation-costs": {
                "shipped_footwear_store_allocation_totals": {
                    "allocation_cents": 214_000,
                    "allocated_pair_count": 1260,
                },
                "qc_cents_by_state": {"passed": 132_000},
            }
        },
    )
    assert _analytics(db, capsys, "footwear-logistics-health") == {
        "consignments_by_state": {"sorted": 1},
        "consignments_by_footwear_kind": {"running": 1},
        "pair_count": 8400,
        "freight_cents": 1_680_000,
        "inspections_by_state": {"passed": 1},
        "inspection_pass_bp": 10_000,
        "dispatched_allocated_pair_count": 1260,
        "allocated_pair_count_by_store_name": {"High Street flagship": 1260},
        "footwear_moisture_test_by_method": {},
    }


def test_chassis_pooling_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "chassis_pool_agreement",
        "reference=CHP-410|pool_model=cooperative|region=central|"
        "chassis_count=240|freight_cents=12400.00|start_on=2027-08-03",
    )
    assert parent["id"] == "chassis_pool_agreement-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_240_000)
    ref = "chassis_pool_agreement=chassis_pool_agreement-000001|"
    unit = _seed(
        db,
        capsys,
        "chassis_pool_unit",
        ref + "code=CPU-71|size_kind=forty|axle_count=2|tare_grams=3200000|"
        "daily_rate_cents=45.00|registered_on=2027-08-04",
    )
    inspection = _seed(
        db,
        capsys,
        "chassis_pool_inspection",
        ref + "code=CPI-19|tyre_count=8|tread_depth_mm=9|defect_count=1|"
        "inspection_cents=185.00|inspected_on=2027-08-05",
    )
    _move(db, capsys, "chassis_pool_agreement", parent["id"], "active")
    _move(db, capsys, "chassis_pool_unit", unit["id"], "inspected", "available")
    _move(db, capsys, "chassis_pool_inspection", inspection["id"], "inspected", "passed")
    assert _get(db, capsys, "chassis_pool_agreement", parent["id"])["state"] == "active"
    _reports(
        db,
        capsys,
        {
            "chassis-pooling-unit-costs": {
                "available_chassis_pool_unit_totals": {"daily_rate_cents": 4500, "axle_count": 2},
                "inspection_cents_by_state": {"passed": 18_500},
            }
        },
    )
    assert _analytics(db, capsys, "chassis-pooling-health") == {
        "agreements_by_state": {"active": 1},
        "agreements_by_pool_model": {"cooperative": 1},
        "chassis_count": 240,
        "freight_cents": 1_240_000,
        "units_by_state": {"available": 1},
        "available_axle_count": 2,
        "inspections_by_state": {"passed": 1},
        "inspection_pass_bp": 10_000,
        "billing_cents_by_state": {},
    }


def test_dry_dock_operations_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "drydock_booking",
        "reference=DDO-150|vessel_kind=bulk_carrier|dock_kind=graving|"
        "displacement_grams=42000000000|freight_cents=84500.00|dock_on=2027-10-04",
    )
    assert parent["id"] == "drydock_booking-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 8_450_000)
    ref = "drydock_booking=drydock_booking-000001|"
    coating = _seed(
        db,
        capsys,
        "drydock_coating_run",
        ref + "code=DDC-29|coating_kind=antifouling|panel_count=58|"
        "paint_grams=1240000|coating_cents=6930.00|coated_on=2027-10-07",
    )
    survey = _seed(
        db,
        capsys,
        "drydock_hull_survey",
        ref + "code=DDH-47|plate_count=132|wastage_bp=640|reading_count=480|"
        "survey_cents=2860.00|surveyed_on=2027-10-06",
    )
    _move(db, capsys, "drydock_booking", parent["id"], "surveyed")
    _move(
        db,
        capsys,
        "drydock_coating_run",
        coating["id"],
        "blasted",
        "primed",
        "coated",
        "cured",
    )
    _move(db, capsys, "drydock_hull_survey", survey["id"], "surveyed", "passed")
    assert _get(db, capsys, "drydock_booking", parent["id"])["state"] == "surveyed"
    _reports(
        db,
        capsys,
        {
            "dry-dock-operations-coating-costs": {
                "cured_drydock_coating_run_totals": {"coating_cents": 693_000, "panel_count": 58},
                "survey_cents_by_state": {"passed": 286_000},
            }
        },
    )
    assert _analytics(db, capsys, "dry-dock-operations-health") == {
        "bookings_by_state": {"surveyed": 1},
        "bookings_by_vessel_kind": {"bulk_carrier": 1},
        "displacement_grams": 42_000_000_000,
        "freight_cents": 8_450_000,
        "coating_runs_by_state": {"cured": 1},
        "cured_panel_count": 58,
        "hull_surveys_by_state": {"passed": 1},
        "hull_survey_pass_bp": 10_000,
        "discharge_grams_by_state": {},
    }


def test_port_state_control_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "port_state_inspection",
        "reference=PSC-410|regime=paris_mou|vessel_kind=bulk_carrier|"
        "inspector_count=3|freight_cents=12400.00|inspected_on=2027-08-03",
    )
    assert parent["id"] == "port_state_inspection-000001"
    assert (parent["state"], parent["freight_cents"]) == ("scheduled", 1_240_000)
    ref = "port_state_inspection=port_state_inspection-000001|"
    detention = _seed(
        db,
        capsys,
        "port_state_detention_order",
        ref + "code=PDO-12|ground=fire_safety|berth_name=North Quay berth 4|"
        "detention_days=6|detention_cents=3150.00|issued_on=2027-08-04",
    )
    rectification = _seed(
        db,
        capsys,
        "port_state_rectification",
        ref + "code=PSR-29|contractor_name=Harbour Marine Repairs|crew_count=8|"
        "parts_grams=145000|repair_cents=4820.00|completed_on=2027-08-09",
    )
    _move(db, capsys, "port_state_inspection", parent["id"], "boarded")
    _move(db, capsys, "port_state_detention_order", detention["id"], "served", "lifted")
    _move(
        db,
        capsys,
        "port_state_rectification",
        rectification["id"],
        "in_progress",
        "completed",
        "verified",
    )
    assert _get(db, capsys, "port_state_inspection", parent["id"])["state"] == "boarded"
    _reports(
        db,
        capsys,
        {
            "port-state-control-detention-costs": {
                "lifted_port_state_detention_order_totals": {
                    "detention_cents": 315_000,
                    "detention_days": 6,
                },
                "repair_cents_by_state": {"verified": 482_000},
            }
        },
    )
    assert _analytics(db, capsys, "port-state-control-health") == {
        "inspections_by_state": {"boarded": 1},
        "inspections_by_regime": {"paris_mou": 1},
        "inspector_count": 3,
        "freight_cents": 1_240_000,
        "reinspections_by_state": {},
        "reinspection_pass_bp": None,
        "lifted_detention_days": 6,
        "rectification_cents_by_category": {},
        "certificate_checks_by_kind": {},
    }


def test_shore_power_operations_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "shore_power_connection",
        "reference=SHO-260|supply_kind=ac_60hz|vessel_kind=cruise|"
        "cable_count=4|freight_cents=16800.00|connect_on=2027-08-07",
    )
    assert parent["id"] == "shore_power_connection-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_680_000)
    ref = "shore_power_connection=shore_power_connection-000001|"
    meter = _seed(
        db,
        capsys,
        "shore_power_meter_reading",
        ref + "code=SPM-41|meter_name=Berth 7 main meter|energy_units_count=48200|"
        "load_factor_bp=7350|reading_cents=2910.00|read_on=2027-08-08",
    )
    fault = _seed(
        db,
        capsys,
        "shore_power_fault_report",
        ref + "code=SPF-58|fault_kind=connector_damage|fault_count=3|"
        "repair_cents=970.00|reported_on=2027-08-08",
    )
    _move(db, capsys, "shore_power_connection", parent["id"], "cable_connected")
    _move(
        db,
        capsys,
        "shore_power_meter_reading",
        meter["id"],
        "read",
        "validated",
        "invoiced",
    )
    _move(
        db,
        capsys,
        "shore_power_fault_report",
        fault["id"],
        "diagnosed",
        "repaired",
        "closed",
    )
    assert _get(db, capsys, "shore_power_connection", parent["id"])["state"] == "cable_connected"
    _reports(
        db,
        capsys,
        {
            "shore-power-operations-metering-costs": {
                "invoiced_shore_power_meter_reading_totals": {
                    "reading_cents": 291_000,
                    "energy_units_count": 48_200,
                },
                "repair_cents_by_state": {"closed": 97_000},
            }
        },
    )
    assert _analytics(db, capsys, "shore-power-operations-health") == {
        "connections_by_state": {"cable_connected": 1},
        "connections_by_supply_kind": {"ac_60hz": 1},
        "cable_count": 4,
        "freight_cents": 1_680_000,
        "cable_inspections_by_state": {},
        "cable_inspection_pass_bp": None,
        "invoiced_energy_units": 48_200,
        "repair_cents_by_fault_kind": {"connector_damage": 97_000},
        "tariff_contracts_by_kind": {},
    }
