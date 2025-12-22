"""Outcome tests for the sisal_fibre_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "sisal_consignment",
        "delivered>graded",
        {
            "reference": "SIS-744",
            "grade_kind": "ug",
            "output_kind": "baler_twine",
            "bale_count": 610,
            "freight_cents": 884000,
            "ship_on": "2029-10-26",
        },
    ),
    (
        "sisal_leaf_lot",
        "brushed>decorticated",
        {
            "code": "SLL-17",
            "estate_name": "Tanga sisal estate",
            "bale_count": 610,
            "leaf_grams": 76250000,
            "leaf_cents": 189000,
            "received_on": "2029-09-30",
        },
    ),
    (
        "sisal_decortication_batch",
        "failed>feeding",
        {
            "code": "SDB-26",
            "raspador_name": "Raspador shed east",
            "leaf_bundle_count": 2400,
            "washed_fibre_grams": 70100000,
            "raspador_cents": 83500,
            "washed_on": "2029-10-05",
        },
    ),
    (
        "sisal_tensile_assay",
        "retested>clamped",
        {
            "code": "STA-35",
            "elongation_bp": 480,
            "moisture_bp": 1150,
            "sample_count": 28,
            "tensile_cents": 38000,
            "tested_on": "2029-10-10",
        },
    ),
    (
        "sisal_twisting_run",
        "failed>twisting",
        {
            "code": "STR-44",
            "twist_kind": "baler",
            "spindle_count": 96,
            "twisted_grams": 66800000,
            "twisting_cents": 141000,
            "twisted_on": "2029-10-15",
        },
    ),
    (
        "sisal_export_certificate",
        "rejected>declared",
        {
            "code": "SEC-53",
            "certificate_kind": "grade",
            "estate_count": 19,
            "certificate_cents": 27500,
            "declared_on": "2029-10-18",
        },
    ),
    (
        "sisal_warehouse_receipt",
        "damaged>received",
        {
            "code": "SIW-62",
            "warehouse_name": "Sisal bale warehouse",
            "bale_count": 610,
            "stored_sisal_grams": 76250000,
            "storage_cents": 82000,
            "received_on": "2029-10-21",
        },
    ),
    (
        "sisal_bale_pressing_order",
        "despatched>pressed",
        {
            "code": "SBP-71",
            "bale_count": 610,
            "pressed_sisal_grams": 76250000,
            "pressing_cents": 94000,
            "ordered_on": "2029-10-23",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_sisal_fibre_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
