"""Child lifecycles, required fields and illegal moves for bulk cargo.

Rows name each consignment and child entity with distinct field
values, a main walk, a branch walk (rejection, failure retry,
damage or cancellation) and the first illegal target.
"""

from __future__ import annotations

import itertools
from typing import Any

import pytest

from commodity_rows import BULK_CARGO_ROWS
from conftest import ACTOR, make, payload_for
from manifestline import catalog
from manifestline.engine import Engine
from manifestline.errors import DomainError

# (entity, overrides, main walk, branch walk, illegal first move)
ROWS: list[tuple[Any, ...]] = [
    (
        "bauxite_consignment",
        {
            "reference": "BAU-707",
            "ore_kind": "boehmitic",
            "load_kind": "barge",
            "freight_cents": 96_859,
        },
        ("washed", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "bauxite_mine_lot",
        {"code": "BAU-714", "pit_name": "Bauxite Mine Lot 714", "barge_count": 336},
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "bauxite_washing_run",
        {"code": "BAU-721", "washer_name": "Bauxite Washing Run 721", "washed_grams": 721_002_163},
        ("washing", "scrubbed", "dewatered"),
        ("washing", "failed", "queued", "washing"),
        "failed",
    ),
    (
        "bauxite_alumina_assay",
        {"code": "BAU-728", "available_alumina_bp": 1728},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "bauxite_beneficiation_run",
        {"code": "BAU-735", "process_kind": "hydrocyclone", "cyclone_count": 357},
        ("beneficiating", "classified", "ready"),
        ("beneficiating", "failed", "planned", "beneficiating"),
        "failed",
    ),
    (
        "bauxite_export_certificate",
        {"code": "BAU-742", "certificate_kind": "radiation", "hold_count": 364},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "bauxite_port_receipt",
        {"code": "BAU-749", "terminal_name": "Bauxite Port Receipt 749", "storage_cents": 102_613},
        ("received", "stored", "released"),
        ("received", "contaminated", "stored", "released"),
        "contaminated",
    ),
    (
        "bauxite_barge_loading_order",
        {"code": "BAU-756", "barge_count": 378},
        ("berthed", "filled", "trimmed", "despatched"),
        ("cancelled",),
        "despatched",
    ),
    (
        "alumina_consignment",
        {
            "reference": "ALU-763",
            "grade_kind": "calcined",
            "pack_kind": "big_bag",
            "freight_cents": 104_531,
        },
        ("bagged", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "alumina_refinery_lot",
        {"code": "ALU-770", "refinery_name": "Alumina Refinery Lot 770", "lot_cents": 105_490},
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "alumina_calcination_run",
        {"code": "ALU-777", "kiln_name": "Alumina Calcination Run 777", "kiln_count": 399},
        ("heating", "calcined", "cooled"),
        ("heating", "failed", "queued", "heating"),
        "failed",
    ),
    (
        "alumina_purity_assay",
        {"code": "ALU-784", "alumina_purity_bp": 1784},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "alumina_milling_run",
        {"code": "ALU-791", "mill_kind": "roller_mill", "milling_cents": 108_367},
        ("milling", "classified", "bagged"),
        ("milling", "failed", "planned", "milling"),
        "failed",
    ),
    (
        "alumina_quality_certificate",
        {"code": "ALU-798", "certificate_kind": "moisture", "silo_count": 31},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "alumina_silo_receipt",
        {
            "code": "ALU-805",
            "silo_name": "Alumina Silo Receipt 805",
            "stored_alumina_grams": 805_002_415,
        },
        ("received", "stored", "released"),
        ("received", "moisture_damaged", "stored", "released"),
        "moisture_damaged",
    ),
    (
        "alumina_bagging_order",
        {"code": "ALU-812", "bagging_cents": 111_244},
        ("filled", "sealed", "palletised", "despatched"),
        ("cancelled",),
        "despatched",
    ),
    (
        "urea_consignment",
        {
            "reference": "URE-819",
            "grade_kind": "granular",
            "pack_kind": "big_bag",
            "freight_cents": 112_203,
        },
        ("conditioned", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "urea_plant_lot",
        {"code": "URE-826", "plant_name": "Urea Plant Lot 826", "urea_grams": 826_002_478},
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "urea_granulation_run",
        {
            "code": "URE-833",
            "granulator_name": "Urea Granulation Run 833",
            "granulation_cents": 114_121,
        },
        ("granulating", "screened", "cooled"),
        ("granulating", "failed", "queued", "granulating"),
        "failed",
    ),
    (
        "urea_nitrogen_assay",
        {"code": "URE-840", "nitrogen_bp": 1840},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "urea_anticaking_run",
        {"code": "URE-847", "coating_kind": "wax", "coated_grams": 847_002_541},
        ("coating", "cured", "bagged"),
        ("coating", "failed", "planned", "coating"),
        "failed",
    ),
    (
        "urea_export_certificate",
        {"code": "URE-854", "certificate_kind": "moisture", "warehouse_count": 87},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "urea_warehouse_receipt",
        {"code": "URE-861", "warehouse_name": "Urea Warehouse Receipt 861", "pallet_count": 94},
        ("received", "stored", "released"),
        ("received", "damaged", "stored", "released"),
        "damaged",
    ),
    (
        "urea_palletising_order",
        {"code": "URE-868", "packed_urea_grams": 868_002_604},
        ("stacked", "wrapped", "labelled", "despatched"),
        ("cancelled",),
        "despatched",
    ),
    (
        "sulphur_consignment",
        {
            "reference": "SUL-875",
            "form_kind": "prilled",
            "pack_kind": "big_bag",
            "freight_cents": 119_875,
        },
        ("formed", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "sulphur_recovery_lot",
        {"code": "SUL-882", "recovery_unit_name": "Sulphur Recovery Lot 882", "hopper_count": 115},
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "sulphur_forming_run",
        {"code": "SUL-889", "former_name": "Sulphur Forming Run 889", "formed_grams": 889_002_667},
        ("forming", "prilled", "cooled"),
        ("forming", "failed", "queued", "forming"),
        "failed",
    ),
    (
        "sulphur_purity_assay",
        {"code": "SUL-896", "sulphur_purity_bp": 1896},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "sulphur_degassing_run",
        {"code": "SUL-903", "degassing_kind": "nitrogen_sparge", "sparger_count": 136},
        ("degassing", "tested", "cleared"),
        ("degassing", "failed", "planned", "degassing"),
        "failed",
    ),
    (
        "sulphur_hazard_certificate",
        {"code": "SUL-910", "certificate_kind": "moisture", "pit_count": 143},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "sulphur_yard_receipt",
        {"code": "SUL-917", "yard_name": "Sulphur Yard Receipt 917", "storage_cents": 125_629},
        ("received", "stored", "released"),
        ("received", "contaminated", "stored", "released"),
        "contaminated",
    ),
    (
        "sulphur_hopper_loading_order",
        {"code": "SUL-924", "hopper_count": 157},
        ("spotted", "filled", "sealed", "despatched"),
        ("cancelled",),
        "despatched",
    ),
    (
        "bitumen_consignment",
        {
            "reference": "BIT-931",
            "grade_kind": "oxidised",
            "pack_kind": "drum",
            "freight_cents": 127_547,
        },
        ("heated", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "bitumen_refinery_lot",
        {"code": "BIT-938", "refinery_name": "Bitumen Refinery Lot 938", "lot_cents": 128_506},
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "bitumen_heating_run",
        {"code": "BIT-945", "heater_name": "Bitumen Heating Run 945", "heater_count": 178},
        ("heating", "held", "ready"),
        ("heating", "failed", "queued", "heating"),
        "failed",
    ),
    (
        "bitumen_penetration_assay",
        {"code": "BIT-952", "penetration_index_bp": 1952},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "bitumen_modification_run",
        {"code": "BIT-959", "modifier_kind": "eva", "modification_cents": 131_383},
        ("modifying", "milled", "stabilised"),
        ("modifying", "failed", "planned", "modifying"),
        "failed",
    ),
    (
        "bitumen_quality_certificate",
        {"code": "BIT-966", "certificate_kind": "flash_point", "tank_count": 199},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "bitumen_tank_receipt",
        {
            "code": "BIT-973",
            "tank_farm_name": "Bitumen Tank Receipt 973",
            "stored_bitumen_grams": 973_002_919,
        },
        ("received", "stored", "released"),
        ("received", "contaminated", "stored", "released"),
        "contaminated",
    ),
    (
        "bitumen_drum_filling_order",
        {"code": "BIT-980", "filling_cents": 134_260},
        ("staged", "filled", "sealed", "despatched"),
        ("cancelled",),
        "despatched",
    ),
    (
        "ethanol_consignment",
        {
            "reference": "ETH-987",
            "grade_kind": "denatured",
            "pack_kind": "iso_tank",
            "freight_cents": 135_219,
        },
        ("denatured", "shipped", "delivered"),
        ("cancelled",),
        "delivered",
    ),
    (
        "ethanol_distillery_lot",
        {
            "code": "ETH-994",
            "distillery_name": "Ethanol Distillery Lot 994",
            "ethanol_grams": 994_002_982,
        },
        ("graded", "accepted"),
        ("rejected",),
        "accepted",
    ),
    (
        "ethanol_dehydration_run",
        {
            "code": "ETH-1001",
            "sieve_name": "Ethanol Dehydration Run 1001",
            "dehydration_cents": 137_137,
        },
        ("dehydrating", "polished", "ready"),
        ("dehydrating", "failed", "queued", "dehydrating"),
        "failed",
    ),
    (
        "ethanol_purity_assay",
        {"code": "ETH-1008", "ethanol_purity_bp": 2008},
        ("assayed", "passed"),
        ("assayed", "failed", "retested", "failed"),
        "retested",
    ),
    (
        "ethanol_denaturing_run",
        {"code": "ETH-1015", "denaturant_kind": "methanol", "denatured_grams": 1_015_003_045},
        ("denaturing", "blended", "verified"),
        ("denaturing", "failed", "planned", "denaturing"),
        "failed",
    ),
    (
        "ethanol_excise_certificate",
        {"code": "ETH-1022", "certificate_kind": "purity", "bond_count": 255},
        ("declared", "verified"),
        ("declared", "rejected"),
        "rejected",
    ),
    (
        "ethanol_tank_farm_receipt",
        {"code": "ETH-1029", "tank_farm_name": "Ethanol Tank Farm Receipt 1029", "tank_count": 262},
        ("received", "stored", "released"),
        ("received", "contaminated", "stored", "released"),
        "contaminated",
    ),
    (
        "ethanol_tank_loading_order",
        {"code": "ETH-1036", "loaded_ethanol_grams": 1_036_003_108},
        ("berthed", "filled", "sealed", "despatched"),
        ("cancelled",),
        "despatched",
    ),
]

# (entity, field, value, code, message): one bad value per area pair
BAD_VALUES = [
    (
        "bauxite_consignment",
        "ore_kind",
        "anthracitic",
        "bad_value",
        "bauxite_consignment.ore_kind must be one of gibbsitic, boehmitic, diasporic, lateritic",
    ),
    (
        "bauxite_mine_lot",
        "barge_count",
        -3,
        "bad_value",
        "bauxite_mine_lot.barge_count must be >= 0",
    ),
    (
        "alumina_consignment",
        "bag_count",
        12.5,
        "bad_value",
        "alumina_consignment.bag_count must be an integer",
    ),
    (
        "alumina_silo_receipt",
        "silo_name",
        "   ",
        "bad_value",
        "alumina_silo_receipt.silo_name must be non-blank text",
    ),
    (
        "urea_consignment",
        "ship_on",
        "18/10/2029",
        "bad_value",
        "ship_on must be an ISO date: '18/10/2029'",
    ),
    (
        "urea_plant_lot",
        "urea_consignment",
        "urea_consignment-999999",
        "unknown_reference",
        "urea_consignment 'urea_consignment-999999' does not exist",
    ),
    (
        "sulphur_consignment",
        "form_kind",
        "powdered",
        "bad_value",
        "sulphur_consignment.form_kind must be one of prilled, granular, molten, block, pastille",
    ),
    (
        "sulphur_yard_receipt",
        "hopper_count",
        -8,
        "bad_value",
        "sulphur_yard_receipt.hopper_count must be >= 0",
    ),
    (
        "bitumen_consignment",
        "drum_count",
        -21,
        "bad_value",
        "bitumen_consignment.drum_count must be >= 0",
    ),
    (
        "bitumen_tank_receipt",
        "tank_farm_name",
        "",
        "bad_value",
        "bitumen_tank_receipt.tank_farm_name must be non-blank text",
    ),
    (
        "ethanol_consignment",
        "pack_kind",
        "barrel",
        "bad_value",
        "ethanol_consignment.pack_kind must be one of bulk_tanker, iso_tank, drum, ibc",
    ),
    (
        "ethanol_distillery_lot",
        "ethanol_grams",
        -44,
        "bad_value",
        "ethanol_distillery_lot.ethanol_grams must be >= 0",
    ),
]


_PARENT_COUNTER = itertools.count(1)


def _seed(
    engine: Engine, entity: str, parent: str | None, overrides: dict[str, Any]
) -> dict[str, Any]:
    fields = dict(overrides)
    if parent is not None:
        row = dict(BULK_CARGO_ROWS[parent])
        row["reference"] += f"-L{next(_PARENT_COUNTER)}"
        fields[parent] = make(engine, parent, **row)["id"]
    return make(engine, entity, **fields)


def _walk(engine: Engine, entity: str, row: dict[str, Any], targets: tuple[str, ...]) -> None:
    for target in targets:
        moved = engine.transition(ACTOR, entity, row["id"], target)
        assert moved["state"] == target


def _illegal(engine: Engine, entity: str, row: dict[str, Any], source: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, row["id"], target)
    assert caught.value.code == "invalid_transition"
    assert caught.value.message == f"{entity} cannot move {source} -> {target}"


@pytest.mark.parametrize("row", ROWS, ids=[row[0] for row in ROWS])
def test_child_lifecycle_and_required_fields(engine: Engine, row) -> None:
    entity, overrides, main, branch, illegal = row
    parent = None if entity.endswith("_consignment") else (f"{entity.split('_')[0]}_consignment")
    for field in catalog.entity(entity).fields:
        if not field.required:
            continue
        payload = payload_for(engine, entity, **overrides)
        payload.pop(field.name)
        with pytest.raises(DomainError) as caught:
            engine.create(ACTOR, entity, payload)
        assert caught.value.code == "missing_field"
        assert caught.value.message == f"{entity}.{field.name} is required"
    row_main = _seed(engine, entity, parent, overrides)
    for name, value in overrides.items():
        assert row_main[name] == value
    initial = row_main["state"]
    _illegal(engine, entity, row_main, initial, illegal)
    _walk(engine, entity, row_main, main)
    _illegal(engine, entity, row_main, main[-1], initial)
    assert engine.get(ACTOR, entity, row_main["id"])["state"] == main[-1]
    branch_overrides = {
        key: value + "-B" if key in ("reference", "code") else value
        for key, value in overrides.items()
    }
    row_branch = _seed(engine, entity, parent, branch_overrides)
    _walk(engine, entity, row_branch, branch)
    listed = {item["id"] for item in engine.list_rows(ACTOR, entity)}
    assert {row_main["id"], row_branch["id"]} <= listed
    by_state = engine.group_count(ACTOR, entity, "state")
    assert by_state[main[-1]] >= 1 and by_state[branch[-1]] >= 1


@pytest.mark.parametrize(
    ("entity", "field", "value", "code", "message"),
    BAD_VALUES,
    ids=[f"{row[0]}-{row[1]}" for row in BAD_VALUES],
)
def test_bad_field_values_refused(engine: Engine, entity, field, value, code, message) -> None:
    payload = payload_for(engine, entity)
    payload[field] = value
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, entity, payload)
    assert caught.value.code == code
    assert caught.value.message == message


def test_unknown_state_refused_for_each_consignment(engine: Engine) -> None:
    for parent, row in BULK_CARGO_ROWS.items():
        seeded = make(engine, parent, **row)
        with pytest.raises(DomainError) as caught:
            engine.transition(ACTOR, parent, seeded["id"], "teleported")
        assert caught.value.message == (f"{parent} has no state 'teleported'")
