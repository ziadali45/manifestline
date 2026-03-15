"""Outcome tests for the clinical_trial_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_clinical_trial_logistics import (
    clinical_trial_logistics_by_material_kind,
    clinical_trial_logistics_pipeline,
    clinical_trial_logistics_return_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("clinical_trial_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_clinical_trial_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_clinical_trial_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "clinical_trial_shipment",
        {
            "reference": "CTL-734-R1",
            "material_kind": "investigational_product",
            "temperature_band": "refrigerated",
            "freight_cents": 2860000,
        },
        {
            "reference": "CTL-734-R2",
            "material_kind": "lab_kit",
            "temperature_band": "refrigerated",
            "freight_cents": 1180000,
        },
    )
    child = seed(
        "clinical_trial_return_shipment",
        clinical_trial_shipment=pid,
        code="CTRS-52-R1",
        return_kind="unused_product",
        shipper_count=9,
        return_cents=87000,
    )
    engine.transition(ACTOR, "clinical_trial_return_shipment", child["id"], "collected")
    engine.transition(ACTOR, "clinical_trial_return_shipment", child["id"], "in_transit")
    engine.transition(ACTOR, "clinical_trial_return_shipment", child["id"], "received")
    engine.transition(ACTOR, "clinical_trial_return_shipment", child["id"], "destroyed")
    seed(
        "clinical_trial_temperature_excursion",
        clinical_trial_shipment=pid,
        code="CTTE-25-R1",
        assessment_cents=67000,
    )
    assert clinical_trial_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "clinical_trial_return_shipment_by_return_kind": {"unused_product": 1},
        "clinical_trial_temperature_excursion_by_state": {"detected": 1},
    }
    assert clinical_trial_logistics_by_material_kind(engine, ACTOR) == {
        "freight_cents_by_material_kind": {"investigational_product": 2860000},
        "freight_total_cents": 4040000,
        "freight_known": 2,
    }
    assert clinical_trial_logistics_return_costs(engine, ACTOR) == {
        "destroyed_clinical_trial_return_shipment_totals": {
            "return_cents": 87000,
            "shipper_count": 9,
        },
        "assessment_cents_by_state": {"detected": 67000},
    }
