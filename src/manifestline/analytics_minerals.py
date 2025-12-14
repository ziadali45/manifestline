"""Analytics Minerals: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def slate_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Slate logistics consignments by slate kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "slate_consignment",
        "slate_kind",
        "crate_count",
        "slate_flexural_assay",
        ("slate_block_lot", "block_grams", "trimmed", "quarry_name"),
        ("slate_origin_declaration", "declaration_kind"),
        "consignments",
    )


def limestone_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Limestone logistics consignments by limestone kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "limestone_consignment",
        "limestone_kind",
        "wagon_count",
        "limestone_purity_assay",
        ("limestone_quarry_lot", "stone_grams", "screened", "quarry_name"),
        ("limestone_export_declaration", "declaration_kind"),
        "consignments",
    )


def silica_sand_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Silica sand logistics consignments by sand kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "silica_sand_consignment",
        "sand_kind",
        "bulk_bag_count",
        "silica_sand_purity_assay",
        ("silica_sand_pit_lot", "sand_grams", "dried", "pit_name"),
        ("silica_sand_export_declaration", "declaration_kind"),
        "consignments",
    )


def feldspar_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Feldspar logistics consignments by feldspar kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "feldspar_consignment",
        "feldspar_kind",
        "bulk_bag_count",
        "feldspar_alkali_assay",
        ("feldspar_ore_lot", "ore_grams", "milled", "mine_name"),
        ("feldspar_export_declaration", "declaration_kind"),
        "consignments",
    )


def kaolin_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Kaolin logistics consignments by kaolin kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "kaolin_consignment",
        "kaolin_kind",
        "pallet_count",
        "kaolin_brightness_assay",
        ("kaolin_pit_lot", "clay_grams", "refined", "pit_name"),
        ("kaolin_export_declaration", "declaration_kind"),
        "consignments",
    )


def bentonite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bentonite logistics consignments by bentonite kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "bentonite_consignment",
        "bentonite_kind",
        "bulk_bag_count",
        "bentonite_swelling_assay",
        ("bentonite_pit_lot", "clay_grams", "activated", "pit_name"),
        ("bentonite_export_declaration", "declaration_kind"),
        "consignments",
    )


def perlite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Perlite logistics consignments by perlite kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "perlite_consignment",
        "perlite_kind",
        "bulk_bag_count",
        "perlite_density_assay",
        ("perlite_ore_lot", "ore_grams", "expanded", "mine_name"),
        ("perlite_export_declaration", "declaration_kind"),
        "consignments",
    )
