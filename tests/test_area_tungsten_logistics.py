"""Outcome tests for the tungsten_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "tungsten_consignment",
        "cancelled>contracted",
        {
            "reference": 'WOL-704',
            "concentrate_kind": 'scheelite',
            "destination_kind": 'apt_plant',
            "drum_count": 480,
            "freight_cents": 1728000,
            "ship_on": '2029-09-24',
        },
    ),
    (
        "tungsten_concentrate_lot",
        "rejected>received",
        {
            "code": 'WCL-17',
            "mine_name": 'Scheelite tungsten mine',
            "drum_count": 480,
            "concentrate_grams": 120000000,
            "lot_cents": 364000,
            "received_on": '2029-08-26',
        },
    ),
    (
        "tungsten_gravity_separation_run",
        "queued>failed",
        {
            "code": 'WGS-26',
            "separation_kind": 'jig',
            "separator_count": 14,
            "recovered_grams": 117600000,
            "separation_cents": 99000,
            "run_on": '2029-08-30',
        },
    ),
    (
        "tungsten_assay_certificate",
        "umpired>sampled",
        {
            "code": 'WAC-35',
            "wo3_grade_bp": 6500,
            "phosphorus_bp": 42,
            "sample_count": 34,
            "assay_cents": 61000,
            "assayed_on": '2029-09-03',
        },
    ),
    (
        "tungsten_apt_conversion_batch",
        "planned>failed",
        {
            "code": 'WAB-44',
            "process_kind": 'autoclave',
            "reactor_count": 6,
            "apt_grams": 79200000,
            "conversion_cents": 238000,
            "run_on": '2029-09-07',
        },
    ),
    (
        "tungsten_conflict_minerals_declaration",
        "rejected>drafted",
        {
            "code": 'WCD-53',
            "declaration_kind": 'conflict_minerals',
            "mine_count": 3,
            "declaration_cents": 33000,
            "declared_on": '2029-09-11',
        },
    ),
    (
        "tungsten_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'WWR-62',
            "warehouse_name": 'Tungsten drum warehouse',
            "drum_count": 480,
            "stored_weight_grams": 120000000,
            "storage_cents": 94000,
            "received_on": '2029-09-15',
        },
    ),
    (
        "tungsten_drumming_order",
        "cancelled>requested",
        {
            "code": 'WDO-71',
            "drum_count": 480,
            "drummed_grams": 120000000,
            "drumming_cents": 89000,
            "ordered_on": '2029-09-19',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_tungsten_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
