"""Lane services: cross-record positions for the practice areas.

Every total is aggregated in SQL through the engine primitives with
bound parent filters; no child rows are summed in Python.
"""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def _state_counts(
    engine: Engine, actor: str, entity: str, parent_field: str, parent_id: str
) -> dict[str, int]:
    return engine.group_count(actor, entity, "state", filters={parent_field: parent_id})


def pharma_excursion_position(
    engine: Engine, actor: str, pharma_shipment_id: str
) -> dict[str, Any]:
    """Excursion exposure for one pharmaceutical shipment."""
    shipment = engine.get(actor, "pharma_shipment", pharma_shipment_id)
    by_state = _state_counts(
        engine, actor, "excursion_assessment", "pharma_shipment", pharma_shipment_id
    )
    totals = engine.field_totals(
        actor,
        "excursion_assessment",
        ("excursion_minutes",),
        filters={"pharma_shipment": pharma_shipment_id},
    )
    at_risk = engine.field_totals(
        actor,
        "excursion_assessment",
        ("cargo_value_cents",),
        include_states=("raised", "assessing"),
        filters={"pharma_shipment": pharma_shipment_id},
    )
    return {
        "pharma_shipment": pharma_shipment_id,
        "reference": shipment["reference"],
        "storage_class": shipment["storage_class"],
        "excursions": sum(by_state.values()),
        "open_excursions": by_state.get("raised", 0) + by_state.get("assessing", 0),
        "excursion_minutes": totals["excursion_minutes"],
        "cargo_at_risk_cents": at_risk["cargo_value_cents"],
        "freight_cents": shipment["freight_cents"],
    }


def tank_maintenance_position(engine: Engine, actor: str, tank_unit_id: str) -> dict[str, Any]:
    """Repair and periodic-test position for one tank unit."""
    unit = engine.get(actor, "tank_unit", tank_unit_id)
    repairs = _state_counts(engine, actor, "tank_repair_order", "tank_unit", tank_unit_id)
    tests = _state_counts(engine, actor, "tank_periodic_test", "tank_unit", tank_unit_id)
    completed = engine.field_totals(
        actor,
        "tank_repair_order",
        ("repair_cents", "labour_minutes"),
        include_states=("completed",),
        filters={"tank_unit": tank_unit_id},
    )
    fees = engine.field_totals(
        actor, "tank_periodic_test", ("fee_cents",), filters={"tank_unit": tank_unit_id}
    )
    return {
        "tank_unit": tank_unit_id,
        "code": unit["code"],
        "state": unit["state"],
        "repair_orders": sum(repairs.values()),
        "open_repairs": sum(repairs.values())
        - repairs.get("completed", 0)
        - repairs.get("rejected", 0),
        "repair_cents": completed["repair_cents"],
        "labour_minutes": completed["labour_minutes"],
        "periodic_tests": sum(tests.values()),
        "failed_tests": tests.get("failed", 0),
        "test_fees_cents": fees["fee_cents"],
    }


def vehicle_damage_position(engine: Engine, actor: str, vehicle_shipment_id: str) -> dict[str, Any]:
    """Damage exposure across the units of one vehicle shipment."""
    shipment = engine.get(actor, "vehicle_shipment", vehicle_shipment_id)
    units = _state_counts(engine, actor, "vehicle_unit", "vehicle_shipment", vehicle_shipment_id)
    cargo = engine.field_totals(
        actor, "vehicle_unit", ("value_cents",), filters={"vehicle_shipment": vehicle_shipment_id}
    )
    unit_rows = engine.project(
        actor, "vehicle_unit", ("id",), {"vehicle_shipment": vehicle_shipment_id}
    )
    unit_ids = [str(row["id"]) for row in unit_rows]
    damages = (
        engine.find_in(actor, "vehicle_damage_report", "vehicle_unit", unit_ids) if unit_ids else []
    )
    open_damages = [row for row in damages if row["state"] in {"reported", "assessed", "claimed"}]
    unit_count = sum(units.values())
    return {
        "vehicle_shipment": vehicle_shipment_id,
        "reference": shipment["reference"],
        "units": unit_count,
        "held_units": units.get("held", 0),
        "cargo_value_cents": cargo["value_cents"],
        "damage_reports": len(damages),
        "open_damage_reports": len(open_damages),
        "repair_cents": sum(int(row["repair_cents"] or 0) for row in open_damages),
        "damage_rate_bp": ratio_bp(len(damages), unit_count),
    }


