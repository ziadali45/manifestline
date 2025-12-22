"""Outcome tests for the perlite_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "perlite_consignment",
        "cancelled>contracted",
        {
            "reference": 'PER-356',
            "perlite_kind": 'expanded_coarse',
            "product_kind": 'growing_medium',
            "bulk_bag_count": 480,
            "freight_cents": 6840000,
            "ship_on": '2029-06-17',
        },
    ),
    (
        "perlite_ore_lot",
        "rejected>received",
        {
            "code": 'PERL-17',
            "mine_name": 'Yali perlite mine',
            "bulk_bag_count": 480,
            "ore_grams": 19200000,
            "lot_cents": 288000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "perlite_expansion_batch",
        "queued>failed",
        {
            "code": 'PERP-26',
            "furnace_name": 'Expansion furnace one',
            "batch_count": 40,
            "expanded_grams": 18200000,
            "expansion_cents": 98000,
            "expanded_on": '2029-05-28',
        },
    ),
    (
        "perlite_density_assay",
        "retested>sampled",
        {
            "code": 'PERA-35',
            "expansion_ratio_bp": 1640,
            "moisture_bp": 86,
            "sample_count": 28,
            "assay_cents": 34000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "perlite_screening_run",
        "queued>failed",
        {
            "code": 'PERR-44',
            "screen_kind": 'air_classified',
            "screen_count": 4,
            "screened_grams": 16900000,
            "screening_cents": 56000,
            "screened_on": '2029-06-03',
        },
    ),
    (
        "perlite_export_declaration",
        "rejected>drafted",
        {
            "code": 'PERD-53',
            "declaration_kind": 'bulk_density',
            "mine_count": 2,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "perlite_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'PERW-62',
            "warehouse_name": 'Perlite bulk bag warehouse',
            "bulk_bag_count": 480,
            "stored_weight_grams": 17400000,
            "storage_cents": 49000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "perlite_bagging_order",
        "cancelled>requested",
        {
            "code": 'PERO-71',
            "bulk_bag_count": 480,
            "bagged_grams": 17400000,
            "bagging_cents": 63000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_perlite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
