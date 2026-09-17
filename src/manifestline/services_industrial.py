"""Industrial services: cross-record positions."""

from __future__ import annotations

from manifestline.services_common import position_functions

_SPECS = {
    "chip_consignment_position": (
        "chip_consignment",
        ("device_kind", "pack_kind", "cassette_count"),
        "chip_probe_test",
        ("chip_wafer_lot", ("cassette_count", "wafer_cents"), ("accepted",)),
        ("chip_dry_store_receipt", "cassette_count", ("stored", "released")),
        ("chip_moisture_packing_order", ("cassette_count", "packed_grams"), ("despatched",)),
    ),
    "turbine_component_consignment_position": (
        "turbine_component_consignment",
        ("component_kind", "transport_kind", "piece_count"),
        "turbine_component_load_test",
        ("turbine_component_factory_lot", ("piece_count", "component_cents"), ("accepted",)),
        ("turbine_component_port_receipt", "piece_count", ("stored", "released")),
        ("turbine_component_securing_order", ("piece_count", "secured_grams"), ("despatched",)),
    ),
    "rolling_stock_consignment_position": (
        "rolling_stock_consignment",
        ("vehicle_kind", "move_kind", "vehicle_count"),
        "rolling_stock_brake_test",
        ("rolling_stock_works_lot", ("vehicle_count", "vehicle_cents"), ("accepted",)),
        ("rolling_stock_depot_receipt", "vehicle_count", ("stored", "released")),
        ("rolling_stock_coupling_order", ("vehicle_count", "coupled_grams"), ("despatched",)),
    ),
    "ship_engine_consignment_position": (
        "ship_engine_consignment",
        ("engine_kind", "pack_kind", "engine_count"),
        "ship_engine_test_bed_run",
        ("ship_engine_works_lot", ("engine_count", "engine_cents"), ("accepted",)),
        ("ship_engine_quay_receipt", "engine_count", ("stored", "released")),
        ("ship_engine_crating_order", ("engine_count", "crated_grams"), ("despatched",)),
    ),
    "power_transformer_consignment_position": (
        "power_transformer_consignment",
        ("transformer_kind", "move_kind", "unit_count"),
        "power_transformer_dielectric_test",
        ("power_transformer_factory_lot", ("unit_count", "unit_cents"), ("accepted",)),
        ("power_transformer_substation_receipt", "unit_count", ("stored", "released")),
        ("power_transformer_bracing_order", ("unit_count", "braced_grams"), ("despatched",)),
    ),
    "data_centre_consignment_position": (
        "data_centre_consignment",
        ("equipment_kind", "pack_kind", "rack_count"),
        "data_centre_burn_in_test",
        ("data_centre_factory_lot", ("rack_count", "equipment_cents"), ("accepted",)),
        ("data_centre_white_space_receipt", "rack_count", ("stored", "released")),
        ("data_centre_shock_packing_order", ("rack_count", "packed_grams"), ("despatched",)),
    ),
    "medical_imaging_consignment_position": (
        "medical_imaging_consignment",
        ("modality_kind", "pack_kind", "scanner_count"),
        "medical_imaging_phantom_test",
        ("medical_imaging_factory_lot", ("scanner_count", "scanner_cents"), ("accepted",)),
        ("medical_imaging_hospital_receipt", "scanner_count", ("stored", "released")),
        ("medical_imaging_crating_order", ("scanner_count", "crated_grams"), ("despatched",)),
    ),
}

globals().update(position_functions(_SPECS))
