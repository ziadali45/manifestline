"""Outcome tests for the bentonite_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "bentonite_consignment",
        "cancelled>contracted",
        {
            "reference": 'BEN-927',
            "bentonite_kind": 'sodium',
            "product_kind": 'drilling_mud',
            "bulk_bag_count": 960,
            "freight_cents": 10320000,
            "ship_on": '2029-12-03',
        },
    ),
    (
        "bentonite_pit_lot",
        "rejected>received",
        {
            "code": 'BENL-17',
            "pit_name": 'Milos bentonite pit',
            "bulk_bag_count": 960,
            "clay_grams": 86400000,
            "lot_cents": 396000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "bentonite_activation_batch",
        "queued>failed",
        {
            "code": 'BENP-26',
            "plant_name": 'Soda activation plant',
            "batch_count": 32,
            "activated_grams": 88600000,
            "activation_cents": 118000,
            "activated_on": '2029-11-12',
        },
    ),
    (
        "bentonite_swelling_assay",
        "retested>sampled",
        {
            "code": 'BENA-35',
            "swelling_bp": 2840,
            "moisture_bp": 1120,
            "sample_count": 28,
            "assay_cents": 38000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "bentonite_milling_run",
        "queued>failed",
        {
            "code": 'BENR-44',
            "mill_kind": 'roller',
            "mill_count": 5,
            "milled_grams": 84200000,
            "milling_cents": 92000,
            "milled_on": '2029-11-18',
        },
    ),
    (
        "bentonite_export_declaration",
        "rejected>drafted",
        {
            "code": 'BEND-53',
            "declaration_kind": 'swelling_index',
            "pit_count": 3,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "bentonite_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'BENW-62',
            "warehouse_name": 'Bentonite bulk bag warehouse',
            "bulk_bag_count": 960,
            "stored_weight_grams": 81600000,
            "storage_cents": 72000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "bentonite_bagging_order",
        "cancelled>requested",
        {
            "code": 'BENO-71',
            "bulk_bag_count": 960,
            "bagged_grams": 81600000,
            "bagging_cents": 79000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_bentonite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
