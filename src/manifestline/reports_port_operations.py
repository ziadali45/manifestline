"""Reports: port_operations, registered into the report registry."""

from __future__ import annotations

from typing import Any

from manifestline.engine import Engine


def terminal_call_pipeline(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "calls_by_state": engine.group_count(actor, "terminal_call", "state"),
        "calls_by_terminal": engine.group_count(actor, "terminal_call", "terminal"),
        "gate_passes_by_state": engine.group_count(actor, "gate_pass", "state"),
    }


def terminal_charges_by_type(engine: Engine, actor: str) -> dict[str, Any]:
    total, known = engine.money_totals(actor, "terminal_charge", "amount_cents")
    return {
        "charge_cents_by_type": engine.group_totals(
            actor, "terminal_charge", "charge_type", "amount_cents"
        ),
        "charge_total_cents": total,
        "charge_known": known,
    }


def port_moves(engine: Engine, actor: str) -> dict[str, Any]:
    return {
        "discharge_totals": engine.field_totals(
            actor, "discharge_list", ("containers", "handling_cents")
        ),
        "load_totals": engine.field_totals(actor, "load_list", ("containers", "handling_cents")),
        "labour_cents_by_shift": engine.group_totals(
            actor, "stevedore_order", "shift", "labour_cents"
        ),
    }


REGISTRY: dict[str, Any] = {
    "terminal-call-pipeline": terminal_call_pipeline,
    "terminal-charges-by-type": terminal_charges_by_type,
    "port-moves": port_moves,
}
