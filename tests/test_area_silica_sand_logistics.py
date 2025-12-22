"""Outcome tests for the silica_sand_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "silica_sand_consignment",
        "delivered>washed",
        {
            "reference": "SIL-633",
            "sand_kind": "glass",
            "grade_kind": "fine",
            "bulk_bag_count": 880,
            "freight_cents": 8640000,
            "ship_on": "2029-08-27",
        },
    ),
    (
        "silica_sand_pit_lot",
        "dried>graded",
        {
            "code": "SILL-17",
            "pit_name": "Kings Lynn silica pit",
            "bulk_bag_count": 880,
            "sand_grams": 79200000,
            "lot_cents": 352000,
            "received_on": "2029-08-21",
        },
    ),
    (
        "silica_sand_washing_batch",
        "failed>washing",
        {
            "code": "SILP-26",
            "plant_name": "Attrition washing plant",
            "batch_count": 28,
            "washed_grams": 72400000,
            "washing_cents": 96000,
            "washed_on": "2029-08-06",
        },
    ),
    (
        "silica_sand_purity_assay",
        "retested>tested",
        {
            "code": "SILA-35",
            "silica_bp": 9940,
            "iron_oxide_bp": 38,
            "sample_count": 28,
            "assay_cents": 41000,
            "tested_on": "2029-08-28",
        },
    ),
    (
        "silica_sand_screening_run",
        "failed>screening",
        {
            "code": "SILR-44",
            "screen_kind": "vibrating",
            "screen_count": 6,
            "screened_grams": 69800000,
            "screening_cents": 74000,
            "screened_on": "2029-08-12",
        },
    ),
    (
        "silica_sand_export_declaration",
        "rejected>declared",
        {
            "code": "SILD-53",
            "declaration_kind": "silica_content",
            "pit_count": 2,
            "declaration_cents": 33000,
            "declared_on": "2029-09-08",
        },
    ),
    (
        "silica_sand_silo_receipt",
        "contaminated>received",
        {
            "code": "SILW-62",
            "silo_name": "Silica sand silo terminal",
            "bulk_bag_count": 880,
            "stored_weight_grams": 74800000,
            "storage_cents": 64000,
            "received_on": "2029-09-11",
        },
    ),
    (
        "silica_sand_bagging_order",
        "despatched>bagged",
        {
            "code": "SILO-71",
            "bulk_bag_count": 880,
            "bagged_grams": 74800000,
            "bagging_cents": 82000,
            "ordered_on": "2029-09-15",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_silica_sand_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
