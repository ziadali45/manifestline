"""Outcome tests for the tea_export_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "tea_consignment",
        "cancelled>contracted",
        {
            "reference": 'TEA-704',
            "leaf_kind": 'assam',
            "pack_kind": 'chest',
            "chest_count": 640,
            "freight_cents": 918000,
            "ship_on": '2029-04-18',
        },
    ),
    (
        "tea_garden_lot",
        "rejected>received",
        {
            "code": 'TGL-17',
            "garden_name": 'Assam valley garden',
            "chest_count": 640,
            "leaf_grams": 30720000,
            "leaf_cents": 196000,
            "received_on": '2029-03-22',
        },
    ),
    (
        "tea_withering_batch",
        "failed>spread",
        {
            "code": 'TWB-26',
            "trough_name": 'Withering trough hall two',
            "trough_count": 36,
            "withered_grams": 28800000,
            "withering_cents": 74000,
            "withered_on": '2029-03-25',
        },
    ),
    (
        "tea_tasting_assay",
        "retasted>sampled",
        {
            "code": 'TTA-35',
            "liquor_strength_bp": 6840,
            "astringency_bp": 2150,
            "sample_count": 32,
            "tasting_cents": 41000,
            "tasted_on": '2029-04-02',
        },
    ),
    (
        "tea_blending_run",
        "queued>failed",
        {
            "code": 'TBR-44',
            "blend_kind": 'breakfast',
            "drum_count": 48,
            "blended_grams": 29400000,
            "blending_cents": 152000,
            "blended_on": '2029-04-08',
        },
    ),
    (
        "tea_export_certificate",
        "rejected>drafted",
        {
            "code": 'TEC-53',
            "certificate_kind": 'pesticide_residue',
            "estate_count": 27,
            "certificate_cents": 28500,
            "declared_on": '2029-04-11',
        },
    ),
    (
        "tea_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'TEW-62',
            "warehouse_name": 'Tea chest warehouse',
            "chest_count": 640,
            "stored_leaf_grams": 30720000,
            "storage_cents": 81500,
            "received_on": '2029-04-14',
        },
    ),
    (
        "tea_chest_packing_order",
        "cancelled>requested",
        {
            "code": 'TCP-71',
            "chest_count": 640,
            "packed_leaf_grams": 30720000,
            "packing_cents": 93000,
            "ordered_on": '2029-04-16',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_tea_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
