"""Outcome tests for the tin_concentrate_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "tin_concentrate_consignment",
        "cancelled>contracted",
        {
            "reference": 'SNC-704',
            "concentrate_kind": 'cassiterite',
            "destination_kind": 'smelter',
            "drum_count": 720,
            "freight_cents": 1246000,
            "ship_on": '2029-08-21',
        },
    ),
    (
        "tin_concentrate_drum_lot",
        "rejected>received",
        {
            "code": 'SDL-17',
            "mine_name": 'Alluvial tin mine',
            "drum_count": 720,
            "concentrate_grams": 180000000,
            "lot_cents": 287000,
            "received_on": '2029-07-23',
        },
    ),
    (
        "tin_concentrate_gravity_batch",
        "queued>failed",
        {
            "code": 'SGB-26',
            "separation_kind": 'shaking_table',
            "table_count": 18,
            "recovered_grams": 176400000,
            "separation_cents": 104000,
            "run_on": '2029-07-27',
        },
    ),
    (
        "tin_concentrate_assay_certificate",
        "umpired>sampled",
        {
            "code": 'SAC-35',
            "tin_grade_bp": 6800,
            "moisture_bp": 290,
            "sample_count": 38,
            "assay_cents": 59000,
            "assayed_on": '2029-07-31',
        },
    ),
    (
        "tin_concentrate_smelter_charge",
        "planned>failed",
        {
            "code": 'SSC-44',
            "furnace_kind": 'top_submerged_lance',
            "charge_grams": 90000000,
            "tapped_grams": 59400000,
            "smelting_cents": 221000,
            "charged_on": '2029-08-04',
        },
    ),
    (
        "tin_concentrate_origin_declaration",
        "rejected>drafted",
        {
            "code": 'SOD-53',
            "declaration_kind": 'mine_origin',
            "mine_count": 6,
            "declaration_cents": 24000,
            "declared_on": '2029-08-08',
        },
    ),
    (
        "tin_concentrate_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'SWR-62',
            "warehouse_name": 'Tin drum warehouse',
            "drum_count": 720,
            "stored_weight_grams": 180000000,
            "storage_cents": 86000,
            "received_on": '2029-08-12',
        },
    ),
    (
        "tin_concentrate_drumming_order",
        "cancelled>requested",
        {
            "code": 'SDO-71',
            "drum_count": 720,
            "drummed_grams": 180000000,
            "drumming_cents": 98000,
            "ordered_on": '2029-08-16',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_tin_concentrate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
