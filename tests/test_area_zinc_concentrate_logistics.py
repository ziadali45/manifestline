"""Outcome tests for the zinc_concentrate_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "zinc_concentrate_consignment",
        "delivered>stockpiled",
        {
            "reference": "ZNC-704",
            "concentrate_kind": "sphalerite",
            "destination_kind": "smelter",
            "bag_count": 1440,
            "freight_cents": 1845000,
            "ship_on": "2029-09-19",
        },
    ),
    (
        "zinc_concentrate_stockpile_lot",
        "loaded>blended",
        {
            "code": "ZSL-17",
            "terminal_name": "North concentrate terminal",
            "bag_count": 1440,
            "concentrate_grams": 1440000000,
            "lot_cents": 392000,
            "received_on": "2029-08-21",
        },
    ),
    (
        "zinc_concentrate_blending_run",
        "failed>blending",
        {
            "code": "ZBR-26",
            "blend_kind": "low_iron",
            "feed_grams": 1520000000,
            "blended_grams": 1440000000,
            "blending_cents": 118000,
            "run_on": "2029-08-25",
        },
    ),
    (
        "zinc_concentrate_assay_certificate",
        "umpired>assayed",
        {
            "code": "ZAC-35",
            "zinc_grade_bp": 5200,
            "moisture_bp": 820,
            "sample_count": 42,
            "assay_cents": 64000,
            "assayed_on": "2029-08-28",
        },
    ),
    (
        "zinc_concentrate_moisture_test",
        "retested>tested",
        {
            "code": "ZMT-44",
            "moisture_bp": 820,
            "tml_bp": 960,
            "sample_count": 36,
            "test_cents": 41000,
            "tested_on": "2029-09-02",
        },
    ),
    (
        "zinc_concentrate_imsbc_declaration",
        "rejected>declared",
        {
            "code": "ZID-53",
            "cargo_group": "group_a_and_b",
            "document_count": 9,
            "declaration_cents": 26000,
            "declared_on": "2029-09-08",
        },
    ),
    (
        "zinc_concentrate_warehouse_receipt",
        "contaminated>received",
        {
            "code": "ZWR-62",
            "warehouse_name": "Concentrate bag warehouse",
            "bag_count": 1440,
            "stored_weight_grams": 1440000000,
            "storage_cents": 147000,
            "received_on": "2029-09-11",
        },
    ),
    (
        "zinc_concentrate_bagging_order",
        "despatched>filled",
        {
            "code": "ZBO-71",
            "bag_count": 1440,
            "bagged_grams": 1440000000,
            "bagging_cents": 169000,
            "ordered_on": "2029-09-15",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_zinc_concentrate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
