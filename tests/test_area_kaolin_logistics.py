"""Outcome tests for the kaolin_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "kaolin_consignment",
        "cancelled>contracted",
        {
            "reference": 'KAO-441',
            "kaolin_kind": 'china_clay',
            "product_kind": 'paper_coating',
            "pallet_count": 720,
            "freight_cents": 9180000,
            "ship_on": '2029-07-23',
        },
    ),
    (
        "kaolin_pit_lot",
        "rejected>received",
        {
            "code": 'KAOL-17',
            "pit_name": 'St Austell kaolin pit',
            "pallet_count": 720,
            "clay_grams": 64800000,
            "lot_cents": 534000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "kaolin_blunging_batch",
        "queued>failed",
        {
            "code": 'KAOP-26',
            "plant_name": 'Blunging plant east',
            "batch_count": 24,
            "blunged_grams": 61800000,
            "blunging_cents": 104000,
            "blunged_on": '2029-07-02',
        },
    ),
    (
        "kaolin_brightness_assay",
        "retested>sampled",
        {
            "code": 'KAOA-35',
            "brightness_bp": 8620,
            "grit_bp": 46,
            "sample_count": 28,
            "assay_cents": 43000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "kaolin_drying_run",
        "queued>failed",
        {
            "code": 'KAOR-44',
            "dryer_kind": 'spray',
            "dryer_count": 2,
            "dried_grams": 59400000,
            "drying_cents": 126000,
            "dried_on": '2029-07-09',
        },
    ),
    (
        "kaolin_export_declaration",
        "rejected>drafted",
        {
            "code": 'KAOD-53',
            "declaration_kind": 'brightness',
            "pit_count": 5,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "kaolin_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'KAOW-62',
            "warehouse_name": 'Kaolin pallet warehouse',
            "pallet_count": 720,
            "stored_weight_grams": 61200000,
            "storage_cents": 69000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "kaolin_bagging_order",
        "cancelled>requested",
        {
            "code": 'KAOO-71',
            "pallet_count": 720,
            "bagged_grams": 61200000,
            "bagging_cents": 88000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_kaolin_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
