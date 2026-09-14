"""End-to-end CLI scenarios, round 6a: wind, canal, livestock, sugar, tyres, flowers.

Each scenario seeds the guide's parent plus two children through
``cli_create_args``/``main --json`` (via the marine helpers), transitions
them to the states the chosen report and the area health command count,
then asserts the exact report and health JSON. Money is seeded in
``--set`` as dollars.decimals and asserted back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _error, _get, _move, _reports, _seed, run


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "specialist.db")


def test_offshore_wind_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "offshore_wind_campaign",
        "reference=OWC-610|turbine_model=vestas_v236|site_zone=north_sea|"
        "turbine_count=24|freight_cents=48200.00|sail_on=2027-08-03",
    )
    assert parent["id"] == "offshore_wind_campaign-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 4_820_000)
    ref = "offshore_wind_campaign=offshore_wind_campaign-000001|"
    lift = _seed(
        db,
        capsys,
        "offshore_wind_blade_lift",
        ref + "code=OWB-23|crane_kind=jackup_crane|blade_length_mm=115000|"
        "lift_weight_grams=42000000|sling_count=4|lift_cents=2860.00|"
        "lifted_on=2027-08-05",
    )
    foundation = _seed(
        db,
        capsys,
        "offshore_wind_foundation_install",
        ref + "code=OWF-48|pile_diameter_mm=8000|grout_grams=96000000|"
        "hammer_blow_count=2840|install_cents=9180.00|piled_on=2027-08-07",
    )
    _move(db, capsys, "offshore_wind_campaign", parent["id"], "mobilised")
    _move(
        db,
        capsys,
        "offshore_wind_blade_lift",
        lift["id"],
        "rigged",
        "lifted",
        "bolted",
        "inspected",
    )
    _move(
        db,
        capsys,
        "offshore_wind_foundation_install",
        foundation["id"],
        "piled",
        "grouted",
        "cured",
        "accepted",
    )
    assert _get(db, capsys, "offshore_wind_campaign", parent["id"])["state"] == "mobilised"
    _reports(
        db,
        capsys,
        {
            "offshore-wind-logistics-blade-lift-costs": {
                "inspected_offshore_wind_blade_lift_totals": {
                    "lift_cents": 286_000,
                    "sling_count": 4,
                },
                "install_cents_by_state": {"accepted": 918_000},
            }
        },
    )
    assert _analytics(db, capsys, "offshore-wind-logistics-health") == {
        "campaigns_by_state": {"mobilised": 1},
        "campaigns_by_turbine_model": {"vestas_v236": 1},
        "turbine_count": 24,
        "freight_cents": 4_820_000,
        "foundations_by_state": {"accepted": 1},
        "foundation_accept_bp": 10_000,
        "inspected_lift_weight_grams": 42_000_000,
        "nacelle_weight_grams_by_deck": {},
        "weather_windows_by_limit_kind": {},
    }


def test_offshore_wind_invalid_transition_refused(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "offshore_wind_campaign",
        "reference=OWC-610|turbine_model=vestas_v236|site_zone=north_sea|"
        "turbine_count=24|freight_cents=48200.00|sail_on=2027-08-03",
    )
    assert (
        run(db, "entity", "transition", "offshore_wind_campaign", parent["id"], "installing") == 2
    )
    assert _error(capsys) == {
        "error": "invalid_transition",
        "message": "offshore_wind_campaign cannot move booked -> installing",
    }
    _move(db, capsys, "offshore_wind_campaign", parent["id"], "mobilised")
    assert _get(db, capsys, "offshore_wind_campaign", parent["id"])["state"] == "mobilised"


def test_canal_transit_operations_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "canal_transit_booking",
        "reference=CTB-830|vessel_kind=container|canal_name=suez|hold_count=9|"
        "freight_cents=124500.00|transit_on=2027-10-04",
    )
    assert parent["id"] == "canal_transit_booking-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 12_450_000)
    ref = "canal_transit_booking=canal_transit_booking-000001|"
    pilot = _seed(
        db,
        capsys,
        "canal_transit_pilot_assignment",
        ref + "code=CTP-35|pilot_grade=senior|pilot_count=2|"
        "boarding_height_mm=6800|pilotage_cents=960.00|boarded_on=2027-10-05",
    )
    survey = _seed(
        db,
        capsys,
        "canal_transit_draft_survey",
        ref + "code=CTD-62|draft_mm=15200|sounding_count=64|"
        "survey_cents=470.00|surveyed_on=2027-10-03",
    )
    _move(db, capsys, "canal_transit_booking", parent["id"], "scheduled")
    _move(
        db,
        capsys,
        "canal_transit_pilot_assignment",
        pilot["id"],
        "assigned",
        "boarded",
        "relieved",
        "completed",
    )
    _move(
        db,
        capsys,
        "canal_transit_draft_survey",
        survey["id"],
        "sounded",
        "calculated",
        "cleared",
    )
    assert _get(db, capsys, "canal_transit_booking", parent["id"])["state"] == "scheduled"
    _reports(
        db,
        capsys,
        {
            "canal-transit-operations-pilot-costs": {
                "completed_canal_transit_pilot_assignment_totals": {
                    "pilotage_cents": 96_000,
                    "pilot_count": 2,
                },
                "survey_cents_by_state": {"cleared": 47_000},
            }
        },
    )
    assert _analytics(db, capsys, "canal-transit-operations-health") == {
        "bookings_by_state": {"scheduled": 1},
        "bookings_by_vessel_kind": {"container": 1},
        "hold_count": 9,
        "freight_cents": 12_450_000,
        "draft_surveys_by_state": {"cleared": 1},
        "draft_clearance_bp": 10_000,
        "completed_pilot_count": 2,
        "lockage_cents_by_lock": {},
        "delay_notices_by_cause_kind": {},
    }


def test_livestock_shipping_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "livestock_consignment",
        "reference=LV-730|species=cattle|route_mode=sea|head_count=840|"
        "freight_cents=48250.00|load_on=2027-09-06",
    )
    assert parent["id"] == "livestock_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 4_825_000)
    ref = "livestock_consignment=livestock_consignment-000001|"
    deck = _seed(
        db,
        capsys,
        "livestock_deck_plan",
        ref + "code=LDP-18|deck_count=6|pen_count=84|bedding_grams=12600000|"
        "fitting_cents=8940.00|fitted_on=2027-09-05",
    )
    welfare = _seed(
        db,
        capsys,
        "livestock_welfare_inspection",
        ref + "code=LWI-63|inspector_name=S. Hartley|mortality_bp=12|"
        "injury_count=3|inspection_cents=1480.00|inspected_on=2027-09-07",
    )
    _move(db, capsys, "livestock_consignment", parent["id"], "loaded")
    _move(db, capsys, "livestock_deck_plan", deck["id"], "fitted", "inspected", "loaded")
    _move(db, capsys, "livestock_welfare_inspection", welfare["id"], "inspected", "passed")
    assert _get(db, capsys, "livestock_consignment", parent["id"])["state"] == "loaded"
    _reports(
        db,
        capsys,
        {
            "livestock-shipping-deck-costs": {
                "loaded_livestock_deck_plan_totals": {
                    "fitting_cents": 894_000,
                    "pen_count": 84,
                },
                "inspection_cents_by_state": {"passed": 148_000},
            }
        },
    )
    assert _analytics(db, capsys, "livestock-shipping-health") == {
        "consignments_by_state": {"loaded": 1},
        "consignments_by_species": {"cattle": 1},
        "head_count": 840,
        "freight_cents": 4_825_000,
        "welfare_inspections_by_state": {"passed": 1},
        "welfare_pass_bp": 10_000,
        "landed_count": 0,
        "feed_reserve_grams_by_kind": {},
        "health_certificates_by_state": {},
    }


def test_sugar_bulk_trade_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "sugar_consignment",
        "reference=SG-492|grade=raw|packing=bulk|load_grams=32000000000|"
        "freight_cents=42800.00|sail_on=2027-11-03",
    )
    assert parent["id"] == "sugar_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 4_280_000)
    ref = "sugar_consignment=sugar_consignment-000001|"
    receipt = _seed(
        db,
        capsys,
        "sugar_warehouse_receipt",
        ref + "code=SWR-88|warehouse_name=South dock warehouse 2|"
        "stored_grams=18000000000|stack_count=36|bonded=true|"
        "storage_cents=5420.00|issued_on=2027-11-19",
    )
    test = _seed(
        db,
        capsys,
        "sugar_polarisation_test",
        ref + "code=SPT-64|method=polarimetry|polarisation_bp=9850|"
        "sample_count=18|test_cents=1120.00|tested_on=2027-10-30",
    )
    _move(db, capsys, "sugar_consignment", parent["id"], "loaded")
    _move(db, capsys, "sugar_warehouse_receipt", receipt["id"], "stored")
    _move(db, capsys, "sugar_polarisation_test", test["id"], "tested", "certified")
    assert _get(db, capsys, "sugar_consignment", parent["id"])["state"] == "loaded"
    _reports(
        db,
        capsys,
        {
            "sugar-bulk-trade-warehouse-costs": {
                "stored_sugar_warehouse_receipt_totals": {
                    "storage_cents": 542_000,
                    "stack_count": 36,
                },
                "test_cents_by_state": {"certified": 112_000},
            }
        },
    )
    assert _analytics(db, capsys, "sugar-bulk-trade-health") == {
        "consignments_by_state": {"loaded": 1},
        "consignments_by_grade": {"raw": 1},
        "load_grams": 32_000_000_000,
        "freight_cents": 4_280_000,
        "hold_inspections_by_state": {},
        "hold_inspection_pass_bp": None,
        "stored_grams": 18_000_000_000,
        "intake_grams_by_refinery": {},
        "polarisation_tests_by_method": {"polarimetry": 1},
    }


def test_tyre_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "tyre_consignment",
        "reference=TYR-710|tyre_class=passenger|season=all_season|"
        "pallet_count=26|freight_cents=12400.00|ship_on=2027-08-03",
    )
    assert parent["id"] == "tyre_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_240_000)
    ref = "tyre_consignment=tyre_consignment-000001|"
    inspection = _seed(
        db,
        capsys,
        "tyre_batch_inspection",
        ref + "code=TBI-41|method=shearography|sample_count=120|"
        "tread_depth_mm=8|defect_count=3|inspection_cents=920.00|"
        "inspected_on=2027-08-01",
    )
    claim = _seed(
        db,
        capsys,
        "tyre_warranty_claim",
        ref + "code=TWC-34|claim_kind=treadwear|claimed_count=12|"
        "wear_bp=6800|claim_cents=460.00|filed_on=2027-08-08",
    )
    _move(db, capsys, "tyre_consignment", parent["id"], "loaded")
    _move(db, capsys, "tyre_batch_inspection", inspection["id"], "inspected", "passed")
    _move(db, capsys, "tyre_warranty_claim", claim["id"], "assessed", "approved")
    assert _get(db, capsys, "tyre_consignment", parent["id"])["state"] == "loaded"
    _reports(
        db,
        capsys,
        {
            "tyre-logistics-inspection-costs": {
                "passed_tyre_batch_inspection_totals": {
                    "inspection_cents": 92_000,
                    "sample_count": 120,
                },
                "claim_cents_by_state": {"approved": 46_000},
            }
        },
    )
    assert _analytics(db, capsys, "tyre-logistics-health") == {
        "consignments_by_state": {"loaded": 1},
        "consignments_by_tyre_class": {"passenger": 1},
        "pallet_count": 26,
        "freight_cents": 1_240_000,
        "tyre_batch_inspection_by_state": {"passed": 1},
        "check_pass_bp": 10_000,
        "dispatched_tread_rubber_grams": 0,
        "pallet_positions_by_warehouse": {},
        "warranty_claims_by_kind": {"treadwear": 1},
    }


def test_floriculture_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "floriculture_consignment",
        "reference=FLO-830|flower_kind=rose|channel=auction|stem_count=48000|"
        "freight_cents=16400.00|ship_on=2027-10-14",
    )
    assert parent["id"] == "floriculture_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 1_640_000)
    ref = "floriculture_consignment=floriculture_consignment-000001|"
    grade = _seed(
        db,
        capsys,
        "floriculture_quality_grade",
        ref + "code=FQG-36|grade=premium|bunch_count=2400|defect_bp=210|"
        "grading_cents=580.00|graded_on=2027-10-12",
    )
    certificate = _seed(
        db,
        capsys,
        "floriculture_phytosanitary_certificate",
        ref + "code=FPC-41|pest_kind=none_found|sample_count=80|"
        "infestation_bp=0|certificate_cents=260.00|applied_on=2027-10-12",
    )
    _move(db, capsys, "floriculture_consignment", parent["id"], "cooled")
    _move(db, capsys, "floriculture_quality_grade", grade["id"], "graded", "passed")
    _move(
        db,
        capsys,
        "floriculture_phytosanitary_certificate",
        certificate["id"],
        "inspected",
        "issued",
    )
    assert _get(db, capsys, "floriculture_consignment", parent["id"])["state"] == "cooled"
    _reports(
        db,
        capsys,
        {
            "floriculture-logistics-grading-costs": {
                "passed_floriculture_quality_grade_totals": {
                    "grading_cents": 58_000,
                    "bunch_count": 2400,
                },
                "certificate_cents_by_state": {"issued": 26_000},
            }
        },
    )
    assert _analytics(db, capsys, "floriculture-logistics-health") == {
        "consignments_by_state": {"cooled": 1},
        "consignments_by_flower_kind": {"rose": 1},
        "stem_count": 48_000,
        "freight_cents": 1_640_000,
        "floriculture_quality_grade_by_state": {"passed": 1},
        "check_pass_bp": 10_000,
        "dispatched_crates": 0,
        "buckets_by_florist": {},
        "certificates_by_pest": {"none_found": 1},
    }
