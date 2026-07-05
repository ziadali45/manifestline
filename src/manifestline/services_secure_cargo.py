"""Secure Cargo services: cross-record positions."""

from __future__ import annotations


def vaccine_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one vaccine logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "vaccine_consignment", parent_id),
        ("vaccine_kind", "pack_kind", "shipper_count"),
        "vaccine_potency_assay",
        ("vaccine_batch_lot", ("shipper_count", "batch_cents"), ("released",)),
        ("vaccine_depot_receipt", "shipper_count", ("stored", "released")),
        ("vaccine_shipper_packing_order", ("shipper_count", "packed_grams"), ("despatched",)),
    )
