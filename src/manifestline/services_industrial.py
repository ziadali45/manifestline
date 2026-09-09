"""Industrial services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def chip_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one semiconductor logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "chip_consignment", parent_id),
        ("device_kind", "pack_kind", "cassette_count"),
        "chip_probe_test",
        ("chip_wafer_lot", ("cassette_count", "wafer_cents"), ("accepted",)),
        ("chip_dry_store_receipt", "cassette_count", ("stored", "released")),
        ("chip_moisture_packing_order", ("cassette_count", "packed_grams"), ("despatched",)),
    )


def turbine_component_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one wind turbine component logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "turbine_component_consignment", parent_id),
        ("component_kind", "transport_kind", "piece_count"),
        "turbine_component_load_test",
        ("turbine_component_factory_lot", ("piece_count", "component_cents"), ("accepted",)),
        ("turbine_component_port_receipt", "piece_count", ("stored", "released")),
        ("turbine_component_securing_order", ("piece_count", "secured_grams"), ("despatched",)),
    )


def rolling_stock_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one rail rolling stock logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "rolling_stock_consignment", parent_id),
        ("vehicle_kind", "move_kind", "vehicle_count"),
        "rolling_stock_brake_test",
        ("rolling_stock_works_lot", ("vehicle_count", "vehicle_cents"), ("accepted",)),
        ("rolling_stock_depot_receipt", "vehicle_count", ("stored", "released")),
        ("rolling_stock_coupling_order", ("vehicle_count", "coupled_grams"), ("despatched",)),
    )


def ship_engine_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ship engine logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "ship_engine_consignment", parent_id),
        ("engine_kind", "pack_kind", "engine_count"),
        "ship_engine_test_bed_run",
        ("ship_engine_works_lot", ("engine_count", "engine_cents"), ("accepted",)),
        ("ship_engine_quay_receipt", "engine_count", ("stored", "released")),
        ("ship_engine_crating_order", ("engine_count", "crated_grams"), ("despatched",)),
    )


def power_transformer_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one transformer logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "power_transformer_consignment", parent_id),
        ("transformer_kind", "move_kind", "unit_count"),
        "power_transformer_dielectric_test",
        ("power_transformer_factory_lot", ("unit_count", "unit_cents"), ("accepted",)),
        ("power_transformer_substation_receipt", "unit_count", ("stored", "released")),
        ("power_transformer_bracing_order", ("unit_count", "braced_grams"), ("despatched",)),
    )


def data_centre_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one data centre equipment logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "data_centre_consignment", parent_id),
        ("equipment_kind", "pack_kind", "rack_count"),
        "data_centre_burn_in_test",
        ("data_centre_factory_lot", ("rack_count", "equipment_cents"), ("accepted",)),
        ("data_centre_white_space_receipt", "rack_count", ("stored", "released")),
        ("data_centre_shock_packing_order", ("rack_count", "packed_grams"), ("despatched",)),
    )


def medical_imaging_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one medical imaging logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "medical_imaging_consignment", parent_id),
        ("modality_kind", "pack_kind", "scanner_count"),
        "medical_imaging_phantom_test",
        ("medical_imaging_factory_lot", ("scanner_count", "scanner_cents"), ("accepted",)),
        ("medical_imaging_hospital_receipt", "scanner_count", ("stored", "released")),
        ("medical_imaging_crating_order", ("scanner_count", "crated_grams"), ("despatched",)),
    )
