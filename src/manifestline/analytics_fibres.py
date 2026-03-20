"""Analytics Fibres: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def tea_export_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tea export logistics consignments by leaf kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "tea_consignment",
        "leaf_kind",
        "chest_count",
        "tea_tasting_assay",
        ("tea_garden_lot", "leaf_grams", "accepted", "garden_name"),
        ("tea_export_certificate", "certificate_kind"),
        "consignments",
    )


def sesame_seed_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sesame seed logistics consignments by seed kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "sesame_consignment",
        "seed_kind",
        "bag_count",
        "sesame_purity_assay",
        ("sesame_harvest_lot", "seed_grams", "accepted", "farm_name"),
        ("sesame_export_declaration", "filing_kind"),
        "consignments",
    )


def flax_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Flax fibre logistics consignments by retting kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "flax_consignment",
        "retting_kind",
        "bale_count",
        "flax_fineness_assay",
        ("flax_straw_lot", "straw_grams", "scotched", "grower_name"),
        ("flax_origin_declaration", "provenance_kind"),
        "consignments",
    )


def hemp_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Hemp fibre logistics consignments by cultivar kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "hemp_consignment",
        "cultivar_kind",
        "bale_count",
        "hemp_thc_assay",
        ("hemp_stalk_lot", "stalk_grams", "decorticated", "grower_name"),
        ("hemp_licence_declaration", "licence_kind"),
        "consignments",
    )


def sisal_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sisal fibre logistics consignments by grade kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "sisal_consignment",
        "grade_kind",
        "bale_count",
        "sisal_tensile_assay",
        ("sisal_leaf_lot", "leaf_grams", "brushed", "estate_name"),
        ("sisal_export_certificate", "certificate_kind"),
        "consignments",
    )


def coir_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Coir fibre logistics consignments by coir kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "coir_consignment",
        "coir_kind",
        "bale_count",
        "coir_salt_assay",
        ("coir_husk_lot", "husk_grams", "defibred", "grove_name"),
        ("coir_export_declaration", "filing_kind"),
        "consignments",
    )


def ramie_fibre_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ramie fibre logistics consignments by cultivar kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "ramie_consignment",
        "cultivar_kind",
        "bale_count",
        "ramie_gum_assay",
        ("ramie_ribbon_lot", "ribbon_grams", "degummed", "grower_name"),
        ("ramie_origin_certificate", "certificate_kind"),
        "consignments",
    )
