"""Exact health analytics for the industrial commodity areas."""

import pytest

from commodity_rows import INDUSTRIAL_ROWS
from conftest import assayed_health_case
from manifestline import analytics_industrial as ana
from manifestline.engine import Engine

CASES = [
    (
        ana.semiconductor_logistics_health,
        "chip_consignment",
        "memory",
        "chip_probe_test",
        ("chip_wafer_lot", "accepted", "wafer_grams", 126000000, "fab_name", "North wafer fab"),
        ("chip_export_licence", "CEL-53-H1", "licence_kind", "dual_use"),
    ),
    (
        ana.wind_turbine_component_logistics_health,
        "turbine_component_consignment",
        "nacelle",
        "turbine_component_load_test",
        (
            "turbine_component_factory_lot",
            "accepted",
            "component_grams",
            666000000,
            "plant_name",
            "Harbour blade plant",
        ),
        ("turbine_component_route_permit", "TRP-53-H1", "permit_kind", "oversize"),
    ),
    (
        ana.rail_rolling_stock_logistics_health,
        "rolling_stock_consignment",
        "locomotive",
        "rolling_stock_brake_test",
        (
            "rolling_stock_works_lot",
            "accepted",
            "vehicle_grams",
            2016000000,
            "works_name",
            "North carriage works",
        ),
        ("rolling_stock_gauge_clearance", "RGC-53-H1", "gauge_kind", "standard"),
    ),
    (
        ana.ship_engine_logistics_health,
        "ship_engine_consignment",
        "two_stroke",
        "ship_engine_test_bed_run",
        (
            "ship_engine_works_lot",
            "accepted",
            "engine_grams",
            3360000000,
            "works_name",
            "Harbour engine works",
        ),
        ("ship_engine_class_certificate", "SCC-53-H1", "certificate_kind", "type_approval"),
    ),
    (
        ana.transformer_logistics_health,
        "power_transformer_consignment",
        "distribution",
        "power_transformer_dielectric_test",
        (
            "power_transformer_factory_lot",
            "accepted",
            "unit_grams",
            1620000000,
            "factory_name",
            "Grid transformer factory",
        ),
        ("power_transformer_route_survey", "PRS-53-H1", "survey_kind", "bridge"),
    ),
    (
        ana.data_centre_equipment_logistics_health,
        "data_centre_consignment",
        "ups",
        "data_centre_burn_in_test",
        (
            "data_centre_factory_lot",
            "accepted",
            "equipment_grams",
            299000000,
            "factory_name",
            "Rack integration factory",
        ),
        ("data_centre_site_access_permit", "DSP-53-H1", "permit_kind", "loading_dock"),
    ),
    (
        ana.medical_imaging_logistics_health,
        "medical_imaging_consignment",
        "ct",
        "medical_imaging_phantom_test",
        (
            "medical_imaging_factory_lot",
            "accepted",
            "scanner_grams",
            95200000,
            "factory_name",
            "Imaging systems factory",
        ),
        ("medical_imaging_radiation_licence", "MRL-53-H1", "licence_kind", "import"),
    ),
]


@pytest.mark.parametrize("case", CASES, ids=[case[1] for case in CASES])
def test_health_exact(engine: Engine, seed, pair, walker, case) -> None:
    assayed_health_case(engine, seed, pair, walker, INDUSTRIAL_ROWS, case)
