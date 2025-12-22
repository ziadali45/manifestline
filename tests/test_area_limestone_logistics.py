"""Outcome tests for the limestone_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "limestone_consignment",
        "cancelled>contracted",
        {
            "reference": 'LIM-812',
            "limestone_kind": 'high_calcium',
            "product_kind": 'cement_feed',
            "wagon_count": 240,
            "freight_cents": 12750000,
            "ship_on": '2029-10-02',
        },
    ),
    (
        "limestone_quarry_lot",
        "rejected>received",
        {
            "code": 'LIML-17',
            "quarry_name": 'Buxton limestone quarry',
            "wagon_count": 240,
            "stone_grams": 158400000,
            "lot_cents": 612000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "limestone_calcining_batch",
        "failed>charged",
        {
            "code": 'LIMP-26',
            "kiln_name": 'Rotary kiln two',
            "charge_count": 36,
            "calcined_grams": 84200000,
            "calcining_cents": 214000,
            "calcined_on": '2029-09-16',
        },
    ),
    (
        "limestone_purity_assay",
        "retested>sampled",
        {
            "code": 'LIMA-35',
            "calcium_carbonate_bp": 9640,
            "silica_bp": 210,
            "sample_count": 28,
            "assay_cents": 44000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "limestone_crushing_run",
        "queued>failed",
        {
            "code": 'LIMR-44',
            "crush_kind": 'cone',
            "crusher_count": 4,
            "crushed_grams": 156000000,
            "crushing_cents": 168000,
            "crushed_on": '2029-09-21',
        },
    ),
    (
        "limestone_export_declaration",
        "rejected>drafted",
        {
            "code": 'LIMD-53',
            "declaration_kind": 'carbonate_content',
            "quarry_count": 2,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "limestone_silo_receipt",
        "contaminated>expected",
        {
            "code": 'LIMW-62',
            "silo_name": 'Limestone silo terminal',
            "wagon_count": 240,
            "stored_weight_grams": 151200000,
            "storage_cents": 88000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "limestone_loading_order",
        "cancelled>requested",
        {
            "code": 'LIMO-71',
            "wagon_count": 240,
            "loaded_grams": 151200000,
            "loading_cents": 121000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_limestone_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
