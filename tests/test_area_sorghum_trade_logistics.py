"""Outcome tests for the sorghum_trade_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "sorghum_consignment",
        "cancelled>contracted",
        {
            "reference": 'SOR-786',
            "sorghum_kind": 'white',
            "pack_kind": 'bulk_bag',
            "bag_count": 3000,
            "freight_cents": 1142000,
            "ship_on": '2030-09-17',
        },
    ),
    (
        "sorghum_harvest_lot",
        "rejected>received",
        {
            "code": 'SOH-29',
            "supplier_name": 'Kansas sorghum growers',
            "bag_count": 3000,
            "harvest_grams": 75000000,
            "lot_cents": 495000,
            "received_on": '2030-07-30',
        },
    ),
    (
        "sorghum_dehulling_batch",
        "failed>queued",
        {
            "code": 'SOD-40',
            "plant_name": 'Wichita dehulling plant',
            "batch_count": 15,
            "dehulled_grams": 69000000,
            "dehulling_cents": 187500,
            "dehulled_on": '2030-08-10',
        },
    ),
    (
        "sorghum_tannin_assay",
        "retested>sampled",
        {
            "code": 'SOT-51',
            "tannin_bp": 42,
            "moisture_bp": 1190,
            "sample_count": 34,
            "assay_cents": 49500,
            "tested_on": '2030-08-16',
        },
    ),
    (
        "sorghum_milling_run",
        "queued>failed",
        {
            "code": 'SOM-62',
            "grind_kind": 'flour',
            "mill_count": 3,
            "milled_grams": 66000000,
            "milling_cents": 165000,
            "milled_on": '2030-08-25',
        },
    ),
    (
        "sorghum_trade_declaration",
        "rejected>drafted",
        {
            "code": 'SOD-73',
            "declaration_kind": 'tannin_content',
            "farm_count": 74,
            "declaration_cents": 34000,
            "declared_on": '2030-09-01',
        },
    ),
    (
        "sorghum_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'SOW-84',
            "warehouse_name": 'Houston sorghum warehouse',
            "bag_count": 3000,
            "stored_weight_grams": 75000000,
            "storage_cents": 127500,
            "received_on": '2030-09-07',
        },
    ),
    (
        "sorghum_packing_order",
        "cancelled>requested",
        {
            "code": 'SOP-95',
            "bag_count": 3000,
            "packed_grams": 75000000,
            "packing_cents": 180000,
            "ordered_on": '2030-09-12',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_sorghum_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
