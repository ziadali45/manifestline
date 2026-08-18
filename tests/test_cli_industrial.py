"""End-to-end CLI scenarios: semiconductor, wind turbine component,
rail rolling stock, ship engine, transformer, data centre equipment
and medical imaging logistics.

Seeded through the marine helpers; exact report and health JSON asserted,
with money seeded as dollars.decimals and read back in integer cents.
"""

from pathlib import Path

import pytest

from cli_marine_helpers import Capsys, _analytics, _get, _move, _reports, _seed


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "industrial.db")


def test_semiconductor_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "chip_consignment",
        "reference=CHP-814|device_kind=logic|pack_kind=cassette|"
        "cassette_count=840|freight_cents=21840.00|ship_on=2030-03-14",
    )
    assert parent["id"] == "chip_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 2_184_000)
    ref = "chip_consignment=chip_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "chip_wafer_lot",
        ref + "code=CWL-32|fab_name=North wafer fab|cassette_count=840|"
        "wafer_grams=126000000|wafer_cents=4120.00|received_on=2030-02-11",
    )
    test = _seed(
        db,
        capsys,
        "chip_probe_test",
        ref + "code=CPT-47|yield_bp=96.20|defect_bp=1.40|sample_count=64|"
        "probing_cents=780.00|tested_on=2030-02-18",
    )
    _move(db, capsys, "chip_consignment", parent["id"], "packed")
    _move(db, capsys, "chip_wafer_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "chip_probe_test", test["id"], "probing", "passed")
    assert _get(db, capsys, "chip_consignment", parent["id"])["state"] == "packed"
    _reports(
        db,
        capsys,
        {
            "semiconductor-logistics-wafer-lot-costs": {
                "accepted_chip_wafer_lot_totals": {
                    "wafer_cents": 412_000,
                    "cassette_count": 840,
                },
                "probing_cents_by_state": {"passed": 78_000},
            }
        },
    )
    assert _analytics(db, capsys, "semiconductor-logistics-health") == {
        "consignments_by_state": {"packed": 1},
        "consignments_by_device_kind": {"logic": 1},
        "cassette_count": 840,
        "freight_cents": 2_184_000,
        "chip_probe_test_by_state": {"passed": 1},
        "chip_probe_test_pass_bp": 10_000,
        "accepted_wafer_grams": 126_000_000,
        "accepted_wafer_grams_by_fab_name": {"North wafer fab": 126_000_000},
        "chip_export_licence_by_licence_kind": {},
    }


def test_wind_turbine_component_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "turbine_component_consignment",
        "reference=WTB-814|component_kind=blade|transport_kind=blade_trailer|"
        "piece_count=36|freight_cents=48600.00|ship_on=2030-04-09",
    )
    assert parent["id"] == "turbine_component_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 4_860_000)
    ref = "turbine_component_consignment=turbine_component_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "turbine_component_factory_lot",
        ref + "code=TFL-32|plant_name=Harbour blade plant|piece_count=36|"
        "component_grams=666000000|component_cents=9640.00|received_on=2030-03-10",
    )
    test = _seed(
        db,
        capsys,
        "turbine_component_load_test",
        ref + "code=TLT-47|strain_bp=18.40|deflection_bp=2.60|sample_count=18|"
        "testing_cents=1320.00|tested_on=2030-03-17",
    )
    _move(db, capsys, "turbine_component_consignment", parent["id"], "marshalled")
    _move(db, capsys, "turbine_component_factory_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "turbine_component_load_test", test["id"], "loading", "passed")
    assert _get(db, capsys, "turbine_component_consignment", parent["id"])["state"] == "marshalled"
    _reports(
        db,
        capsys,
        {
            "wind-turbine-component-logistics-factory-lot-costs": {
                "accepted_turbine_component_factory_lot_totals": {
                    "component_cents": 964_000,
                    "piece_count": 36,
                },
                "testing_cents_by_state": {"passed": 132_000},
            }
        },
    )
    assert _analytics(db, capsys, "wind-turbine-component-logistics-health") == {
        "consignments_by_state": {"marshalled": 1},
        "consignments_by_component_kind": {"blade": 1},
        "piece_count": 36,
        "freight_cents": 4_860_000,
        "turbine_component_load_test_by_state": {"passed": 1},
        "turbine_component_load_test_pass_bp": 10_000,
        "accepted_component_grams": 666_000_000,
        "accepted_component_grams_by_plant_name": {"Harbour blade plant": 666_000_000},
        "turbine_component_route_permit_by_permit_kind": {},
    }


def test_rail_rolling_stock_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "rolling_stock_consignment",
        "reference=RRS-814|vehicle_kind=passenger_coach|move_kind=own_wheels|"
        "vehicle_count=48|freight_cents=39240.00|ship_on=2030-05-16",
    )
    assert parent["id"] == "rolling_stock_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("ordered", 3_924_000)
    ref = "rolling_stock_consignment=rolling_stock_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "rolling_stock_works_lot",
        ref + "code=RWL-32|works_name=North carriage works|vehicle_count=48|"
        "vehicle_grams=2016000000|vehicle_cents=7380.00|received_on=2030-04-15",
    )
    test = _seed(
        db,
        capsys,
        "rolling_stock_brake_test",
        ref + "code=RBT-47|brake_force_bp=87.60|leakage_bp=0.90|sample_count=48|"
        "testing_cents=960.00|tested_on=2030-04-22",
    )
    _move(db, capsys, "rolling_stock_consignment", parent["id"], "formed")
    _move(db, capsys, "rolling_stock_works_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "rolling_stock_brake_test", test["id"], "pressurised", "passed")
    assert _get(db, capsys, "rolling_stock_consignment", parent["id"])["state"] == "formed"
    _reports(
        db,
        capsys,
        {
            "rail-rolling-stock-logistics-works-lot-costs": {
                "accepted_rolling_stock_works_lot_totals": {
                    "vehicle_cents": 738_000,
                    "vehicle_count": 48,
                },
                "testing_cents_by_state": {"passed": 96_000},
            }
        },
    )
    assert _analytics(db, capsys, "rail-rolling-stock-logistics-health") == {
        "consignments_by_state": {"formed": 1},
        "consignments_by_vehicle_kind": {"passenger_coach": 1},
        "vehicle_count": 48,
        "freight_cents": 3_924_000,
        "rolling_stock_brake_test_by_state": {"passed": 1},
        "rolling_stock_brake_test_pass_bp": 10_000,
        "accepted_vehicle_grams": 2_016_000_000,
        "accepted_vehicle_grams_by_works_name": {"North carriage works": 2_016_000_000},
        "rolling_stock_gauge_clearance_by_gauge_kind": {},
    }


def test_ship_engine_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "ship_engine_consignment",
        "reference=SEN-814|engine_kind=dual_fuel|pack_kind=skid_mounted|"
        "engine_count=12|freight_cents=56400.00|ship_on=2030-06-11",
    )
    assert parent["id"] == "ship_engine_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 5_640_000)
    ref = "ship_engine_consignment=ship_engine_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "ship_engine_works_lot",
        ref + "code=SWL-32|works_name=Harbour engine works|engine_count=12|"
        "engine_grams=3360000000|engine_cents=11250.00|received_on=2030-05-12",
    )
    test = _seed(
        db,
        capsys,
        "ship_engine_test_bed_run",
        ref + "code=STB-47|load_bp=91.00|vibration_bp=1.80|sample_count=12|"
        "testing_cents=1480.00|tested_on=2030-05-19",
    )
    _move(db, capsys, "ship_engine_consignment", parent["id"], "crated")
    _move(db, capsys, "ship_engine_works_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "ship_engine_test_bed_run", test["id"], "running", "passed")
    assert _get(db, capsys, "ship_engine_consignment", parent["id"])["state"] == "crated"
    _reports(
        db,
        capsys,
        {
            "ship-engine-logistics-works-lot-costs": {
                "accepted_ship_engine_works_lot_totals": {
                    "engine_cents": 1_125_000,
                    "engine_count": 12,
                },
                "testing_cents_by_state": {"passed": 148_000},
            }
        },
    )
    assert _analytics(db, capsys, "ship-engine-logistics-health") == {
        "consignments_by_state": {"crated": 1},
        "consignments_by_engine_kind": {"dual_fuel": 1},
        "engine_count": 12,
        "freight_cents": 5_640_000,
        "ship_engine_test_bed_run_by_state": {"passed": 1},
        "ship_engine_test_bed_run_pass_bp": 10_000,
        "accepted_engine_grams": 3_360_000_000,
        "accepted_engine_grams_by_works_name": {"Harbour engine works": 3_360_000_000},
        "ship_engine_class_certificate_by_certificate_kind": {},
    }


def test_transformer_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "power_transformer_consignment",
        "reference=PTR-814|transformer_kind=step_up|move_kind=spmt|"
        "unit_count=18|freight_cents=42840.00|ship_on=2030-07-08",
    )
    assert parent["id"] == "power_transformer_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 4_284_000)
    ref = "power_transformer_consignment=power_transformer_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "power_transformer_factory_lot",
        ref + "code=PFL-32|factory_name=Grid transformer factory|unit_count=18|"
        "unit_grams=1620000000|unit_cents=8560.00|received_on=2030-06-09",
    )
    test = _seed(
        db,
        capsys,
        "power_transformer_dielectric_test",
        ref + "code=PDT-47|withstand_bp=98.50|partial_discharge_bp=0.35|sample_count=18|"
        "testing_cents=1180.00|tested_on=2030-06-16",
    )
    _move(db, capsys, "power_transformer_consignment", parent["id"], "preserved")
    _move(db, capsys, "power_transformer_factory_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "power_transformer_dielectric_test", test["id"], "energised", "passed")
    assert _get(db, capsys, "power_transformer_consignment", parent["id"])["state"] == "preserved"
    _reports(
        db,
        capsys,
        {
            "transformer-logistics-factory-lot-costs": {
                "accepted_power_transformer_factory_lot_totals": {
                    "unit_cents": 856_000,
                    "unit_count": 18,
                },
                "testing_cents_by_state": {"passed": 118_000},
            }
        },
    )
    assert _analytics(db, capsys, "transformer-logistics-health") == {
        "consignments_by_state": {"preserved": 1},
        "consignments_by_transformer_kind": {"step_up": 1},
        "unit_count": 18,
        "freight_cents": 4_284_000,
        "power_transformer_dielectric_test_by_state": {"passed": 1},
        "power_transformer_dielectric_test_pass_bp": 10_000,
        "accepted_unit_grams": 1_620_000_000,
        "accepted_unit_grams_by_factory_name": {"Grid transformer factory": 1_620_000_000},
        "power_transformer_route_survey_by_survey_kind": {},
    }


def test_data_centre_equipment_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "data_centre_consignment",
        "reference=DCE-814|equipment_kind=server_rack|pack_kind=shock_mounted|"
        "rack_count=260|freight_cents=29120.00|ship_on=2030-08-19",
    )
    assert parent["id"] == "data_centre_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("contracted", 2_912_000)
    ref = "data_centre_consignment=data_centre_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "data_centre_factory_lot",
        ref + "code=DFL-32|factory_name=Rack integration factory|rack_count=260|"
        "equipment_grams=299000000|equipment_cents=6840.00|received_on=2030-07-14",
    )
    test = _seed(
        db,
        capsys,
        "data_centre_burn_in_test",
        ref + "code=DBT-47|load_bp=94.00|error_bp=0.22|sample_count=260|"
        "testing_cents=880.00|tested_on=2030-07-21",
    )
    _move(db, capsys, "data_centre_consignment", parent["id"], "integrated")
    _move(db, capsys, "data_centre_factory_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "data_centre_burn_in_test", test["id"], "running", "passed")
    assert _get(db, capsys, "data_centre_consignment", parent["id"])["state"] == "integrated"
    _reports(
        db,
        capsys,
        {
            "data-centre-equipment-logistics-factory-lot-costs": {
                "accepted_data_centre_factory_lot_totals": {
                    "equipment_cents": 684_000,
                    "rack_count": 260,
                },
                "testing_cents_by_state": {"passed": 88_000},
            }
        },
    )
    assert _analytics(db, capsys, "data-centre-equipment-logistics-health") == {
        "consignments_by_state": {"integrated": 1},
        "consignments_by_equipment_kind": {"server_rack": 1},
        "rack_count": 260,
        "freight_cents": 2_912_000,
        "data_centre_burn_in_test_by_state": {"passed": 1},
        "data_centre_burn_in_test_pass_bp": 10_000,
        "accepted_equipment_grams": 299_000_000,
        "accepted_equipment_grams_by_factory_name": {"Rack integration factory": 299_000_000},
        "data_centre_site_access_permit_by_permit_kind": {},
    }


def test_medical_imaging_logistics_cli(db: str, capsys: Capsys) -> None:
    parent = _seed(
        db,
        capsys,
        "medical_imaging_consignment",
        "reference=MED-814|modality_kind=mri|pack_kind=air_ride|"
        "scanner_count=14|freight_cents=33880.00|ship_on=2030-09-23",
    )
    assert parent["id"] == "medical_imaging_consignment-000001"
    assert (parent["state"], parent["freight_cents"]) == ("booked", 3_388_000)
    ref = "medical_imaging_consignment=medical_imaging_consignment-000001|"
    lot = _seed(
        db,
        capsys,
        "medical_imaging_factory_lot",
        ref + "code=MFL-32|factory_name=Imaging systems factory|scanner_count=14|"
        "scanner_grams=95200000|scanner_cents=7920.00|received_on=2030-08-18",
    )
    test = _seed(
        db,
        capsys,
        "medical_imaging_phantom_test",
        ref + "code=MPT-47|uniformity_bp=97.20|artefact_bp=0.48|sample_count=14|"
        "testing_cents=1040.00|tested_on=2030-08-25",
    )
    _move(db, capsys, "medical_imaging_consignment", parent["id"], "shielded")
    _move(db, capsys, "medical_imaging_factory_lot", lot["id"], "inspected", "accepted")
    _move(db, capsys, "medical_imaging_phantom_test", test["id"], "scanning", "passed")
    assert _get(db, capsys, "medical_imaging_consignment", parent["id"])["state"] == "shielded"
    _reports(
        db,
        capsys,
        {
            "medical-imaging-logistics-factory-lot-costs": {
                "accepted_medical_imaging_factory_lot_totals": {
                    "scanner_cents": 792_000,
                    "scanner_count": 14,
                },
                "testing_cents_by_state": {"passed": 104_000},
            }
        },
    )
    assert _analytics(db, capsys, "medical-imaging-logistics-health") == {
        "consignments_by_state": {"shielded": 1},
        "consignments_by_modality_kind": {"mri": 1},
        "scanner_count": 14,
        "freight_cents": 3_388_000,
        "medical_imaging_phantom_test_by_state": {"passed": 1},
        "medical_imaging_phantom_test_pass_bp": 10_000,
        "accepted_scanner_grams": 95_200_000,
        "accepted_scanner_grams_by_factory_name": {"Imaging systems factory": 95_200_000},
        "medical_imaging_radiation_licence_by_licence_kind": {},
    }
