"""Outcome tests for the cobalt_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "cobalt_consignment",
        "delivered>drummed",
        {
            "reference": "COB-704",
            "product_kind": "cobalt_hydroxide",
            "destination_kind": "battery_precursor_plant",
            "drum_count": 640,
            "freight_cents": 2134000,
            "ship_on": "2029-11-19",
        },
    ),
    (
        "cobalt_feed_lot",
        "loaded>filtered",
        {
            "code": "CFL-17",
            "plant_name": "Copperbelt cobalt plant",
            "drum_count": 640,
            "feed_grams": 160000000,
            "lot_cents": 418000,
            "received_on": "2029-10-21",
        },
    ),
    (
        "cobalt_precipitation_batch",
        "failed>precipitated",
        {
            "code": "CPB-26",
            "reagent_kind": "magnesia",
            "reactor_count": 12,
            "precipitated_grams": 158400000,
            "precipitation_cents": 176000,
            "run_on": "2029-10-25",
        },
    ),
    (
        "cobalt_assay_certificate",
        "retested>analysed",
        {
            "code": "CAC-35",
            "laboratory_name": "Metals assay laboratory",
            "cobalt_grade_bp": 3800,
            "moisture_bp": 1240,
            "sample_count": 46,
            "assay_cents": 72000,
            "sampled_on": "2029-10-29",
        },
    ),
    (
        "cobalt_sulfate_crystallisation_run",
        "failed>crystallising",
        {
            "code": "CCR-44",
            "crystal_kind": "heptahydrate",
            "crystalliser_count": 8,
            "crystal_grams": 96000000,
            "crystallisation_cents": 143000,
            "run_on": "2029-11-02",
        },
    ),
    (
        "cobalt_due_diligence_declaration",
        "rejected>declared",
        {
            "code": "CDD-53",
            "audit_scheme": "oecd",
            "mine_count": 4,
            "declaration_cents": 38000,
            "declared_on": "2029-11-06",
        },
    ),
    (
        "cobalt_bonded_warehouse_receipt",
        "damaged>received",
        {
            "code": "CWR-62",
            "warehouse_name": "Bonded cobalt drum store",
            "drum_count": 640,
            "stored_weight_grams": 160000000,
            "storage_cents": 119000,
            "received_on": "2029-11-10",
        },
    ),
    (
        "cobalt_drumming_order",
        "despatched>filled",
        {
            "code": "CDO-71",
            "drum_count": 640,
            "drummed_grams": 160000000,
            "drumming_cents": 107000,
            "ordered_on": "2029-11-14",
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_cobalt_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
