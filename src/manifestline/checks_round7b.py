"""Round-7b reconciliation checks over the new specialist areas.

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
from manifestline.validation import FULL_BP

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


def farm_machinery_delivered_units_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="farm-machinery-delivered-units-exceed-consignment",
        entity="farm_machinery_consignment",
        states=("loaded", "in_transit", "delivered"),
        field="unit_count",
        accounted=_summed(
            engine,
            actor,
            "farm_machinery_dealer_delivery",
            "farm_machinery_consignment",
            "unit_count",
            ("delivered", "accepted"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"dealer-delivered {total} units against {declared} consigned"
        ),
    )


def clinical_trial_depot_pallets_exceed_shippers(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="clinical-trial-depot-pallets-exceed-shippers",
        entity="clinical_trial_shipment",
        states=("packed", "in_transit", "delivered"),
        field="shipper_count",
        accounted=_summed(
            engine,
            actor,
            "clinical_trial_depot_receipt",
            "clinical_trial_shipment",
            "pallet_count",
            ("received", "stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: f"depot received {total} pallets from {declared} shippers",
    )


def edible_oil_allocated_grams_exceed_parcel(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="edible-oil-allocated-grams-exceed-parcel",
        entity="edible_oil_shipment",
        states=("pumped", "sailed", "discharged"),
        field="parcel_grams",
        accounted=_summed(
            engine,
            actor,
            "edible_oil_shore_tank_allocation",
            "edible_oil_shipment",
            "allocated_grams",
            ("receiving", "stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"shore tanks allocated {total}g against a {declared}g parcel"
        ),
    )


def flexitank_discharged_grams_exceed_loaded(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    discharged = _summed(
        engine,
        actor,
        "flexitank_discharge_record",
        "flexitank_shipment",
        "discharged_grams",
        ("discharged", "heel_measured"),
    )
    loaded = _summed(
        engine,
        actor,
        "flexitank_loading_record",
        "flexitank_shipment",
        "loaded_grams",
        ("loaded", "sealed"),
    )
    return [
        _finding(
            "flexitank-discharged-grams-exceed-loaded",
            "flexitank_shipment",
            parent_id,
            f"discharged {total}g against {loaded.get(parent_id, 0)}g loaded",
        )
        for parent_id, total in discharged.items()
        if total > loaded.get(parent_id, 0)
    ]


def frozen_meat_affected_cartons_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="frozen-meat-affected-cartons-exceed-consignment",
        entity="frozen_meat_consignment",
        states=("loaded", "in_transit", "delivered"),
        field="carton_count",
        accounted=_summed(
            engine,
            actor,
            "frozen_meat_temperature_excursion",
            "frozen_meat_consignment",
            "affected_cartons",
            ("failed", "condemned"),
        ),
        exceeds=True,
        detail=lambda total, declared: (
            f"excursions affected {total} cartons of {declared} consigned"
        ),
    )


def general_average_contribution_bp_exceeds_full(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    assessed = _summed(
        engine,
        actor,
        "general_average_contribution",
        "general_average_case",
        "contribution_bp",
        ("assessed", "invoiced", "paid", "overdue"),
    )
    return [
        _finding(
            "general-average-contribution-bp-exceeds-full",
            "general_average_case",
            parent_id,
            f"assessed contributions total {total}bp over a full {FULL_BP}bp apportionment",
        )
        for parent_id, total in assessed.items()
        if total > FULL_BP
    ]


def stone_stored_crates_exceed_consignment(
    engine: Engine, actor: str, today: date
) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="stone-stored-crates-exceed-consignment",
        entity="stone_consignment",
        states=("loaded", "in_transit", "delivered"),
        field="crate_count",
        accounted=_summed(
            engine,
            actor,
            "stone_warehouse_receipt",
            "stone_consignment",
            "crate_count",
            ("received", "stored", "released"),
        ),
        exceeds=True,
        detail=lambda total, declared: f"stored {total} crates against {declared} consigned",
    )


def nickel_packed_drums_short(engine: Engine, actor: str, today: date) -> list[dict[str, Any]]:
    return _compare(
        engine,
        actor,
        name="nickel-packed-drums-short",
        entity="nickel_consignment",
        states=("delivered",),
        field="drum_count",
        accounted=_summed(
            engine,
            actor,
            "nickel_drum_pack",
            "nickel_consignment",
            "drum_count",
            ("packed", "despatched", "delivered"),
        ),
        exceeds=False,
        detail=lambda total, declared: f"packed {total} of {declared} drums",
    )


REGISTRY: dict[str, CheckFunc] = {
    "farm-machinery-delivered-units-exceed-consignment": (
        farm_machinery_delivered_units_exceed_consignment
    ),
    "clinical-trial-depot-pallets-exceed-shippers": clinical_trial_depot_pallets_exceed_shippers,
    "edible-oil-allocated-grams-exceed-parcel": edible_oil_allocated_grams_exceed_parcel,
    "flexitank-discharged-grams-exceed-loaded": flexitank_discharged_grams_exceed_loaded,
    "frozen-meat-affected-cartons-exceed-consignment": (
        frozen_meat_affected_cartons_exceed_consignment
    ),
    "general-average-contribution-bp-exceeds-full": general_average_contribution_bp_exceeds_full,
    "stone-stored-crates-exceed-consignment": stone_stored_crates_exceed_consignment,
    "nickel-packed-drums-short": nickel_packed_drums_short,
}
