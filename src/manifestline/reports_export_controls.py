"""Export-control reports: licences, controlled goods and screening."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def export_licence_position(engine: Engine, actor: str) -> dict[str, Any]:
    """Licences by state and kind, with the value and quantity caps granted."""
    return {
        "licences_by_state": engine.group_count(actor, "export_licence", "state"),
        "licences_by_kind": engine.group_count(actor, "export_licence", "licence_kind"),
        "caps": engine.field_totals(actor, "export_licence", ("value_cap_cents", "quantity_cap")),
    }


def controlled_goods_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    """Controlled goods held or cleared, valued by workflow state."""
    return {
        "goods_by_state": engine.group_count(actor, "controlled_goods", "state"),
        "value_by_state_cents": engine.group_totals(
            actor, "controlled_goods", "state", "value_cents"
        ),
        "classifications_by_regime": engine.group_count(actor, "control_classification", "regime"),
    }


def screening_overrides(engine: Engine, actor: str) -> dict[str, Any]:
    """Overrides awaiting decision, restricted parties and licence conditions."""
    return {
        "overrides_by_state": engine.group_count(actor, "screening_override", "state"),
        "restricted_by_source": engine.group_count(actor, "restricted_party_record", "list_source"),
        "conditions_by_kind": engine.group_count(actor, "licence_condition", "condition_kind"),
    }


REGISTRY: dict[str, Any] = {
    "export-licence-position": export_licence_position,
    "controlled-goods-exposure": controlled_goods_exposure,
    "screening-overrides": screening_overrides,
}
