"""Outcome tests for the solar_panel_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_solar_panel_logistics import (
    solar_panel_logistics_by_module_kind,
    solar_panel_logistics_inverter_crate_costs,
    solar_panel_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "solar_panel_consignment",
        "delivered>loaded",
        {
            "reference": "SOL-529",
            "module_kind": "bifacial",
            "pallet_count": 58,
            "module_count": 1856,
            "freight_cents": 2280000,
            "ship_on": "2028-06-05",
        },
    ),
    (
        "solar_panel_pallet_lot",
        "shipped>strapped",
        {
            "code": "SPPL-16",
            "module_count": 464,
            "lot_weight_grams": 139200000,
            "corner_protected": True,
            "lot_cents": 264000,
            "packed_on": "2028-06-02",
        },
    ),
    (
        "solar_panel_flash_test",
        "retested>tested",
        {
            "code": "SPFT-25",
            "rated_watts": 550,
            "measured_watts": 546,
            "sample_count": 24,
            "test_cents": 73000,
            "tested_on": "2028-06-01",
        },
    ),
    (
        "solar_panel_microcrack_inspection",
        "quarantined>imaged",
        {
            "code": "SPMI-34",
            "imaged_count": 464,
            "cracked_count": 3,
            "inspection_cents": 88000,
            "inspected_on": "2028-06-03",
        },
    ),
    (
        "solar_inverter_crate",
        "delivered>crated",
        {
            "code": "SIC-43",
            "inverter_kind": "string",
            "unit_count": 14,
            "crate_weight_grams": 98000000,
            "crating_cents": 117000,
            "packed_on": "2028-06-02",
        },
    ),
    (
        "solar_mounting_structure_bundle",
        "delivered>bundled",
        {
            "code": "SMSB-52",
            "structure_kind": "single_axis_tracker",
            "bundle_count": 26,
            "bundle_weight_grams": 312000000,
            "bundle_cents": 203000,
            "bundled_on": "2028-06-04",
        },
    ),
    (
        "solar_panel_warehouse_receipt",
        "damaged>received",
        {
            "code": "SPWR-61",
            "warehouse_name": "Renewables logistics hub",
            "pallet_count": 58,
            "stored_weight_grams": 556800000,
            "storage_cents": 109000,
            "received_on": "2028-06-06",
        },
    ),
    (
        "solar_panel_warranty_registration",
        "rejected>registered",
        {
            "code": "SPWRG-70",
            "serial_count": 1856,
            "warranty_years": 25,
            "registration_cents": 31000,
            "registered_on": "2028-06-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_solar_panel_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_solar_panel_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "solar_panel_consignment",
        {
            "reference": "SOL-529-R1",
            "module_kind": "bifacial",
            "freight_cents": 2280000,
        },
        {
            "reference": "SOL-529-R2",
            "module_kind": "monocrystalline",
            "freight_cents": 1760000,
        },
    )
    child = seed(
        "solar_inverter_crate",
        solar_panel_consignment=pid,
        code="SIC-43-R1",
        inverter_kind="string",
        unit_count=14,
        crating_cents=117000,
    )
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "crated")
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "despatched")
    engine.transition(ACTOR, "solar_inverter_crate", child["id"], "delivered")
    seed(
        "solar_panel_flash_test",
        solar_panel_consignment=pid,
        code="SPFT-25-R1",
        test_cents=73000,
    )
    assert solar_panel_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "solar_inverter_crate_by_inverter_kind": {"string": 1},
        "solar_panel_flash_test_by_state": {"queued": 1},
    }
    assert solar_panel_logistics_by_module_kind(engine, ACTOR) == {
        "freight_cents_by_module_kind": {"bifacial": 2280000},
        "freight_total_cents": 4040000,
        "freight_known": 2,
    }
    assert solar_panel_logistics_inverter_crate_costs(engine, ACTOR) == {
        "delivered_solar_inverter_crate_totals": {
            "crating_cents": 117000,
            "unit_count": 14,
        },
        "test_cents_by_state": {"queued": 73000},
    }
