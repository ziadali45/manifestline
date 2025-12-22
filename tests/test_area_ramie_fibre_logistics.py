"""Outcome tests for the ramie_fibre_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "ramie_consignment",
        "cancelled>contracted",
        {
            "reference": 'RAM-764',
            "cultivar_kind": 'zhongzhu',
            "output_kind": 'spinning_fibre',
            "bale_count": 380,
            "freight_cents": 698000,
            "ship_on": '2029-12-28',
        },
    ),
    (
        "ramie_ribbon_lot",
        "rejected>received",
        {
            "code": 'RRL-17',
            "grower_name": 'Hunan ramie grower',
            "bale_count": 380,
            "ribbon_grams": 30400000,
            "ribbon_cents": 201000,
            "received_on": '2029-12-02',
        },
    ),
    (
        "ramie_degumming_batch",
        "failed>loaded",
        {
            "code": 'RDB-26',
            "vat_name": 'Degumming vat hall',
            "vat_count": 16,
            "degummed_grams": 24800000,
            "degumming_cents": 98000,
            "degummed_on": '2029-12-07',
        },
    ),
    (
        "ramie_gum_assay",
        "retested>sampled",
        {
            "code": 'RGA-35',
            "residual_gum_bp": 185,
            "whiteness_bp": 8420,
            "sample_count": 26,
            "gum_testing_cents": 43000,
            "tested_on": '2029-12-11',
        },
    ),
    (
        "ramie_drafting_run",
        "queued>failed",
        {
            "code": 'RDR-44',
            "sliver_kind": 'fine',
            "frame_count": 12,
            "drafted_grams": 22100000,
            "drafting_cents": 123000,
            "drafted_on": '2029-12-16',
        },
    ),
    (
        "ramie_origin_certificate",
        "rejected>drafted",
        {
            "code": 'ROC-53',
            "certificate_kind": 'degumming_method',
            "farm_count": 33,
            "certificate_cents": 29500,
            "declared_on": '2029-12-19',
        },
    ),
    (
        "ramie_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'RAW-62',
            "warehouse_name": 'Ramie bale warehouse',
            "bale_count": 380,
            "stored_ramie_grams": 30400000,
            "storage_cents": 69000,
            "received_on": '2029-12-22',
        },
    ),
    (
        "ramie_bale_packing_order",
        "cancelled>requested",
        {
            "code": 'RBP-71',
            "bale_count": 380,
            "packed_ramie_grams": 30400000,
            "packing_cents": 80500,
            "ordered_on": '2029-12-24',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_ramie_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
