"""Outcome tests for the clinical_trial_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_clinical_trial_logistics import (
    clinical_trial_logistics_by_material_kind,
    clinical_trial_logistics_pipeline,
    clinical_trial_logistics_return_costs,
)

BEHAVIOUR_CASES = (
    (
        "clinical_trial_shipment",
        "delivered>packed",
        {
            "reference": "CTL-734",
            "material_kind": "investigational_product",
            "temperature_band": "refrigerated",
            "shipper_count": 64,
            "freight_cents": 2860000,
            "ship_on": "2029-02-05",
        },
    ),
    (
        "clinical_trial_kit_pack",
        "despatched>labelled",
        {
            "code": "CTKP-16",
            "kit_count": 320,
            "pack_weight_grams": 96000000,
            "blinded": True,
            "packing_cents": 214000,
            "packed_on": "2029-02-02",
        },
    ),
    (
        "clinical_trial_temperature_excursion",
        "quarantined>assessed",
        {
            "code": "CTTE-25",
            "peak_temp_c": 11,
            "excursion_hours": 4,
            "affected_kits": 18,
            "assessment_cents": 67000,
            "detected_on": "2029-02-08",
        },
    ),
    (
        "clinical_trial_depot_receipt",
        "damaged>received",
        {
            "code": "CTDR-34",
            "depot_name": "Regional trial depot",
            "pallet_count": 12,
            "stored_weight_grams": 384000000,
            "storage_cents": 132000,
            "received_on": "2029-02-09",
        },
    ),
    (
        "clinical_trial_site_delivery",
        "refused>despatched",
        {
            "code": "CTSD-43",
            "site_name": "University hospital site seven",
            "kit_count": 40,
            "delivery_cents": 98000,
            "delivered_on": "2029-02-12",
        },
    ),
    (
        "clinical_trial_return_shipment",
        "destroyed>collected",
        {
            "code": "CTRS-52",
            "return_kind": "unused_product",
            "shipper_count": 9,
            "return_cents": 87000,
            "collected_on": "2029-05-14",
        },
    ),
    (
        "clinical_trial_import_licence",
        "rejected>reviewed",
        {
            "code": "CTIL-61",
            "destination_country": "Germany",
            "licence_cents": 54000,
            "issued_on": "2029-01-28",
        },
    ),
    (
        "clinical_trial_chain_of_custody",
        "disputed>signed",
        {"code": "CTCC-70", "handoff_count": 7, "custody_cents": 26000, "opened_on": "2029-02-05"},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
