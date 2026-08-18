"""Exact report outcomes for the industrial commodity areas."""

import pytest

from commodity_rows import INDUSTRIAL_ROWS
from conftest import commodity_reports_case
from manifestline.engine import Engine
from manifestline.reports_data_centre_equipment_logistics import (
    data_centre_equipment_logistics_by_equipment_kind,
    data_centre_equipment_logistics_factory_lot_costs,
    data_centre_equipment_logistics_pipeline,
)
from manifestline.reports_medical_imaging_logistics import (
    medical_imaging_logistics_by_modality_kind,
    medical_imaging_logistics_factory_lot_costs,
    medical_imaging_logistics_pipeline,
)
from manifestline.reports_rail_rolling_stock_logistics import (
    rail_rolling_stock_logistics_by_vehicle_kind,
    rail_rolling_stock_logistics_pipeline,
    rail_rolling_stock_logistics_works_lot_costs,
)
from manifestline.reports_semiconductor_logistics import (
    semiconductor_logistics_by_device_kind,
    semiconductor_logistics_pipeline,
    semiconductor_logistics_wafer_lot_costs,
)
from manifestline.reports_ship_engine_logistics import (
    ship_engine_logistics_by_engine_kind,
    ship_engine_logistics_pipeline,
    ship_engine_logistics_works_lot_costs,
)
from manifestline.reports_transformer_logistics import (
    transformer_logistics_by_transformer_kind,
    transformer_logistics_factory_lot_costs,
    transformer_logistics_pipeline,
)
from manifestline.reports_wind_turbine_component_logistics import (
    wind_turbine_component_logistics_by_component_kind,
    wind_turbine_component_logistics_factory_lot_costs,
    wind_turbine_component_logistics_pipeline,
)

CASES = [
    (
        (
            semiconductor_logistics_pipeline,
            semiconductor_logistics_by_device_kind,
            semiconductor_logistics_wafer_lot_costs,
        ),
        "chip_consignment",
        "memory",
        (
            "chip_wafer_lot",
            {
                "code": "CWL-17-R1",
                "fab_name": "North wafer fab",
                "cassette_count": 840,
                "wafer_grams": 126000000,
                "wafer_cents": 412000,
                "received_on": "2030-02-11",
            },
            ("inspected", "accepted"),
        ),
        (
            "chip_probe_test",
            {
                "code": "CPT-35-R1",
                "yield_bp": 9620,
                "defect_bp": 140,
                "sample_count": 64,
                "probing_cents": 78000,
                "tested_on": "2030-02-18",
            },
        ),
        "probing_cents_by_state",
    ),
    (
        (
            wind_turbine_component_logistics_pipeline,
            wind_turbine_component_logistics_by_component_kind,
            wind_turbine_component_logistics_factory_lot_costs,
        ),
        "turbine_component_consignment",
        "nacelle",
        (
            "turbine_component_factory_lot",
            {
                "code": "TFL-17-R1",
                "plant_name": "Harbour blade plant",
                "piece_count": 36,
                "component_grams": 666000000,
                "component_cents": 964000,
                "received_on": "2030-03-10",
            },
            ("inspected", "accepted"),
        ),
        (
            "turbine_component_load_test",
            {
                "code": "TLT-35-R1",
                "strain_bp": 1840,
                "deflection_bp": 260,
                "sample_count": 18,
                "testing_cents": 132000,
                "tested_on": "2030-03-17",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            rail_rolling_stock_logistics_pipeline,
            rail_rolling_stock_logistics_by_vehicle_kind,
            rail_rolling_stock_logistics_works_lot_costs,
        ),
        "rolling_stock_consignment",
        "locomotive",
        (
            "rolling_stock_works_lot",
            {
                "code": "RWL-17-R1",
                "works_name": "North carriage works",
                "vehicle_count": 48,
                "vehicle_grams": 2016000000,
                "vehicle_cents": 738000,
                "received_on": "2030-04-15",
            },
            ("inspected", "accepted"),
        ),
        (
            "rolling_stock_brake_test",
            {
                "code": "RBT-35-R1",
                "brake_force_bp": 8760,
                "leakage_bp": 90,
                "sample_count": 48,
                "testing_cents": 96000,
                "tested_on": "2030-04-22",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            ship_engine_logistics_pipeline,
            ship_engine_logistics_by_engine_kind,
            ship_engine_logistics_works_lot_costs,
        ),
        "ship_engine_consignment",
        "two_stroke",
        (
            "ship_engine_works_lot",
            {
                "code": "SWL-17-R1",
                "works_name": "Harbour engine works",
                "engine_count": 12,
                "engine_grams": 3360000000,
                "engine_cents": 1125000,
                "received_on": "2030-05-12",
            },
            ("inspected", "accepted"),
        ),
        (
            "ship_engine_test_bed_run",
            {
                "code": "STB-35-R1",
                "load_bp": 9100,
                "vibration_bp": 180,
                "sample_count": 12,
                "testing_cents": 148000,
                "tested_on": "2030-05-19",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            transformer_logistics_pipeline,
            transformer_logistics_by_transformer_kind,
            transformer_logistics_factory_lot_costs,
        ),
        "power_transformer_consignment",
        "distribution",
        (
            "power_transformer_factory_lot",
            {
                "code": "PFL-17-R1",
                "factory_name": "Grid transformer factory",
                "unit_count": 18,
                "unit_grams": 1620000000,
                "unit_cents": 856000,
                "received_on": "2030-06-09",
            },
            ("inspected", "accepted"),
        ),
        (
            "power_transformer_dielectric_test",
            {
                "code": "PDT-35-R1",
                "withstand_bp": 9850,
                "partial_discharge_bp": 35,
                "sample_count": 18,
                "testing_cents": 118000,
                "tested_on": "2030-06-16",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            data_centre_equipment_logistics_pipeline,
            data_centre_equipment_logistics_by_equipment_kind,
            data_centre_equipment_logistics_factory_lot_costs,
        ),
        "data_centre_consignment",
        "ups",
        (
            "data_centre_factory_lot",
            {
                "code": "DFL-17-R1",
                "factory_name": "Rack integration factory",
                "rack_count": 260,
                "equipment_grams": 299000000,
                "equipment_cents": 684000,
                "received_on": "2030-07-14",
            },
            ("inspected", "accepted"),
        ),
        (
            "data_centre_burn_in_test",
            {
                "code": "DBT-35-R1",
                "load_bp": 9400,
                "error_bp": 22,
                "sample_count": 260,
                "testing_cents": 88000,
                "tested_on": "2030-07-21",
            },
        ),
        "testing_cents_by_state",
    ),
    (
        (
            medical_imaging_logistics_pipeline,
            medical_imaging_logistics_by_modality_kind,
            medical_imaging_logistics_factory_lot_costs,
        ),
        "medical_imaging_consignment",
        "ct",
        (
            "medical_imaging_factory_lot",
            {
                "code": "MFL-17-R1",
                "factory_name": "Imaging systems factory",
                "scanner_count": 14,
                "scanner_grams": 95200000,
                "scanner_cents": 792000,
                "received_on": "2030-08-18",
            },
            ("inspected", "accepted"),
        ),
        (
            "medical_imaging_phantom_test",
            {
                "code": "MPT-35-R1",
                "uniformity_bp": 9720,
                "artefact_bp": 48,
                "sample_count": 14,
                "testing_cents": 104000,
                "tested_on": "2030-08-25",
            },
        ),
        "testing_cents_by_state",
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_reports_exact(engine: Engine, seed, case) -> None:
    commodity_reports_case(engine, seed, INDUSTRIAL_ROWS, case)
