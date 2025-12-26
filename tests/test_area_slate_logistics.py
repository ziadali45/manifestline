"""Outcome tests for the slate_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "slate_consignment",
        "cancelled>contracted",
        {
            "reference": 'SLT-704',
            "slate_kind": 'roofing',
            "finish_kind": 'natural_cleft',
            "crate_count": 640,
            "freight_cents": 9840000,
            "ship_on": '2029-09-19',
        },
    ),
    (
        "slate_block_lot",
        "rejected>received",
        {
            "code": 'SLTL-17',
            "quarry_name": 'Penrhyn slate quarry',
            "crate_count": 640,
            "block_grams": 118400000,
            "lot_cents": 486000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "slate_splitting_batch",
        "queued>failed",
        {
            "code": 'SLTP-26',
            "bench_name": 'Splitting bench four',
            "block_count": 480,
            "split_grams": 96400000,
            "splitting_cents": 142000,
            "split_on": '2029-08-14',
        },
    ),
    (
        "slate_flexural_assay",
        "retested>sampled",
        {
            "code": 'SLTA-35',
            "water_absorption_bp": 42,
            "delamination_bp": 18,
            "sample_count": 28,
            "assay_cents": 39000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "slate_trimming_run",
        "queued>failed",
        {
            "code": 'SLTR-44',
            "trim_kind": 'guillotine',
            "saw_count": 12,
            "trimmed_grams": 88200000,
            "trimming_cents": 118000,
            "trimmed_on": '2029-09-04',
        },
    ),
    (
        "slate_origin_declaration",
        "rejected>drafted",
        {
            "code": 'SLTD-53',
            "declaration_kind": 'quarry_source',
            "quarry_count": 3,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "slate_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'SLTW-62',
            "warehouse_name": 'Slate crate warehouse',
            "crate_count": 640,
            "stored_weight_grams": 112000000,
            "storage_cents": 76000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "slate_crating_order",
        "cancelled>requested",
        {
            "code": 'SLTO-71',
            "crate_count": 640,
            "crated_grams": 112000000,
            "crating_cents": 94000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_slate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
