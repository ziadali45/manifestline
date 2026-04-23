"""Industrial services: cross-record positions."""

from __future__ import annotations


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
