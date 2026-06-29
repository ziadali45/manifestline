"""Bulk Cargo analytics: area health analytics."""

from __future__ import annotations

from typing import Any

from manifestline.analytics_common import Scope as _Scope
from manifestline.analytics_common import assayed_health
from manifestline.engine import Engine


def iron_ore_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Iron Ore Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "iron_ore_export_consignment",
        "ore_kind",
        "wagon_count",
        "iron_ore_export_grade_assay",
        ("iron_ore_export_mine_lot", "ore_grams", "accepted", "mine_name"),
        ("iron_ore_export_moisture_certificate", "certificate_kind"),
        "consignments",
    )


def bauxite_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bauxite Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "bauxite_consignment",
        "ore_kind",
        "barge_count",
        "bauxite_alumina_assay",
        ("bauxite_mine_lot", "ore_grams", "accepted", "pit_name"),
        ("bauxite_export_certificate", "certificate_kind"),
        "consignments",
    )


def alumina_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Alumina Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "alumina_consignment",
        "grade_kind",
        "bag_count",
        "alumina_purity_assay",
        ("alumina_refinery_lot", "alumina_grams", "accepted", "refinery_name"),
        ("alumina_quality_certificate", "certificate_kind"),
        "consignments",
    )


def urea_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Urea Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "urea_consignment",
        "grade_kind",
        "pallet_count",
        "urea_nitrogen_assay",
        ("urea_plant_lot", "urea_grams", "accepted", "plant_name"),
        ("urea_export_certificate", "certificate_kind"),
        "consignments",
    )


def sulphur_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Sulphur Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "sulphur_consignment",
        "form_kind",
        "hopper_count",
        "sulphur_purity_assay",
        ("sulphur_recovery_lot", "sulphur_grams", "accepted", "recovery_unit_name"),
        ("sulphur_hazard_certificate", "certificate_kind"),
        "consignments",
    )


def bitumen_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Bitumen Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "bitumen_consignment",
        "grade_kind",
        "drum_count",
        "bitumen_penetration_assay",
        ("bitumen_refinery_lot", "bitumen_grams", "accepted", "refinery_name"),
        ("bitumen_quality_certificate", "certificate_kind"),
        "consignments",
    )


def ethanol_logistics_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Ethanol Logistics consignments by kind, tests and lots."""
    return assayed_health(
        _Scope(engine, actor),
        "ethanol_consignment",
        "grade_kind",
        "tank_count",
        "ethanol_purity_assay",
        ("ethanol_distillery_lot", "ethanol_grams", "accepted", "distillery_name"),
        ("ethanol_excise_certificate", "certificate_kind"),
        "consignments",
    )
