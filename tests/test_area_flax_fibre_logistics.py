"""Outcome tests for the flax_fibre_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "flax_consignment",
        "delivered>scotched",
        {
            "reference": "FLX-724",
            "retting_kind": "dew_retted",
            "output_kind": "linen_yarn",
            "bale_count": 520,
            "freight_cents": 832000,
            "ship_on": "2029-08-21",
        },
    ),
    (
        "flax_straw_lot",
        "scotched>retted",
        {
            "code": "FSL-17",
            "grower_name": "Normandy flax grower",
            "bale_count": 520,
            "straw_grams": 62400000,
            "straw_cents": 173000,
            "received_on": "2029-07-26",
        },
    ),
    (
        "flax_retting_batch",
        "lifted>dew_retted",
        {
            "code": "FRB-26",
            "field_name": "Retting field west",
            "windrow_count": 180,
            "dew_retted_grams": 58900000,
            "retting_cents": 61500,
            "lifted_on": "2029-08-02",
        },
    ),
    (
        "flax_fineness_assay",
        "remeasured>measured",
        {
            "code": "FFA-35",
            "fibre_fineness_bp": 7250,
            "shive_bp": 420,
            "sample_count": 30,
            "fineness_cents": 39500,
            "measured_on": "2029-08-07",
        },
    ),
    (
        "flax_hackling_run",
        "failed>hackling",
        {
            "code": "FHR-44",
            "hackle_kind": "dressed_line",
            "machine_count": 9,
            "hackled_grams": 41700000,
            "hackling_cents": 134000,
            "hackled_on": "2029-08-12",
        },
    ),
    (
        "flax_origin_declaration",
        "rejected>declared",
        {
            "code": "FOD-53",
            "provenance_kind": "retting_method",
            "farm_count": 46,
            "provenance_cents": 26000,
            "declared_on": "2029-08-15",
        },
    ),
    (
        "flax_warehouse_receipt",
        "damaged>received",
        {
            "code": "FLW-62",
            "warehouse_name": "Flax bale warehouse",
            "bale_count": 520,
            "stored_flax_grams": 62400000,
            "storage_cents": 78000,
            "received_on": "2029-08-18",
        },
    ),
    (
        "flax_bale_pressing_order",
        "despatched>pressed",
        {
            "code": "FBP-71",
            "bale_count": 520,
            "pressed_flax_grams": 62400000,
            "pressing_cents": 89500,
            "ordered_on": "2029-08-20",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_flax_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
