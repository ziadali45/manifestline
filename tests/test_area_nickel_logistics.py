"""Outcome tests for the nickel_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_nickel_logistics import (
    nickel_logistics_bundle_costs,
    nickel_logistics_by_product_form,
    nickel_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("nickel_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_nickel_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_nickel_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "nickel_consignment",
        {
            "reference": "NIC-310-R1",
            "product_form": "cathode",
            "purity_grade": "class_one",
            "freight_cents": 1875000,
        },
        {
            "reference": "NIC-310-R2",
            "product_form": "briquette",
            "purity_grade": "class_one",
            "freight_cents": 920000,
        },
    )
    child = seed(
        "nickel_cathode_bundle",
        nickel_consignment=pid,
        code="NCB-18-R1",
        bundle_form="full_plate",
        plate_count=42,
        bundle_cents=394000,
    )
    engine.transition(ACTOR, "nickel_cathode_bundle", child["id"], "weighed")
    engine.transition(ACTOR, "nickel_cathode_bundle", child["id"], "shipped")
    seed(
        "nickel_assay_certificate",
        nickel_consignment=pid,
        code="NAC-27-R1",
        assay_cents=72000,
    )
    assert nickel_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "nickel_cathode_bundle_by_bundle_form": {"full_plate": 1},
        "nickel_assay_certificate_by_state": {"sampled": 1},
    }
    assert nickel_logistics_by_product_form(engine, ACTOR) == {
        "freight_cents_by_product_form": {"cathode": 1875000},
        "freight_total_cents": 2795000,
        "freight_known": 2,
    }
    assert nickel_logistics_bundle_costs(engine, ACTOR) == {
        "shipped_nickel_cathode_bundle_totals": {
            "bundle_cents": 394000,
            "plate_count": 42,
        },
        "assay_cents_by_state": {"sampled": 72000},
    }
