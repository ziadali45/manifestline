"""Outcome tests for the lentil_trade_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "lentil_consignment",
        "cancelled>contracted",
        {
            "reference": 'LEN-742',
            "lentil_kind": 'green',
            "pack_kind": 'bulk_bag',
            "bag_count": 3600,
            "freight_cents": 1498000,
            "ship_on": '2030-05-22',
        },
    ),
    (
        "lentil_harvest_lot",
        "rejected>received",
        {
            "code": 'LHL-21',
            "supplier_name": 'Saskatchewan lentil growers',
            "bag_count": 3600,
            "harvest_grams": 90000000,
            "lot_cents": 738000,
            "received_on": '2030-04-03',
        },
    ),
    (
        "lentil_splitting_batch",
        "failed>queued",
        {
            "code": 'LSB-32',
            "plant_name": 'Regina splitting plant',
            "batch_count": 20,
            "split_grams": 84600000,
            "splitting_cents": 261000,
            "split_on": '2030-04-14',
        },
    ),
    (
        "lentil_moisture_assay",
        "retested>sampled",
        {
            "code": 'LMA-43',
            "moisture_bp": 1080,
            "foreign_matter_bp": 140,
            "sample_count": 36,
            "assay_cents": 46000,
            "tested_on": '2030-04-19',
        },
    ),
    (
        "lentil_colour_sorting_run",
        "queued>failed",
        {
            "code": 'LCS-54',
            "sort_kind": 'optical',
            "sorter_count": 6,
            "sorted_grams": 86400000,
            "sorting_cents": 189000,
            "sorted_on": '2030-04-27',
        },
    ),
    (
        "lentil_trade_declaration",
        "rejected>drafted",
        {
            "code": 'LTD-65',
            "declaration_kind": 'phytosanitary',
            "farm_count": 86,
            "declaration_cents": 35500,
            "declared_on": '2030-05-05',
        },
    ),
    (
        "lentil_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'LWR-76',
            "warehouse_name": 'Vancouver pulse warehouse',
            "bag_count": 3600,
            "stored_weight_grams": 90000000,
            "storage_cents": 154000,
            "received_on": '2030-05-11',
        },
    ),
    (
        "lentil_packing_order",
        "cancelled>requested",
        {
            "code": 'LPO-87',
            "bag_count": 3600,
            "packed_grams": 90000000,
            "packing_cents": 216000,
            "ordered_on": '2030-05-16',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_lentil_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
