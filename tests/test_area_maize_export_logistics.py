"""Outcome tests for the maize_export_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "maize_export_shipment",
        "cancelled>contracted",
        {
            "reference": 'MAI-775',
            "maize_kind": 'yellow',
            "grade_class": 'grade_two',
            "wagon_count": 420,
            "freight_cents": 2860000,
            "ship_on": '2030-08-21',
        },
    ),
    (
        "maize_elevator_lot",
        "rejected>received",
        {
            "code": 'MEL-27',
            "elevator_name": 'Dnipro maize elevator',
            "wagon_count": 420,
            "elevator_grams": 25200000000,
            "lot_cents": 1260000,
            "received_on": '2030-07-02',
        },
    ),
    (
        "maize_drying_batch",
        "failed>queued",
        {
            "code": 'MDB-38',
            "dryer_name": 'Poltava maize dryer',
            "batch_count": 34,
            "dried_grams": 24192000000,
            "drying_cents": 476000,
            "dried_on": '2030-07-13',
        },
    ),
    (
        "maize_quality_assay",
        "retested>sampled",
        {
            "code": 'MQA-49',
            "moisture_bp": 1380,
            "damaged_kernel_bp": 320,
            "sample_count": 52,
            "assay_cents": 69000,
            "tested_on": '2030-07-20',
        },
    ),
    (
        "maize_milling_run",
        "queued>failed",
        {
            "code": 'MMR-60',
            "grind_kind": 'grits',
            "mill_count": 4,
            "milled_grams": 22680000000,
            "milling_cents": 588000,
            "milled_on": '2030-07-29',
        },
    ),
    (
        "maize_export_declaration",
        "rejected>drafted",
        {
            "code": 'MED-71',
            "declaration_kind": 'phytosanitary',
            "farm_count": 96,
            "declaration_cents": 52000,
            "declared_on": '2030-08-05',
        },
    ),
    (
        "maize_silo_receipt",
        "damaged>expected",
        {
            "code": 'MSR-82',
            "silo_name": 'Odesa maize silo',
            "wagon_count": 420,
            "stored_weight_grams": 25200000000,
            "storage_cents": 336000,
            "received_on": '2030-08-11',
        },
    ),
    (
        "maize_loading_order",
        "cancelled>requested",
        {
            "code": 'MLO-93',
            "wagon_count": 420,
            "loaded_grams": 25200000000,
            "loading_cents": 294000,
            "ordered_on": '2030-08-16',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_maize_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
