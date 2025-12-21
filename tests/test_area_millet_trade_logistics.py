"""Outcome tests for the millet_trade_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "millet_consignment",
        "cancelled>contracted",
        {
            "reference": 'MIL-797',
            "millet_kind": 'pearl',
            "pack_kind": 'flour_bag',
            "bag_count": 2200,
            "freight_cents": 986000,
            "ship_on": '2030-10-15',
        },
    ),
    (
        "millet_harvest_lot",
        "rejected>received",
        {
            "code": 'MIH-31',
            "supplier_name": 'Maradi millet cooperative',
            "bag_count": 2200,
            "harvest_grams": 55000000,
            "lot_cents": 418000,
            "received_on": '2030-08-27',
        },
    ),
    (
        "millet_dehulling_batch",
        "failed>queued",
        {
            "code": 'MID-42',
            "plant_name": 'Niamey dehulling plant',
            "batch_count": 11,
            "dehulled_grams": 50600000,
            "dehulling_cents": 154000,
            "dehulled_on": '2030-09-07',
        },
    ),
    (
        "millet_moisture_assay",
        "retested>sampled",
        {
            "code": 'MIM-53',
            "moisture_bp": 1010,
            "foreign_matter_bp": 180,
            "sample_count": 28,
            "assay_cents": 42000,
            "tested_on": '2030-09-13',
        },
    ),
    (
        "millet_milling_run",
        "queued>failed",
        {
            "code": 'MIM-64',
            "grind_kind": 'flour',
            "mill_count": 2,
            "milled_grams": 48400000,
            "milling_cents": 143000,
            "milled_on": '2030-09-22',
        },
    ),
    (
        "millet_trade_declaration",
        "rejected>drafted",
        {
            "code": 'MIT-75',
            "declaration_kind": 'gluten_free',
            "farm_count": 156,
            "declaration_cents": 30000,
            "declared_on": '2030-09-29',
        },
    ),
    (
        "millet_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'MIW-86',
            "warehouse_name": 'Cotonou millet warehouse',
            "bag_count": 2200,
            "stored_weight_grams": 55000000,
            "storage_cents": 99000,
            "received_on": '2030-10-05',
        },
    ),
    (
        "millet_packing_order",
        "cancelled>requested",
        {
            "code": 'MIP-97',
            "bag_count": 2200,
            "packed_grams": 55000000,
            "packing_cents": 132000,
            "ordered_on": '2030-10-10',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_millet_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
