"""Outcome tests for the molybdenum_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "molybdenum_consignment",
        "cancelled>contracted",
        {
            "reference": 'MOL-704',
            "product_kind": 'molybdenite_concentrate',
            "destination_kind": 'roaster',
            "drum_count": 560,
            "freight_cents": 1492000,
            "ship_on": '2029-10-22',
        },
    ),
    (
        "molybdenite_concentrate_lot",
        "rejected>received",
        {
            "code": 'MCL-17',
            "mine_name": 'Porphyry molybdenum mine',
            "drum_count": 560,
            "concentrate_grams": 140000000,
            "lot_cents": 331000,
            "received_on": '2029-09-23',
        },
    ),
    (
        "molybdenum_roasting_run",
        "planned>failed",
        {
            "code": 'MRR-26',
            "roaster_kind": 'multiple_hearth',
            "roaster_count": 4,
            "oxide_grams": 126000000,
            "roasting_cents": 194000,
            "run_on": '2029-09-27',
        },
    ),
    (
        "molybdenum_assay_certificate",
        "umpired>sampled",
        {
            "code": 'MAC-35',
            "molybdenum_grade_bp": 5400,
            "rhenium_bp": 18,
            "sample_count": 36,
            "assay_cents": 66000,
            "assayed_on": '2029-10-01',
        },
    ),
    (
        "molybdenum_ferroalloy_cast",
        "planned>failed",
        {
            "code": 'MFC-44',
            "furnace_kind": 'aluminothermic',
            "ingot_count": 220,
            "cast_grams": 66000000,
            "casting_cents": 167000,
            "cast_on": '2029-10-05',
        },
    ),
    (
        "molybdenum_export_declaration",
        "rejected>drafted",
        {
            "code": 'MED-53',
            "declaration_kind": 'export_permit',
            "mine_count": 2,
            "declaration_cents": 27000,
            "declared_on": '2029-10-09',
        },
    ),
    (
        "molybdenum_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'MWR-62',
            "warehouse_name": 'Molybdenum drum warehouse',
            "drum_count": 560,
            "stored_weight_grams": 140000000,
            "storage_cents": 101000,
            "received_on": '2029-10-13',
        },
    ),
    (
        "molybdenum_drumming_order",
        "cancelled>requested",
        {
            "code": 'MDO-71',
            "drum_count": 560,
            "drummed_grams": 140000000,
            "drumming_cents": 96000,
            "ordered_on": '2029-10-17',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_molybdenum_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
