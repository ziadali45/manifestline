"""Outcome tests for the soybean_trade_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "soybean_consignment",
        "cancelled>contracted",
        {
            "reference": 'SOY-764',
            "soybean_kind": 'high_protein',
            "format_kind": 'container_bag',
            "bag_count": 5200,
            "freight_cents": 2174000,
            "ship_on": '2030-07-09',
        },
    ),
    (
        "soybean_harvest_lot",
        "rejected>received",
        {
            "code": 'SHL-25',
            "supplier_name": 'Parana soybean elevator',
            "bag_count": 5200,
            "harvest_grams": 130000000,
            "lot_cents": 1040000,
            "received_on": '2030-05-20',
        },
    ),
    (
        "soybean_drying_batch",
        "failed>queued",
        {
            "code": 'SDB-36',
            "dryer_name": 'Cascavel grain dryer',
            "batch_count": 26,
            "dried_grams": 124800000,
            "drying_cents": 338000,
            "dried_on": '2030-06-01',
        },
    ),
    (
        "soybean_protein_assay",
        "retested>sampled",
        {
            "code": 'SPA-47',
            "protein_bp": 3680,
            "moisture_bp": 1240,
            "sample_count": 44,
            "assay_cents": 61000,
            "tested_on": '2030-06-08',
        },
    ),
    (
        "soybean_crushing_run",
        "queued>failed",
        {
            "code": 'SCR-58',
            "crush_kind": 'meal',
            "press_count": 5,
            "crushed_grams": 117000000,
            "crushing_cents": 429000,
            "crushed_on": '2030-06-17',
        },
    ),
    (
        "soybean_trade_declaration",
        "rejected>drafted",
        {
            "code": 'STD-69',
            "declaration_kind": 'non_gmo',
            "farm_count": 64,
            "declaration_cents": 48000,
            "declared_on": '2030-06-24',
        },
    ),
    (
        "soybean_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'SWR-80',
            "warehouse_name": 'Paranagua soybean warehouse',
            "bag_count": 5200,
            "stored_weight_grams": 130000000,
            "storage_cents": 221000,
            "received_on": '2030-06-30',
        },
    ),
    (
        "soybean_bagging_order",
        "cancelled>requested",
        {
            "code": 'SBO-91',
            "bag_count": 5200,
            "bagged_grams": 130000000,
            "bagging_cents": 286000,
            "ordered_on": '2030-07-04',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_soybean_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
