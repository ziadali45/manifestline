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
