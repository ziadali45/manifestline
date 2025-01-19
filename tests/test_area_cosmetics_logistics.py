"""Outcome tests for the cosmetics_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cosmetics_logistics import (
    cosmetics_logistics_by_product_family,
    cosmetics_logistics_pipeline,
    cosmetics_logistics_sample_kit_costs,
)

BEHAVIOUR_CASES = (
    (
        "cosmetics_consignment",
        "delivered>packed",
        {
            "reference": "COS-320",
            "product_family": "skincare",
            "temperature_class": "cool",
            "carton_count": 420,
            "freight_cents": 1325000,
            "ship_on": "2027-09-08",
        },
    ),
    (
        "cosmetics_expiry_check",
        "passed>checked",
        {
            "code": "CEC-14",
            "warehouse_name": "Eastvale beauty hub",
            "batch_count": 58,
            "near_expiry_count": 6,
            "check_cents": 89000,
            "checked_on": "2027-09-06",
        },
    ),
    (
        "cosmetics_sample_kit",
        "returned>packed",
        {
            "code": "CSK-47",
            "campaign_name": "Autumn glow launch",
            "kit_count": 2400,
            "sample_count": 9600,
            "kit_cents": 288000,
            "packed_on": "2027-09-07",
        },
    ),
    (
        "cosmetics_hazmat_declaration",
        "accepted>declared",
        {
            "code": "CHD-29",
            "hazard_kind": "aerosol",
            "aerosol_count": 1800,
            "flammable_bp": 4200,
            "declaration_cents": 64000,
            "declared_on": "2027-09-05",
        },
    ),
    (
        "cosmetics_fragile_packing",
        "damaged>packed",
        {
            "code": "CFP-51",
            "glass_jar_count": 720,
            "cushion_mm": 25,
            "packing_cents": 104000,
            "packed_on": "2027-09-07",
        },
    ),
    (
        "cosmetics_label_compliance",
        "approved>reviewed",
        {
            "code": "CLC-76",
            "market": "eu",
            "label_count": 15000,
            "language_count": 9,
            "review_cents": 121000,
            "reviewed_on": "2027-09-04",
        },
    ),
    (
        "cosmetics_return_inspection",
        "credited>inspected",
        {
            "code": "CRI-33",
            "reason": "damaged",
            "returned_count": 143,
            "opened_count": 31,
            "handling_cents": 57000,
            "received_on": "2027-09-09",
        },
    ),
    (
        "cosmetics_temperature_excursion",
        "closed>assessed",
        {
            "code": "CTE-68",
            "storage_zone": "Zone C cool room",
            "affected_count": 96,
            "excursion_bp": 850,
            "assessment_cents": 73000,
            "detected_on": "2027-09-10",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cosmetics_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cosmetics_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cosmetics_consignment",
        {
            "reference": "COS-320-R1",
            "product_family": "skincare",
            "temperature_class": "cool",
            "freight_cents": 1325000,
        },
        {
            "reference": "COS-320-R2",
            "product_family": "fragrance",
            "temperature_class": "cool",
            "freight_cents": 517000,
        },
    )
    child = seed(
        "cosmetics_sample_kit",
        cosmetics_consignment=pid,
        code="CSK-47-R1",
        campaign_name="Autumn glow launch",
        kit_count=2400,
        kit_cents=288000,
    )
    engine.transition(ACTOR, "cosmetics_sample_kit", child["id"], "packed")
    engine.transition(ACTOR, "cosmetics_sample_kit", child["id"], "shipped")
    seed(
        "cosmetics_expiry_check",
        cosmetics_consignment=pid,
        code="CEC-14-R1",
        warehouse_name="Eastvale beauty hub",
        check_cents=89000,
    )
    assert cosmetics_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "cosmetics_sample_kit_by_campaign_name": {"Autumn glow launch": 1},
        "cosmetics_expiry_check_by_state": {"scheduled": 1},
    }
    assert cosmetics_logistics_by_product_family(engine, ACTOR) == {
        "freight_cents_by_product_family": {"skincare": 1325000},
        "freight_total_cents": 1842000,
        "freight_known": 2,
    }
    assert cosmetics_logistics_sample_kit_costs(engine, ACTOR) == {
        "shipped_cosmetics_sample_kit_totals": {
            "kit_cents": 288000,
            "kit_count": 2400,
        },
        "check_cents_by_state": {"scheduled": 89000},
    }
