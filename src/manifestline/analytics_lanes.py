"""Lane analytics over the practice areas added for trade lanes."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine
from manifestline.validation import ratio_bp


def pharma_lane_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Pharma shipments by storage class with quarantine exposure."""
    by_class = engine.group_count(actor, "pharma_shipment", "storage_class")
    by_state = engine.group_count(actor, "pharma_shipment", "state")
    total = sum(by_state.values())
    return {
        "shipments_by_storage_class": by_class,
        "shipments_by_state": by_state,
        "quarantined": by_state.get("quarantined", 0),
        "quarantine_rate_bp": ratio_bp(by_state.get("quarantined", 0), total),
        "open_excursions": engine.group_count(
            actor, "excursion_assessment", "state", include_states=("raised", "assessing")
        ),
    }


def tank_fleet_health(engine: Engine, actor: str) -> dict[str, Any]:
    """Tank units by lining, repair spend and periodic-test outcomes."""
    repairs = engine.field_totals(
        actor,
        "tank_repair_order",
        ("repair_cents", "labour_minutes"),
        include_states=("completed",),
    )
    tests = engine.group_count(actor, "tank_periodic_test", "state")
    decided = tests.get("passed", 0) + tests.get("failed", 0)
    return {
        "units_by_lining": engine.group_count(actor, "tank_unit", "lining"),
        "units_by_state": engine.group_count(actor, "tank_unit", "state"),
        "completed_repair_cents": repairs["repair_cents"],
        "completed_labour_minutes": repairs["labour_minutes"],
        "tests_by_state": tests,
        "test_pass_rate_bp": ratio_bp(tests.get("passed", 0), decided),
    }


def bonded_duty_exposure(engine: Engine, actor: str) -> dict[str, Any]:
    """Suspended duty still in bond against duty paid on releases."""
    in_bond = engine.field_totals(
        actor,
        "bonded_stock_lot",
        ("duty_suspended_cents", "quantity"),
        include_states=("received", "in_bond", "part_released"),
    )
    paid = engine.field_totals(
        actor,
        "bonded_release_order",
        ("duty_paid_cents", "release_quantity"),
        include_states=("released",),
    )
    return {
        "lots_by_state": engine.group_count(actor, "bonded_stock_lot", "state"),
        "suspended_duty_cents": in_bond["duty_suspended_cents"],
        "quantity_in_bond": in_bond["quantity"],
        "duty_paid_cents": paid["duty_paid_cents"],
        "released_quantity": paid["release_quantity"],
        "guarantees_by_state": engine.group_count(actor, "bond_guarantee_record", "state"),
    }


def feeder_network_load(engine: Engine, actor: str) -> dict[str, Any]:
    """Feeder services by frequency and completed-voyage TEU balance."""
    voyages = engine.field_totals(
        actor,
        "feeder_voyage",
        ("teu_loaded", "teu_discharged"),
        include_states=("completed",),
    )
    by_state = engine.group_count(actor, "feeder_voyage", "state")
    return {
        "services_by_frequency": engine.group_count(actor, "feeder_service", "frequency"),
        "services_by_state": engine.group_count(actor, "feeder_service", "state"),
        "voyages_by_state": by_state,
        "teu_loaded": voyages["teu_loaded"],
        "teu_discharged": voyages["teu_discharged"],
        "teu_balance": voyages["teu_loaded"] - voyages["teu_discharged"],
        "voyage_completion_bp": ratio_bp(by_state.get("completed", 0), sum(by_state.values())),
    }
