"""Outcome tests for the edible_oil_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_edible_oil_logistics import (
    edible_oil_logistics_by_oil_kind,
    edible_oil_logistics_heating_costs,
    edible_oil_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "edible_oil_shipment",
        "discharged>pumped",
        {
            "reference": "EDO-214",
            "oil_kind": "sunflower",
            "parcel_form": "bulk_tanker",
            "parcel_grams": 12500000000,
            "freight_cents": 3420000,
            "load_on": "2027-11-08",
        },
    ),
    (
        "edible_oil_tank_survey",
        "cleaned>surveyed",
        {
            "code": "ETS-16",
            "tank_name": "Port tank seven",
            "previous_cargo": "Crude degummed soybean oil",
            "residue_bp": 12,
            "survey_cents": 88000,
            "surveyed_on": "2027-11-06",
        },
    ),
    (
        "edible_oil_quality_certificate",
        "retested>analysed",
        {
            "code": "EQC-29",
            "free_fatty_acid_bp": 84,
            "moisture_bp": 18,
            "peroxide_value": 3,
            "certificate_cents": 64000,
            "sampled_on": "2027-11-07",
        },
    ),
    (
        "edible_oil_heating_order",
        "completed>heating",
        {
            "code": "EHO-38",
            "heating_medium": "steam_coil",
            "target_temp_c": 42,
            "heating_hours": 36,
            "heating_cents": 176000,
            "ordered_on": "2027-11-05",
        },
    ),
    (
        "edible_oil_shore_tank_allocation",
        "overfilled>receiving",
        {
            "code": "ESA-47",
            "terminal_name": "South quay oil terminal",
            "allocated_grams": 12500000000,
            "ullage_mm": 1840,
            "storage_cents": 231000,
            "allocated_on": "2027-11-09",
        },
    ),
    (
        "edible_oil_flexitank_loading",
        "sealed>loading",
        {
            "code": "EFL-55",
            "container_count": 18,
            "loaded_grams": 432000000,
            "valve_checked": True,
            "loading_cents": 119000,
            "loaded_on": "2027-11-08",
        },
    ),
    (
        "edible_oil_blending_batch",
        "failed>blending",
        {
            "code": "EBB-63",
            "blend_name": "Frying blend forty sixty",
            "component_count": 3,
            "batch_grams": 2100000000,
            "blending_cents": 154000,
            "blended_on": "2027-11-10",
        },
    ),
    (
        "edible_oil_sustainability_declaration",
        "rejected>verified",
        {
            "code": "ESD-71",
            "scheme": "iscc",
            "certified_share_bp": 8600,
            "declaration_cents": 47000,
            "issued_on": "2027-11-07",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_edible_oil_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_edible_oil_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "edible_oil_shipment",
        {
            "reference": "EDO-214-R1",
            "oil_kind": "sunflower",
            "parcel_form": "bulk_tanker",
            "freight_cents": 3420000,
        },
        {
            "reference": "EDO-214-R2",
            "oil_kind": "palm",
            "parcel_form": "bulk_tanker",
            "freight_cents": 1980000,
        },
    )
    child = seed(
        "edible_oil_heating_order",
        edible_oil_shipment=pid,
        code="EHO-38-R1",
        heating_medium="steam_coil",
        heating_hours=36,
        heating_cents=176000,
    )
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "heating")
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "at_temperature")
    engine.transition(ACTOR, "edible_oil_heating_order", child["id"], "completed")
    seed(
        "edible_oil_quality_certificate",
        edible_oil_shipment=pid,
        code="EQC-29-R1",
        certificate_cents=64000,
    )
    assert edible_oil_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"contracted": 1, "cancelled": 1},
        "edible_oil_heating_order_by_heating_medium": {"steam_coil": 1},
        "edible_oil_quality_certificate_by_state": {"sampled": 1},
    }
    assert edible_oil_logistics_by_oil_kind(engine, ACTOR) == {
        "freight_cents_by_oil_kind": {"sunflower": 3420000},
        "freight_total_cents": 5400000,
        "freight_known": 2,
    }
    assert edible_oil_logistics_heating_costs(engine, ACTOR) == {
        "completed_edible_oil_heating_order_totals": {
            "heating_cents": 176000,
            "heating_hours": 36,
        },
        "certificate_cents_by_state": {"sampled": 64000},
    }
