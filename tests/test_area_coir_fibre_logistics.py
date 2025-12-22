"""Outcome tests for the coir_fibre_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "coir_consignment",
        "cancelled>contracted",
        {
            "reference": 'COI-754',
            "coir_kind": 'brown',
            "output_kind": 'growing_medium',
            "bale_count": 540,
            "freight_cents": 812000,
            "ship_on": '2029-11-27',
        },
    ),
    (
        "coir_husk_lot",
        "rejected>received",
        {
            "code": 'CHL-17',
            "grove_name": 'Kerala coconut grove',
            "bale_count": 540,
            "husk_grams": 64800000,
            "husk_cents": 164000,
            "received_on": '2029-10-31',
        },
    ),
    (
        "coir_curing_batch",
        "failed>pitted",
        {
            "code": 'CCB-26',
            "pit_name": 'Backwater curing pit',
            "pit_count": 42,
            "cured_grams": 59300000,
            "curing_cents": 70500,
            "cured_on": '2029-11-05',
        },
    ),
    (
        "coir_salt_assay",
        "retested>sampled",
        {
            "code": 'CSA-35',
            "salt_bp": 640,
            "ec_bp": 1250,
            "sample_count": 34,
            "salt_testing_cents": 34500,
            "tested_on": '2029-11-10',
        },
    ),
    (
        "coir_spinning_run",
        "queued>failed",
        {
            "code": 'CSR-44',
            "yarn_kind": 'anjengo',
            "wheel_count": 72,
            "spun_coir_grams": 52100000,
            "spinning_cents": 119500,
            "spun_on": '2029-11-15',
        },
    ),
    (
        "coir_export_declaration",
        "rejected>drafted",
        {
            "code": 'CED-53',
            "filing_kind": 'salt_content',
            "grove_count": 58,
            "filing_cents": 25500,
            "declared_on": '2029-11-18',
        },
    ),
    (
        "coir_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'COW-62',
            "warehouse_name": 'Coir bale warehouse',
            "bale_count": 540,
            "stored_coir_grams": 64800000,
            "storage_cents": 76000,
            "received_on": '2029-11-21',
        },
    ),
    (
        "coir_bale_strapping_order",
        "cancelled>requested",
        {
            "code": 'CBS-71',
            "bale_count": 540,
            "strapped_coir_grams": 64800000,
            "strapping_cents": 87500,
            "ordered_on": '2029-11-24',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_coir_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
