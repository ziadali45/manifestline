"""Industrial analytics: area health analytics."""

from __future__ import annotations

from manifestline.analytics_common import health_functions

_SPECS = {
    "semiconductor_logistics_health": (
        "chip_consignment",
        "device_kind",
        "cassette_count",
        "chip_probe_test",
        ("chip_wafer_lot", "wafer_grams", "accepted", "fab_name"),
        ("chip_export_licence", "licence_kind"),
        "consignments",
    ),
    "wind_turbine_component_logistics_health": (
        "turbine_component_consignment",
        "component_kind",
        "piece_count",
        "turbine_component_load_test",
        ("turbine_component_factory_lot", "component_grams", "accepted", "plant_name"),
        ("turbine_component_route_permit", "permit_kind"),
        "consignments",
    ),
    "rail_rolling_stock_logistics_health": (
        "rolling_stock_consignment",
        "vehicle_kind",
        "vehicle_count",
        "rolling_stock_brake_test",
        ("rolling_stock_works_lot", "vehicle_grams", "accepted", "works_name"),
        ("rolling_stock_gauge_clearance", "gauge_kind"),
        "consignments",
    ),
    "ship_engine_logistics_health": (
        "ship_engine_consignment",
        "engine_kind",
        "engine_count",
        "ship_engine_test_bed_run",
        ("ship_engine_works_lot", "engine_grams", "accepted", "works_name"),
        ("ship_engine_class_certificate", "certificate_kind"),
        "consignments",
    ),
    "transformer_logistics_health": (
        "power_transformer_consignment",
        "transformer_kind",
        "unit_count",
        "power_transformer_dielectric_test",
        ("power_transformer_factory_lot", "unit_grams", "accepted", "factory_name"),
        ("power_transformer_route_survey", "survey_kind"),
        "consignments",
    ),
    "data_centre_equipment_logistics_health": (
        "data_centre_consignment",
        "equipment_kind",
        "rack_count",
        "data_centre_burn_in_test",
        ("data_centre_factory_lot", "equipment_grams", "accepted", "factory_name"),
        ("data_centre_site_access_permit", "permit_kind"),
        "consignments",
    ),
    "medical_imaging_logistics_health": (
        "medical_imaging_consignment",
        "modality_kind",
        "scanner_count",
        "medical_imaging_phantom_test",
        ("medical_imaging_factory_lot", "scanner_grams", "accepted", "factory_name"),
        ("medical_imaging_radiation_licence", "licence_kind"),
        "consignments",
    ),
}

globals().update(health_functions(_SPECS, module=__name__))
