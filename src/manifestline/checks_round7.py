"""Round-7 reconciliation checks: declared quantities against child records.

Each check compares a parent record's declared quantity with the
aggregated child records that should account for it; an empty list is a
clean answer. Aggregation stays in SQL through the engine primitives.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from manifestline.checks_common import finding as _finding
from manifestline.engine import Engine

CheckFunc = Callable[[Engine, str, date], list[dict[str, Any]]]
_Detail = Callable[[int, int], str]


def _declared(
    engine: Engine, actor: str, entity: str, states: tuple[str, ...], field: str
) -> dict[str, int]:
    return {
        str(row["id"]): int(row[field] or 0)
        for state in states
        for row in engine.project(actor, entity, ("id", field), {"state": state})
    }


def _compare(
    engine: Engine,
    actor: str,
    *,
    name: str,
    entity: str,
    states: tuple[str, ...],
    field: str,
    accounted: dict[str, int],
    exceeds: bool,
    detail: _Detail,
) -> list[dict[str, Any]]:
    findings = []
    for parent_id, declared in _declared(engine, actor, entity, states, field).items():
        total = accounted.get(parent_id, 0)
        if (total > declared) if exceeds else (total < declared):
            findings.append(_finding(name, entity, parent_id, detail(total, declared)))
    return findings


def _summed(
    engine: Engine,
    actor: str,
    child: str,
    parent: str,
    sum_field: str,
    states: tuple[str, ...],
) -> dict[str, int]:
    return engine.group_totals(actor, child, parent, sum_field, include_states=states)


def _counted(
    engine: Engine, actor: str, child: str, parent: str, states: tuple[str, ...]
) -> dict[str, int]:
    return engine.group_count(actor, child, parent, include_states=states)


def steel_coil_weight_exceeds_shipment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="steel-coil-weight-exceeds-shipment",
        entity="steel_shipment",
        states=("loaded", "in_transit", "discharged", "delivered"),
        field="weight_grams",
        accounted=_summed(
            engine, actor, "steel_coil", "steel_shipment", "weight_grams", ("loaded", "delivered")
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"loaded coil weight {total}g exceeds shipment weight {declared}g"
        ),
    )


def timber_received_logs_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="timber-received-logs-short",
        entity="timber_shipment",
        states=("delivered",),
        field="log_count",
        accounted=_summed(
            engine,
            actor,
            "log_yard_receipt",
            "timber_shipment",
            "received_log_count",
            ("received", "stored", "released"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"received {total} of {declared} logs",
    )


def produce_dispatched_crates_exceed_harvest(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    dispatched = _summed(
        engine,
        actor,
        "produce_dispatch_note",
        "produce_shipment",
        "crate_count",
        ("dispatched", "arrived", "closed"),
    )
    harvested = _summed(
        engine,
        actor,
        "produce_harvest_lot",
        "produce_shipment",
        "crate_count",
        ("packed", "shipped"),
    )
    return [
        _finding(
            "produce-dispatched-crates-exceed-harvest",
            "produce_shipment",
            parent_id,
            f"dispatched {total} crates against {harvested.get(parent_id, 0)} harvested",
        )
        for parent_id, total in dispatched.items()
        if total > harvested.get(parent_id, 0)
    ]


def wine_broken_bottles_exceed_shipment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="wine-broken-bottles-exceed-shipment",
        entity="wine_shipment",
        states=("packed", "in_transit", "delivered", "held"),
        field="bottle_count",
        accounted=_summed(
            engine,
            actor,
            "bottle_breakage_claim",
            "wine_shipment",
            "broken_count",
            ("approved", "settled"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"approved breakage {total} bottles exceeds shipment {declared} bottles"
        ),
    )


def aluminium_shipped_bundles_exceed_booked(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="aluminium-shipped-bundles-exceed-booked",
        entity="aluminium_consignment",
        states=("loaded", "in_transit", "delivered"),
        field="bundle_count",
        accounted=_counted(
            engine, actor, "aluminium_ingot_bundle", "aluminium_consignment", ("shipped",)
        ),
        exceeds=True,
        detail=lambda total, declared: f"shipped {total} bundles against {declared} booked",
    )


def cotton_stored_bales_exceed_contract(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="cotton-stored-bales-exceed-contract",
        entity="cotton_contract",
        states=("allocated", "shipped", "delivered"),
        field="bale_count",
        accounted=_summed(
            engine,
            actor,
            "cotton_warehouse_receipt",
            "cotton_contract",
            "bale_count",
            ("stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: f"stored {total} bales against {declared} contracted",
    )


def glass_packed_crates_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="glass-packed-crates-short",
        entity="glass_ceramic_consignment",
        states=("in_transit", "delivered"),
        field="crate_count",
        accounted=_summed(
            engine,
            actor,
            "glass_ceramic_crate_pack",
            "glass_ceramic_consignment",
            "crate_count",
            ("packed", "sealed", "shipped"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"packed {total} of {declared} crates",
    )


def cruise_loaded_lots_exceed_pallets(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="cruise-loaded-lots-exceed-pallets",
        entity="cruise_supply_order",
        states=("loaded", "closed"),
        field="pallet_count",
        accounted=_counted(
            engine,
            actor,
            "cruise_supply_provision_lot",
            "cruise_supply_order",
            ("loaded", "accepted"),
        ),
        exceeds=True,
        detail=lambda total, declared: f"loaded {total} provision lots on {declared} pallets",
    )


REGISTRY: dict[str, CheckFunc] = {
    "steel-coil-weight-exceeds-shipment": steel_coil_weight_exceeds_shipment,
    "timber-received-logs-short": timber_received_logs_short,
    "produce-dispatched-crates-exceed-harvest": produce_dispatched_crates_exceed_harvest,
    "wine-broken-bottles-exceed-shipment": wine_broken_bottles_exceed_shipment,
    "aluminium-shipped-bundles-exceed-booked": aluminium_shipped_bundles_exceed_booked,
    "cotton-stored-bales-exceed-contract": cotton_stored_bales_exceed_contract,
    "glass-packed-crates-short": glass_packed_crates_short,
    "cruise-loaded-lots-exceed-pallets": cruise_loaded_lots_exceed_pallets,
}
