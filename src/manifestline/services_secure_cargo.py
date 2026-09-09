"""Secure Cargo services: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position, position_head
from manifestline.services_common import bound as _bound
from manifestline.validation import ratio_bp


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


def blood_product_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one blood product logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "blood_product_consignment", parent_id),
        ("component_kind", "pack_kind", "cooler_count"),
        "blood_product_compatibility_assay",
        ("blood_product_donation_lot", ("cooler_count", "collection_cents"), ("cleared",)),
        ("blood_product_blood_bank_receipt", "cooler_count", ("stored", "released")),
        ("blood_product_cooler_packing_order", ("cooler_count", "packed_grams"), ("despatched",)),
    )


def organ_transport_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one organ transport logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "organ_transport_consignment", parent_id),
        ("organ_kind", "pack_kind", "case_count"),
        "organ_transport_viability_assay",
        ("organ_transport_donor_referral_lot", ("case_count", "referral_cents"), ("accepted",)),
        ("organ_transport_theatre_receipt", "case_count", ("stored", "released")),
        ("organ_transport_case_packing_order", ("case_count", "packed_grams"), ("despatched",)),
    )


def currency_shipment_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one currency shipment logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "currency_shipment_consignment", parent_id),
        ("currency_kind", "pack_kind", "cassette_count"),
        "currency_shipment_authenticity_assay",
        ("currency_shipment_vault_lot", ("cassette_count", "counting_cents"), ("verified",)),
        ("currency_shipment_vault_receipt", "cassette_count", ("stored", "released")),
        (
            "currency_shipment_cassette_packing_order",
            ("cassette_count", "packed_grams"),
            ("despatched",),
        ),
    )


def bullion_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one bullion logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "bullion_consignment", parent_id),
        ("metal_kind", "pack_kind", "crate_count"),
        "bullion_fineness_assay",
        ("bullion_refinery_lot", ("crate_count", "refining_cents"), ("accepted",)),
        ("bullion_vault_receipt", "crate_count", ("stored", "released")),
        ("bullion_crate_packing_order", ("crate_count", "packed_grams"), ("despatched",)),
    )


def gemstone_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one gemstone logistics consignment."""
    return assayed_position(
        _bound(engine, actor, "gemstone_consignment", parent_id),
        ("stone_kind", "pack_kind", "parcel_count"),
        "gemstone_grading_assay",
        ("gemstone_mine_lot", ("parcel_count", "sorting_cents"), ("accepted",)),
        ("gemstone_gem_vault_receipt", "parcel_count", ("stored", "released")),
        ("gemstone_parcel_packing_order", ("parcel_count", "packed_grams"), ("despatched",)),
    )


def watch_jewellery_consignment_position(
    engine: Engine, actor: str, parent_id: str
) -> dict[str, Any]:
    """Cross-record position for one watch and jewellery logistics consignment."""
    q = _bound(engine, actor, "watch_jewellery_consignment", parent_id)
    test = q.states("watch_jewellery_authenticity_assay")
    lot = q.totals("watch_jewellery_atelier_lot", ("box_count", "inspection_cents"), ("accepted",))
    warehouse = q.totals("watch_jewellery_boutique_receipt", ("box_count",), ("stored", "released"))
    packed = q.totals(
        "watch_jewellery_box_packing_order",
        ("box_count", "packed_grams"),
        ("despatched",),
    )
    decided = test.get("passed", 0) + test.get("failed", 0)
    return position_head(q, "piece_kind", "pack_kind", "box_count") | {
        "accepted_boxes": lot["box_count"],
        "accepted_lot_cents": lot["inspection_cents"],
        "despatched_boxes": packed["box_count"],
        "despatched_packed_grams": packed["packed_grams"],
        "despatched_boxes_bp": ratio_bp(packed["box_count"], int(q.row["box_count"] or 0)),
        "stored_boxes": warehouse["box_count"],
        "test_pass_bp": ratio_bp(test.get("passed", 0), decided),
        "failed_tests": test.get("failed", 0),
    }
