"""Packaging reports: crating pipeline, material stock and pack quality."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def crating_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    """Crating orders by state with quoted value and crate volume."""
    return {
        "orders_by_state": engine.group_count(actor, "crating_order", "state"),
        "quoted_by_state_cents": engine.group_totals(
            actor, "crating_order", "state", "quoted_cents"
        ),
        "crates": engine.field_totals(actor, "crating_order", ("crate_count",)),
    }


def packaging_material_stock(engine: Engine, actor: str) -> dict[str, Any]:
    """Material stock position and the specs that draw on it."""
    return {
        "materials_by_state": engine.group_count(actor, "packaging_material", "state"),
        "stock_by_unit": engine.group_totals(actor, "packaging_material", "unit", "stock_count"),
        "specs_by_material": engine.group_count(actor, "packing_spec", "material"),
    }


def pack_quality(engine: Engine, actor: str) -> dict[str, Any]:
    """Inspection outcomes, defect volume and photographic evidence."""
    return {
        "inspections_by_state": engine.group_count(actor, "pack_inspection", "state"),
        "defects": engine.field_totals(actor, "pack_inspection", ("defects_count",)),
        "photos_by_stage": engine.group_count(actor, "packing_photo", "stage"),
    }


REGISTRY: dict[str, Any] = {
    "crating-pipeline": crating_pipeline,
    "packaging-material-stock": packaging_material_stock,
    "pack-quality": pack_quality,
}