def bonded_duty_position(engine: Engine, actor: str, bonded_stock_lot_id: str) -> dict[str, Any]:
    """Suspended versus paid duty for one bonded stock lot."""
    lot = engine.get(actor, "bonded_stock_lot", bonded_stock_lot_id)
    released = engine.field_totals(
        actor,
        "bonded_release_order",
        ("release_quantity", "duty_paid_cents"),
        include_states=("released",),
        filters={"bonded_stock_lot": bonded_stock_lot_id},
    )
    quantity = int(lot["quantity"] or 0)
    released_quantity = released["release_quantity"]
    return {
        "bonded_stock_lot": bonded_stock_lot_id,
        "reference": lot["reference"],
        "quantity": quantity,
        "released_quantity": released_quantity,
        "remaining_quantity": quantity - released_quantity,
        "release_bp": ratio_bp(released_quantity, quantity),
        "duty_suspended_cents": lot["duty_suspended_cents"],
        "duty_paid_cents": released["duty_paid_cents"],
    }


def feeder_rotation_position(engine: Engine, actor: str, feeder_service_id: str) -> dict[str, Any]:
    """Voyage completion and TEU balance for one feeder service."""
    service = engine.get(actor, "feeder_service", feeder_service_id)
    voyages = _state_counts(engine, actor, "feeder_voyage", "feeder_service", feeder_service_id)
    completed = engine.field_totals(
        actor,
        "feeder_voyage",
        ("teu_loaded", "teu_discharged"),
        include_states=("completed",),
        filters={"feeder_service": feeder_service_id},
    )
    loaded, discharged = completed["teu_loaded"], completed["teu_discharged"]
    voyage_count = sum(voyages.values())
    return {
        "feeder_service": feeder_service_id,
        "code": service["code"],
        "rotation": service["rotation"],
        "voyages": voyage_count,
        "completed_voyages": voyages.get("completed", 0),
        "cancelled_voyages": voyages.get("cancelled", 0),
        "teu_loaded": loaded,
        "teu_discharged": discharged,
        "teu_balance": loaded - discharged,
        "completion_bp": ratio_bp(voyages.get("completed", 0), voyage_count),
    }


def exhibition_reexport_position(
    engine: Engine, actor: str, exhibition_shipment_id: str
) -> dict[str, Any]:
    """Temporary-import duty exposure for one exhibition shipment."""
    shipment = engine.get(actor, "exhibition_shipment", exhibition_shipment_id)
    entries = _state_counts(
        engine, actor, "exhibition_customs_entry", "exhibition_shipment", exhibition_shipment_id
    )
    kinds = engine.group_count(
        actor,
        "exhibition_customs_entry",
        "entry_kind",
        filters={"exhibition_shipment": exhibition_shipment_id},
    )
    at_risk = engine.field_totals(
        actor,
        "exhibition_customs_entry",
        ("duty_cents",),
        include_states=("lodged", "cleared"),
        filters={"exhibition_shipment": exhibition_shipment_id},
    )
    open_rows = engine.project(
        actor,
        "exhibition_customs_entry",
        ("state", "reexport_due_on"),
        {"exhibition_shipment": exhibition_shipment_id},
    )
    due_dates = [
        str(row["reexport_due_on"])
        for row in open_rows
        if row["reexport_due_on"] and row["state"] in {"lodged", "cleared"}
    ]
    return {
        "exhibition_shipment": exhibition_shipment_id,
        "reference": shipment["reference"],
        "fair_name": shipment["fair_name"],
        "customs_entries": sum(entries.values()),
        "open_entries": entries.get("lodged", 0) + entries.get("cleared", 0),
        "temporary_entries": kinds.get("temporary_import", 0) + kinds.get("ata_carnet", 0),
        "duty_at_risk_cents": at_risk["duty_cents"],
        "earliest_reexport_due_on": min(due_dates) if due_dates else None,
        "freight_cents": shipment["freight_cents"],
    }
