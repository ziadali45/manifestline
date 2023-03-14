"""Lane services: cross-record positions for the practice areas."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def pharma_excursion_position(
    engine: Engine, actor: str, pharma_shipment_id: str
) -> dict[str, Any]:
    """Excursion exposure for one pharmaceutical shipment."""
    shipment = engine.get(actor, "pharma_shipment", pharma_shipment_id)
    excursions = engine.project(
        actor,
        "excursion_assessment",
        ("state", "excursion_minutes", "cargo_value_cents"),
        {"pharma_shipment": pharma_shipment_id},
    )
    open_rows = [row for row in excursions if row["state"] in {"raised", "assessing"}]
    return {
        "pharma_shipment": pharma_shipment_id,
        "reference": shipment["reference"],
        "storage_class": shipment["storage_class"],
        "excursions": len(excursions),
        "open_excursions": len(open_rows),
        "excursion_minutes": sum(int(row["excursion_minutes"] or 0) for row in excursions),
        "cargo_at_risk_cents": sum(int(row["cargo_value_cents"] or 0) for row in open_rows),
        "freight_cents": shipment["freight_cents"],
    }


def tank_maintenance_position(engine: Engine, actor: str, tank_unit_id: str) -> dict[str, Any]:
    """Repair and periodic-test position for one tank unit."""
    unit = engine.get(actor, "tank_unit", tank_unit_id)
    repairs = engine.project(
        actor,
        "tank_repair_order",
        ("state", "labour_minutes", "repair_cents"),
        {"tank_unit": tank_unit_id},
    )
    tests = engine.project(
        actor, "tank_periodic_test", ("state", "fee_cents"), {"tank_unit": tank_unit_id}
    )
    completed = [row for row in repairs if row["state"] == "completed"]
    return {
        "tank_unit": tank_unit_id,
        "code": unit["code"],
        "state": unit["state"],
        "repair_orders": len(repairs),
        "open_repairs": len(
            [row for row in repairs if row["state"] not in {"completed", "rejected"}]
        ),
        "repair_cents": sum(int(row["repair_cents"] or 0) for row in completed),
        "labour_minutes": sum(int(row["labour_minutes"] or 0) for row in completed),
        "periodic_tests": len(tests),
        "failed_tests": len([row for row in tests if row["state"] == "failed"]),
        "test_fees_cents": sum(int(row["fee_cents"] or 0) for row in tests),
    }


def vehicle_damage_position(engine: Engine, actor: str, vehicle_shipment_id: str) -> dict[str, Any]:
    """Damage exposure across the units of one vehicle shipment."""
    shipment = engine.get(actor, "vehicle_shipment", vehicle_shipment_id)
    units = engine.project(
        actor,
        "vehicle_unit",
        ("id", "state", "value_cents"),
        {"vehicle_shipment": vehicle_shipment_id},
    )
    unit_ids = [str(row["id"]) for row in units]
    damages = (
        engine.find_in(actor, "vehicle_damage_report", "vehicle_unit", unit_ids) if unit_ids else []
    )
    open_damages = [row for row in damages if row["state"] in {"reported", "assessed", "claimed"}]
    return {
        "vehicle_shipment": vehicle_shipment_id,
        "reference": shipment["reference"],
        "units": len(units),
        "held_units": len([row for row in units if row["state"] == "held"]),
        "cargo_value_cents": sum(int(row["value_cents"] or 0) for row in units),
        "damage_reports": len(damages),
        "open_damage_reports": len(open_damages),
        "repair_cents": sum(int(row["repair_cents"] or 0) for row in open_damages),
        "damage_rate_bp": ratio_bp(len(damages), len(units)),
    }


def bonded_duty_position(engine: Engine, actor: str, bonded_stock_lot_id: str) -> dict[str, Any]:
    """Suspended versus paid duty for one bonded stock lot."""
    lot = engine.get(actor, "bonded_stock_lot", bonded_stock_lot_id)
    releases = engine.project(
        actor,
        "bonded_release_order",
        ("state", "release_quantity", "duty_paid_cents"),
        {"bonded_stock_lot": bonded_stock_lot_id},
    )
    released = [row for row in releases if row["state"] == "released"]
    released_quantity = sum(int(row["release_quantity"] or 0) for row in released)
    quantity = int(lot["quantity"] or 0)
    return {
        "bonded_stock_lot": bonded_stock_lot_id,
        "reference": lot["reference"],
        "quantity": quantity,
        "released_quantity": released_quantity,
        "remaining_quantity": quantity - released_quantity,
        "release_bp": ratio_bp(released_quantity, quantity),
        "duty_suspended_cents": lot["duty_suspended_cents"],
        "duty_paid_cents": sum(int(row["duty_paid_cents"] or 0) for row in released),
    }


def feeder_rotation_position(engine: Engine, actor: str, feeder_service_id: str) -> dict[str, Any]:
    """Voyage completion and TEU balance for one feeder service."""
    service = engine.get(actor, "feeder_service", feeder_service_id)
    voyages = engine.project(
        actor,
        "feeder_voyage",
        ("state", "teu_loaded", "teu_discharged"),
        {"feeder_service": feeder_service_id},
    )
    completed = [row for row in voyages if row["state"] == "completed"]
    loaded = sum(int(row["teu_loaded"] or 0) for row in completed)
    discharged = sum(int(row["teu_discharged"] or 0) for row in completed)
    return {
        "feeder_service": feeder_service_id,
        "code": service["code"],
        "rotation": service["rotation"],
        "voyages": len(voyages),
        "completed_voyages": len(completed),
        "cancelled_voyages": len([row for row in voyages if row["state"] == "cancelled"]),
        "teu_loaded": loaded,
        "teu_discharged": discharged,
        "teu_balance": loaded - discharged,
        "completion_bp": ratio_bp(len(completed), len(voyages)),
    }


def exhibition_reexport_position(
    engine: Engine, actor: str, exhibition_shipment_id: str
) -> dict[str, Any]:
    """Temporary-import duty exposure for one exhibition shipment."""
    shipment = engine.get(actor, "exhibition_shipment", exhibition_shipment_id)
    entries = engine.project(
        actor,
        "exhibition_customs_entry",
        ("state", "entry_kind", "duty_cents", "reexport_due_on"),
        {"exhibition_shipment": exhibition_shipment_id},
    )
    open_entries = [row for row in entries if row["state"] in {"lodged", "cleared"}]
    due_dates = [str(row["reexport_due_on"]) for row in open_entries if row["reexport_due_on"]]
    return {
        "exhibition_shipment": exhibition_shipment_id,
        "reference": shipment["reference"],
        "fair_name": shipment["fair_name"],
        "customs_entries": len(entries),
        "open_entries": len(open_entries),
        "temporary_entries": len(
            [row for row in entries if row["entry_kind"] in {"temporary_import", "ata_carnet"}]
        ),
        "duty_at_risk_cents": sum(int(row["duty_cents"] or 0) for row in open_entries),
        "earliest_reexport_due_on": min(due_dates) if due_dates else None,
        "freight_cents": shipment["freight_cents"],
    }
