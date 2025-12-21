"""Outcome tests for the vanadium_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "vanadium_consignment",
        "cancelled>contracted",
        {
            "reference": 'VAN-704',
            "product_kind": 'ferrovanadium',
            "destination_kind": 'steel_mill',
            "drum_count": 600,
            "freight_cents": 1364000,
            "ship_on": '2029-11-24',
        },
    ),
    (
        "vanadium_slag_lot",
        "rejected>received",
        {
            "code": 'VSL-17',
            "steelworks_name": 'Integrated steelworks',
            "drum_count": 600,
            "slag_grams": 150000000,
            "lot_cents": 298000,
            "received_on": '2029-10-26',
        },
    ),
    (
        "vanadium_salt_roast_batch",
        "planned>failed",
        {
            "code": 'VSB-26',
            "roast_kind": 'salt_roast',
            "kiln_count": 5,
            "leached_grams": 135000000,
            "roasting_cents": 182000,
            "run_on": '2029-10-30',
        },
    ),
    (
        "vanadium_assay_certificate",
        "umpired>sampled",
        {
            "code": 'VAC-35',
            "v2o5_grade_bp": 9800,
            "phosphorus_bp": 24,
            "sample_count": 32,
            "assay_cents": 63000,
            "assayed_on": '2029-11-03',
        },
    ),
    (
        "vanadium_ferroalloy_cast",
        "planned>failed",
        {
            "code": 'VFC-44',
            "grade_kind": 'fev80',
            "ingot_count": 260,
            "cast_grams": 78000000,
            "casting_cents": 158000,
            "cast_on": '2029-11-07',
        },
    ),
    (
        "vanadium_hazard_declaration",
        "rejected>drafted",
        {
            "code": 'VHD-53',
            "hazard_class": 'toxic',
            "document_count": 8,
            "declaration_cents": 30000,
            "declared_on": '2029-11-11',
        },
    ),
    (
        "vanadium_bonded_warehouse_receipt",
        "contaminated>expected",
        {
            "code": 'VWR-62',
            "warehouse_name": 'Bonded vanadium drum store',
            "drum_count": 600,
            "stored_weight_grams": 150000000,
            "storage_cents": 108000,
            "received_on": '2029-11-15',
        },
    ),
    (
        "vanadium_drumming_order",
        "cancelled>requested",
        {
            "code": 'VDO-71',
            "drum_count": 600,
            "drummed_grams": 150000000,
            "drumming_cents": 102000,
            "ordered_on": '2029-11-19',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_vanadium_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
