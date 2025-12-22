"""Outcome tests for the sesame_seed_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "sesame_consignment",
        "cancelled>contracted",
        {
            "reference": 'SES-714',
            "seed_kind": 'hulled',
            "grade_kind": 'bakery_grade',
            "bag_count": 880,
            "freight_cents": 764000,
            "ship_on": '2029-05-20',
        },
    ),
    (
        "sesame_harvest_lot",
        "rejected>received",
        {
            "code": 'SHL-17',
            "farm_name": 'Gedaref sesame farm',
            "bag_count": 880,
            "seed_grams": 22000000,
            "seed_cents": 241000,
            "received_on": '2029-04-24',
        },
    ),
    (
        "sesame_hulling_batch",
        "failed>soaked",
        {
            "code": 'SHB-26',
            "line_name": 'Hulling line north',
            "tank_count": 14,
            "hulled_grams": 19800000,
            "hulling_cents": 69000,
            "hulled_on": '2029-04-29',
        },
    ),
    (
        "sesame_purity_assay",
        "retested>sampled",
        {
            "code": 'SPA-35',
            "purity_bp": 9975,
            "foreign_matter_bp": 18,
            "sample_count": 40,
            "testing_cents": 36500,
            "tested_on": '2029-05-03',
        },
    ),
    (
        "sesame_sorting_run",
        "queued>failed",
        {
            "code": 'SSR-44',
            "sort_kind": 'colour',
            "sorter_count": 6,
            "sorted_grams": 20500000,
            "sorting_cents": 118000,
            "sorted_on": '2029-05-09',
        },
    ),
    (
        "sesame_export_declaration",
        "rejected>drafted",
        {
            "code": 'SED-53',
            "filing_kind": 'aflatoxin_free',
            "grower_count": 112,
            "declaration_cents": 24000,
            "declared_on": '2029-05-13',
        },
    ),
    (
        "sesame_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'SEW-62',
            "warehouse_name": 'Sesame bag warehouse',
            "bag_count": 880,
            "stored_seed_grams": 22000000,
            "storage_cents": 70500,
            "received_on": '2029-05-16',
        },
    ),
    (
        "sesame_bagging_order",
        "cancelled>requested",
        {
            "code": 'SBO-71',
            "bag_count": 880,
            "bagged_grams": 22000000,
            "bagging_cents": 84500,
            "ordered_on": '2029-05-18',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_sesame_seed_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
