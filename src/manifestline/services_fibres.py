"""Services Fibres: cross-record positions."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.services_common import assayed_position
from manifestline.services_common import bound as _bound


def tea_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one tea export consignment."""
    return assayed_position(
        _bound(engine, actor, "tea_consignment", parent_id),
        ("leaf_kind", "pack_kind", "chest_count"),
        "tea_tasting_assay",
        ("tea_garden_lot", ("chest_count", "leaf_cents"), ("accepted",)),
        ("tea_warehouse_receipt", "chest_count", ("stored", "released")),
        ("tea_chest_packing_order", ("chest_count", "packed_leaf_grams"), ("despatched",)),
        (
            "accepted_chests",
            "accepted_lot_cents",
            "despatched_chests",
            "despatched_packed_leaf_grams",
            "despatched_chests_bp",
            "stored_chests",
        ),
    )


def sesame_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sesame seed consignment."""
    return assayed_position(
        _bound(engine, actor, "sesame_consignment", parent_id),
        ("seed_kind", "grade_kind", "bag_count"),
        "sesame_purity_assay",
        ("sesame_harvest_lot", ("bag_count", "seed_cents"), ("accepted",)),
        ("sesame_warehouse_receipt", "bag_count", ("stored", "released")),
        ("sesame_bagging_order", ("bag_count", "bagged_grams"), ("despatched",)),
        (
            "accepted_bags",
            "accepted_lot_cents",
            "despatched_bags",
            "despatched_bagged_grams",
            "despatched_bags_bp",
            "stored_bags",
        ),
    )


def flax_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one flax fibre consignment."""
    return assayed_position(
        _bound(engine, actor, "flax_consignment", parent_id),
        ("retting_kind", "output_kind", "bale_count"),
        "flax_fineness_assay",
        ("flax_straw_lot", ("bale_count", "straw_cents"), ("scotched",)),
        ("flax_warehouse_receipt", "bale_count", ("stored", "released")),
        ("flax_bale_pressing_order", ("bale_count", "pressed_flax_grams"), ("despatched",)),
        (
            "scotched_bales",
            "scotched_lot_cents",
            "despatched_bales",
            "despatched_pressed_flax_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )


def hemp_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one hemp fibre consignment."""
    return assayed_position(
        _bound(engine, actor, "hemp_consignment", parent_id),
        ("cultivar_kind", "output_kind", "bale_count"),
        "hemp_thc_assay",
        ("hemp_stalk_lot", ("bale_count", "stalk_cents"), ("decorticated",)),
        ("hemp_warehouse_receipt", "bale_count", ("stored", "released")),
        ("hemp_bale_wrapping_order", ("bale_count", "wrapped_hemp_grams"), ("despatched",)),
        (
            "decorticated_bales",
            "decorticated_lot_cents",
            "despatched_bales",
            "despatched_wrapped_hemp_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )


def sisal_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one sisal fibre consignment."""
    return assayed_position(
        _bound(engine, actor, "sisal_consignment", parent_id),
        ("grade_kind", "output_kind", "bale_count"),
        "sisal_tensile_assay",
        ("sisal_leaf_lot", ("bale_count", "leaf_cents"), ("brushed",)),
        ("sisal_warehouse_receipt", "bale_count", ("stored", "released")),
        ("sisal_bale_pressing_order", ("bale_count", "pressed_sisal_grams"), ("despatched",)),
        (
            "brushed_bales",
            "brushed_lot_cents",
            "despatched_bales",
            "despatched_pressed_sisal_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )


def coir_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one coir fibre consignment."""
    return assayed_position(
        _bound(engine, actor, "coir_consignment", parent_id),
        ("coir_kind", "output_kind", "bale_count"),
        "coir_salt_assay",
        ("coir_husk_lot", ("bale_count", "husk_cents"), ("defibred",)),
        ("coir_warehouse_receipt", "bale_count", ("stored", "released")),
        ("coir_bale_strapping_order", ("bale_count", "strapped_coir_grams"), ("despatched",)),
        (
            "defibred_bales",
            "defibred_lot_cents",
            "despatched_bales",
            "despatched_strapped_coir_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )


def ramie_consignment_position(engine: Engine, actor: str, parent_id: str) -> dict[str, Any]:
    """Cross-record position for one ramie fibre consignment."""
    return assayed_position(
        _bound(engine, actor, "ramie_consignment", parent_id),
        ("cultivar_kind", "output_kind", "bale_count"),
        "ramie_gum_assay",
        ("ramie_ribbon_lot", ("bale_count", "ribbon_cents"), ("degummed",)),
        ("ramie_warehouse_receipt", "bale_count", ("stored", "released")),
        ("ramie_bale_packing_order", ("bale_count", "packed_ramie_grams"), ("despatched",)),
        (
            "degummed_bales",
            "degummed_lot_cents",
            "despatched_bales",
            "despatched_packed_ramie_grams",
            "despatched_bales_bp",
            "stored_bales",
        ),
    )
