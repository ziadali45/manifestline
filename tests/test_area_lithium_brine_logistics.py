"""Outcome tests for the lithium_brine_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_lithium_brine_logistics import (
    lithium_brine_logistics_by_brine_kind,
    lithium_brine_logistics_lithium_carbonate_lot_costs,
    lithium_brine_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "lithium_brine_consignment",
        "delivered>pumped",
        {
            "reference": "LIB-241",
            "brine_kind": "salar",
            "product_form": "carbonate",
            "tanker_count": 18,
            "freight_cents": 1485000,
            "ship_on": "2028-11-06",
        },
    ),
    (
        "lithium_carbonate_lot",
        "shipped>palletised",
        {
            "code": "LCL-11",
            "plant_name": "Salar carbonate plant",
            "bag_count": 640,
            "lot_weight_grams": 16000000,
            "lot_cents": 312000,
            "packed_on": "2028-11-02",
        },
    ),
    (
        "lithium_brine_assay_certificate",
        "retested>assayed",
        {
            "code": "LBAC-19",
            "lithium_grade_bp": 610,
            "impurity_bp": 840,
            "sample_count": 24,
            "test_cents": 88000,
            "tested_on": "2028-10-29",
        },
    ),
    (
        "lithium_evaporation_pond_batch",
        "harvested>evaporating",
        {
            "code": "LEPB-27",
            "pond_stage": "secondary",
            "evaporation_method": "solar",
            "brine_source": "salar",
            "pond_count": 42,
            "brine_grams": 920000000,
            "evaporation_cents": 196000,
            "started_on": "2028-08-14",
        },
    ),
    (
        "lithium_hydroxide_conversion_run",
        "failed>converting",
        {
            "code": "LHCR-35",
            "converter_name": "Antofagasta conversion works",
            "feed_grams": 24000000,
            "output_grams": 19800000,
            "conversion_cents": 264000,
            "run_on": "2028-11-09",
        },
    ),
    (
        "lithium_export_permit_declaration",
        "rejected>submitted",
        {
            "code": "LEPD-43",
            "permit_kind": "strategic",
            "shipment_count": 6,
            "declaration_cents": 47000,
            "declared_on": "2028-10-31",
        },
    ),
    (
        "lithium_brine_tank_receipt",
        "contaminated>received",
        {
            "code": "LBTR-51",
            "terminal_name": "Mejillones brine terminal",
            "tank_count": 9,
            "stored_grams": 450000000,
            "storage_cents": 121000,
            "received_on": "2028-11-04",
        },
    ),
    (
        "lithium_isotank_loading_order",
        "despatched>filled",
        {
            "code": "LILO-59",
            "container_count": 36,
            "loaded_grams": 864000000,
            "loading_cents": 158000,
            "ordered_on": "2028-11-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_lithium_brine_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_lithium_brine_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lithium_brine_consignment",
        {
            "reference": "LIB-241-R1",
            "brine_kind": "salar",
            "product_form": "carbonate",
            "freight_cents": 1485000,
        },
        {
            "reference": "LIB-242-R2",
            "brine_kind": "geothermal",
            "product_form": "carbonate",
            "freight_cents": 975000,
        },
    )
    child = seed(
        "lithium_carbonate_lot",
        lithium_brine_consignment=pid,
        code="LCL-11-R1",
        plant_name="Salar carbonate plant",
        bag_count=640,
        lot_cents=312000,
    )
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "palletised")
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "loaded")
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "shipped")
    seed(
        "lithium_brine_assay_certificate",
        lithium_brine_consignment=pid,
        code="LBAC-19-R1",
        test_cents=88000,
    )
    assert lithium_brine_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"nominated": 1, "cancelled": 1},
        "lithium_carbonate_lot_by_plant_name": {"Salar carbonate plant": 1},
        "lithium_brine_assay_certificate_by_state": {"sampled": 1},
    }
    assert lithium_brine_logistics_by_brine_kind(engine, ACTOR) == {
        "freight_cents_by_brine_kind": {"salar": 1485000},
        "freight_total_cents": 2460000,
        "freight_known": 2,
    }
    assert lithium_brine_logistics_lithium_carbonate_lot_costs(engine, ACTOR) == {
        "shipped_lithium_carbonate_lot_totals": {
            "lot_cents": 312000,
            "bag_count": 640,
        },
        "test_cents_by_state": {"sampled": 88000},
    }
