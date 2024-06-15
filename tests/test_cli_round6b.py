"""End-to-end CLI scenarios, round 6b: drinks, wagons, depot, charter, spill, LNG.

Each scenario seeds the guide's parent plus two children through
``cli_create_args``/``main --json`` (via the marine helpers), transitions
them to the states the chosen report and the area health command count,
then asserts the exact report and health JSON. Money is seeded in
``--set`` as dollars.decimals and asserted back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "round6b.db")


def test_beverage_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "beverage_consignment",
        "reference=BEV-710|beverage_kind=beer|channel=on_trade|case_count=640|"
        "freight_cents=21400.00|ship_on=2027-08-03",
    )
    assert parent["id"] == "beverage_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_140_000)
    ref = "beverage_consignment=beverage_consignment-000001|"
    keg = _seed(
        db,
        capsys,
        "beverage_keg_pool",
        ref + "code=BKP-72|keg_kind=steel|keg_count=120|keg_diameter_mm=408|"
        "deposit_cents=3600.00|washed_on=2027-08-02",
    )
    inspection = _seed(
        db,
        capsys,
        "beverage_bottle_inspection",
        ref + "code=BBI-19|line_name=Line 4 bottling hall|bottle_count=9600|"
        "chipped_count=23|inspection_cents=1180.00|inspected_on=2027-08-01",
    )
    _move(db, capsys, "beverage_consignment", parent["id"], "picked")
    _move(db, capsys, "beverage_keg_pool", keg["id"], "washed", "filled", "dispatched")
    _move(db, capsys, "beverage_bottle_inspection", inspection["id"], "inspected", "passed")
    assert _get(db, capsys, "beverage_consignment", parent["id"])["state"] == "picked"
    _reports(
        db,
        capsys,
        {
            "beverage-logistics-keg-costs": {
                "dispatched_beverage_keg_pool_totals": {
                    "deposit_cents": 360_000,
                    "keg_count": 120,
                },
                "inspection_cents_by_state": {"passed": 118_000},
            }
        },
    )
    assert _analytics(db, capsys, "beverage-logistics-health") == {
        "consignments_by_state": {"picked": 1},
        "consignments_by_beverage_kind": {"beer": 1},
        "case_count": 640,
        "freight_cents": 2_140_000,
        "inspections_by_state": {"passed": 1},
        "inspection_pass_bp": 10_000,
        "dispatched_keg_count": 120,
        "crate_count_by_outlet_name": {},
        "beverage_cold_chain_audit_by_auditor_name": {},
    }


def test_rail_wagon_leasing_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "rail_wagon_lease",
        "reference=RWL-190|wagon_kind=tank|lease_term=annual|wagon_count=36|"
        "freight_cents=48600.00|ship_on=2027-11-15",
    )
    assert parent["id"] == "rail_wagon_lease-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 4_860_000)
    ref = "rail_wagon_lease=rail_wagon_lease-000001|"
    job = _seed(
        db,
        capsys,
        "rail_wagon_maintenance_job",
        ref + "code=RWM-71|job_kind=brake|parts_count=148|"
        "maintenance_cents=6120.00|started_on=2027-11-13",
    )
    inspection = _seed(
        db,
        capsys,
        "rail_wagon_inspection",
        ref + "code=RWI-44|depot_name=North yard depot|bogie_count=72|"
        "defect_count=5|inspection_cents=2860.00|inspected_on=2027-11-12",
    )
    _move(db, capsys, "rail_wagon_lease", parent["id"], "inspected")
    _move(db, capsys, "rail_wagon_maintenance_job", job["id"], "in_workshop", "completed")
    _move(db, capsys, "rail_wagon_inspection", inspection["id"], "inspected", "passed")
    assert _get(db, capsys, "rail_wagon_lease", parent["id"])["state"] == "inspected"
    _reports(
        db,
        capsys,
        {
            "rail-wagon-leasing-maintenance-costs": {
                "completed_rail_wagon_maintenance_job_totals": {
                    "maintenance_cents": 612_000,
                    "parts_count": 148,
                },
                "inspection_cents_by_state": {"passed": 286_000},
            }
        },
    )
    assert _analytics(db, capsys, "rail-wagon-leasing-health") == {
        "consignments_by_state": {"inspected": 1},
        "consignments_by_wagon_kind": {"tank": 1},
        "wagon_count": 36,
        "freight_cents": 4_860_000,
        "inspections_by_state": {"passed": 1},
        "inspection_pass_bp": 10_000,
        "dispatched_parts_count": 148,
        "invoice_cents_by_billing_period": {},
        "rail_wagon_cleaning_certificate_by_cleaning_kind": {},
    }


def test_inland_container_depot_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "inland_depot_consignment",
        "reference=ICD-720|container_kind=dry|transport_mode=rail|"
        "container_count=36|freight_cents=19800.00|arrival_on=2027-09-02",
    )
    assert parent["id"] == "inland_depot_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_980_000)
    ref = "inland_depot_consignment=inland_depot_consignment-000001|"
    lift = _seed(
        db,
        capsys,
        "inland_depot_lift",
        ref + "code=IDL-58|crane_kind=reach_stacker|lift_count=12|"
        "load_grams=21600000|lift_cents=728.00|lifted_on=2027-09-05",
    )
    hold = _seed(
        db,
        capsys,
        "inland_depot_customs_hold",
        ref + "code=IDH-23|hold_reason=scanning|document_count=7|"
        "examination_bp=2500|hold_cents=449.00|placed_on=2027-09-06",
    )
    _move(db, capsys, "inland_depot_consignment", parent["id"], "received")
    _move(db, capsys, "inland_depot_lift", lift["id"], "lifted", "placed", "completed")
    _move(db, capsys, "inland_depot_customs_hold", hold["id"], "examined", "cleared")
    assert _get(db, capsys, "inland_depot_consignment", parent["id"])["state"] == "received"
    _reports(
        db,
        capsys,
        {
            "inland-container-depot-lift-costs": {
                "completed_inland_depot_lift_totals": {
                    "lift_cents": 72_800,
                    "lift_count": 12,
                },
                "hold_cents_by_state": {"cleared": 44_900},
            }
        },
    )
    assert _analytics(db, capsys, "inland-container-depot-health") == {
        "consignments_by_state": {"received": 1},
        "consignments_by_container_kind": {"dry": 1},
        "container_count": 36,
        "freight_cents": 1_980_000,
        "lifts_by_state": {"completed": 1},
        "completed_lift_count": 12,
        "customs_holds_by_state": {"cleared": 1},
        "customs_clearance_bp": 10_000,
        "storage_cents_by_state": {},
    }


def test_vessel_chartering_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "vessel_charter_fixture",
        "reference=VCH-905|charter_kind=time|vessel_kind=bulk|"
        "deadweight_grams=58000000000|freight_cents=67200.00|laycan_on=2027-11-08",
    )
    assert parent["id"] == "vessel_charter_fixture-000001"
    assert (parent["state"], parent["freight_cents"]) == ("negotiated", 6_720_000)
    ref = "vessel_charter_fixture=vessel_charter_fixture-000001|"
    hire = _seed(
        db,
        capsys,
        "vessel_charter_hire_statement",
        ref + "code=VHS-44|hire_day_count=30|offhire_bp=320|invoice_count=2|"
        "hire_cents=13500.00|issued_on=2027-11-09",
    )
    survey = _seed(
        db,
        capsys,
        "vessel_charter_redelivery_survey",
        ref + "code=VRS-82|hold_count=7|damage_count=2|photo_count=96|"
        "redelivery_cents=1120.00|inspected_on=2027-11-14",
    )
    _move(db, capsys, "vessel_charter_fixture", parent["id"], "fixed")
    _move(db, capsys, "vessel_charter_hire_statement", hire["id"], "issued", "paid")
    _move(
        db,
        capsys,
        "vessel_charter_redelivery_survey",
        survey["id"],
        "inspected",
        "passed",
    )
    assert _get(db, capsys, "vessel_charter_fixture", parent["id"])["state"] == "fixed"
    _reports(
        db,
        capsys,
        {
            "vessel-chartering-hire-costs": {
                "paid_vessel_charter_hire_statement_totals": {
                    "hire_cents": 1_350_000,
                    "hire_day_count": 30,
                },
                "redelivery_cents_by_state": {"passed": 112_000},
            }
        },
    )
    assert _analytics(db, capsys, "vessel-chartering-health") == {
        "fixtures_by_state": {"fixed": 1},
        "fixtures_by_charter_kind": {"time": 1},
        "deadweight_grams": 58_000_000_000,
        "freight_cents": 6_720_000,
        "hire_statements_by_state": {"paid": 1},
        "paid_hire_day_count": 30,
        "redelivery_surveys_by_state": {"passed": 1},
        "redelivery_pass_bp": 10_000,
        "offhire_cents_by_cause": {},
    }


def test_oil_spill_response_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "oil_spill_incident",
        "reference=OIL-720|oil_kind=crude|source=vessel|spill_grams=840000000|"
        "freight_cents=29500.00|reported_on=2027-08-05",
    )
    assert parent["id"] == "oil_spill_incident-000001"
    assert (parent["state"], parent["freight_cents"]) == ("reported", 2_950_000)
    ref = "oil_spill_incident=oil_spill_incident-000001|"
    skimmer = _seed(
        db,
        capsys,
        "oil_spill_skimmer_run",
        ref + "code=OSS-27|skimmer_kind=weir|recovered_grams=126000000|"
        "recovery_bp=1500|run_cents=5140.00|run_on=2027-08-06",
    )
    waste = _seed(
        db,
        capsys,
        "oil_spill_waste_disposal",
        ref + "code=OWD-64|waste_kind=oiled_sand|waste_grams=96000000|"
        "load_count=18|disposal_cents=3420.00|disposed_on=2027-08-12",
    )
    _move(db, capsys, "oil_spill_incident", parent["id"], "contained")
    _move(
        db,
        capsys,
        "oil_spill_skimmer_run",
        skimmer["id"],
        "skimming",
        "offloaded",
        "completed",
    )
    _move(
        db,
        capsys,
        "oil_spill_waste_disposal",
        waste["id"],
        "manifested",
        "transported",
        "disposed",
    )
    assert _get(db, capsys, "oil_spill_incident", parent["id"])["state"] == "contained"
    _reports(
        db,
        capsys,
        {
            "oil-spill-response-recovery-costs": {
                "completed_oil_spill_skimmer_run_totals": {
                    "recovered_grams": 126_000_000,
                    "run_cents": 514_000,
                },
                "disposal_cents_by_state": {"disposed": 342_000},
            }
        },
    )
    assert _analytics(db, capsys, "oil-spill-response-health") == {
        "incidents_by_state": {"contained": 1},
        "incidents_by_oil_kind": {"crude": 1},
        "spill_grams": 840_000_000,
        "freight_cents": 2_950_000,
        "wildlife_rescues_by_state": {},
        "wildlife_release_bp": None,
        "recovered_grams": 126_000_000,
        "disposed_waste_grams_by_kind": {"oiled_sand": 96_000_000},
        "claims_by_kind": {},
    }


def test_lng_terminal_operations_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "lng_cargo",
        "reference=LNG-880|trade_kind=term|operation=import|"
        "parcel_grams=62000000000|freight_cents=48500.00|arrival_on=2027-08-09",
    )
    assert parent["id"] == "lng_cargo-000001"
    assert (parent["state"], parent["freight_cents"]) == ("nominated", 4_850_000)
    ref = "lng_cargo=lng_cargo-000001|"
    run_row = _seed(
        db,
        capsys,
        "lng_regasification_run",
        ref + "code=LRG-19|vaporiser_kind=open_rack|sendout_grams=54000000000|"
        "vaporiser_count=6|regasification_cents=4380.00|run_on=2027-08-14",
    )
    test = _seed(
        db,
        capsys,
        "lng_gas_quality_test",
        ref + "code=LGQ-52|sample_kind=cargo|methane_bp=9240|sample_count=5|"
        "test_cents=610.00|tested_on=2027-08-10",
    )
    _move(db, capsys, "lng_cargo", parent["id"], "berthed")
    _move(
        db,
        capsys,
        "lng_regasification_run",
        run_row["id"],
        "vaporising",
        "sendout",
        "completed",
    )
    _move(db, capsys, "lng_gas_quality_test", test["id"], "analysed", "certified")
    assert _get(db, capsys, "lng_cargo", parent["id"])["state"] == "berthed"
    _reports(
        db,
        capsys,
        {
            "lng-terminal-operations-sendout-costs": {
                "completed_lng_regasification_run_totals": {
                    "sendout_grams": 54_000_000_000,
                    "regasification_cents": 438_000,
                },
                "test_cents_by_state": {"certified": 61_000},
            }
        },
    )
    assert _analytics(db, capsys, "lng-terminal-operations-health") == {
        "cargoes_by_state": {"berthed": 1},
        "cargoes_by_trade_kind": {"term": 1},
        "parcel_grams": 62_000_000_000,
        "freight_cents": 4_850_000,
        "loading_arm_inspections_by_state": {},
        "loading_arm_pass_bp": None,
        "completed_sendout_grams": 54_000_000_000,
        "dispatched_truck_grams_by_haulier": {},
        "gas_quality_tests_by_sample_kind": {"cargo": 1},
    }
