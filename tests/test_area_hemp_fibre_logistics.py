"""Outcome tests for the hemp_fibre_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "hemp_consignment",
        "delivered>decorticated",
        {
            "reference": "HMP-734",
            "cultivar_kind": "futura_75",
            "output_kind": "insulation_batt",
            "bale_count": 460,
            "freight_cents": 796000,
            "ship_on": "2029-09-24",
        },
    ),
    (
        "hemp_stalk_lot",
        "decorticated>dried",
        {
            "code": "HSL-17",
            "grower_name": "Champagne hemp grower",
            "bale_count": 460,
            "stalk_grams": 55200000,
            "stalk_cents": 158500,
            "received_on": "2029-08-29",
        },
    ),
    (
        "hemp_decortication_batch",
        "failed>feeding",
        {
            "code": "HDB-26",
            "decorticator_name": "Decorticator hall one",
            "shift_count": 22,
            "separated_grams": 44100000,
            "decortication_cents": 92000,
            "separated_on": "2029-09-04",
        },
    ),
    (
        "hemp_thc_assay",
        "retested>extracted",
        {
            "code": "HTA-35",
            "thc_bp": 12,
            "cbd_bp": 310,
            "sample_count": 36,
            "lab_cents": 52000,
            "tested_on": "2029-09-09",
        },
    ),
    (
        "hemp_carding_run",
        "failed>carding",
        {
            "code": "HCR-44",
            "batt_kind": "insulation",
            "carder_count": 5,
            "carded_grams": 38600000,
            "carding_cents": 127500,
            "carded_on": "2029-09-14",
        },
    ),
    (
        "hemp_licence_declaration",
        "rejected>declared",
        {
            "code": "HLD-53",
            "licence_kind": "thc_compliance",
            "field_count": 38,
            "licence_cents": 31000,
            "declared_on": "2029-09-17",
        },
    ),
    (
        "hemp_warehouse_receipt",
        "damaged>received",
        {
            "code": "HEW-62",
            "warehouse_name": "Hemp bale warehouse",
            "bale_count": 460,
            "stored_hemp_grams": 55200000,
            "storage_cents": 74500,
            "received_on": "2029-09-20",
        },
    ),
    (
        "hemp_bale_wrapping_order",
        "despatched>wrapped",
        {
            "code": "HBW-71",
            "bale_count": 460,
            "wrapped_hemp_grams": 55200000,
            "wrapping_cents": 86000,
            "ordered_on": "2029-09-22",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_hemp_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
