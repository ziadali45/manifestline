"""Outcome tests for the lead_concentrate_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "lead_concentrate_consignment",
        "cancelled>contracted",
        {
            "reference": 'PBC-704',
            "concentrate_kind": 'silver_bearing',
            "destination_kind": 'primary_smelter',
            "bag_count": 1080,
            "freight_cents": 1598000,
            "ship_on": '2029-10-17',
        },
    ),
    (
        "lead_concentrate_stockpile_lot",
        "rejected>received",
        {
            "code": 'PSL-17',
            "terminal_name": 'Sealed concentrate terminal',
            "bag_count": 1080,
            "concentrate_grams": 1188000000,
            "lot_cents": 341000,
            "received_on": '2029-09-18',
        },
    ),
    (
        "lead_concentrate_dust_control_run",
        "planned>failed",
        {
            "code": 'PDC-26',
            "suppression_kind": 'enclosed_transfer',
            "nozzle_count": 28,
            "suppressant_grams": 840000,
            "control_cents": 92000,
            "run_on": '2029-09-22',
        },
    ),
    (
        "lead_concentrate_assay_certificate",
        "umpired>sampled",
        {
            "code": 'PAC-35',
            "lead_grade_bp": 6400,
            "moisture_bp": 610,
            "sample_count": 40,
            "assay_cents": 68000,
            "assayed_on": '2029-09-26',
        },
    ),
    (
        "lead_concentrate_hygiene_inspection",
        "reinspected>scheduled",
        {
            "code": 'PHI-44',
            "inspection_kind": 'dust',
            "exposure_bp": 38,
            "sample_count": 64,
            "inspection_cents": 54000,
            "inspected_on": '2029-09-30',
        },
    ),
    (
        "lead_concentrate_hazard_declaration",
        "rejected>drafted",
        {
            "code": 'PHD-53',
            "hazard_class": 'environmental_hazard',
            "document_count": 11,
            "declaration_cents": 29000,
            "declared_on": '2029-10-04',
        },
    ),
    (
        "lead_concentrate_bonded_receipt",
        "contaminated>expected",
        {
            "code": 'PBR-62',
            "warehouse_name": 'Bonded lead concentrate store',
            "bag_count": 1080,
            "stored_weight_grams": 1188000000,
            "storage_cents": 132000,
            "received_on": '2029-10-08',
        },
    ),
    (
        "lead_concentrate_sealed_bagging_order",
        "cancelled>requested",
        {
            "code": 'PSB-71',
            "bag_count": 1080,
            "sealed_grams": 1188000000,
            "bagging_cents": 154000,
            "ordered_on": '2029-10-12',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_lead_concentrate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
