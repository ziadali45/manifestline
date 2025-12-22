"""Outcome tests for the feldspar_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "feldspar_consignment",
        "cancelled>contracted",
        {
            "reference": 'FEL-518',
            "feldspar_kind": 'potash',
            "product_kind": 'ceramic_glaze',
            "bulk_bag_count": 560,
            "freight_cents": 7920000,
            "ship_on": '2029-11-08',
        },
    ),
    (
        "feldspar_ore_lot",
        "rejected>received",
        {
            "code": 'FELL-17',
            "mine_name": 'Milas feldspar mine',
            "bulk_bag_count": 560,
            "ore_grams": 50400000,
            "lot_cents": 418000,
            "received_on": '2029-08-21',
        },
    ),
    (
        "feldspar_flotation_batch",
        "queued>failed",
        {
            "code": 'FELP-26',
            "plant_name": 'Flotation plant north',
            "cell_count": 18,
            "floated_grams": 48600000,
            "flotation_cents": 132000,
            "floated_on": '2029-10-19',
        },
    ),
    (
        "feldspar_alkali_assay",
        "retested>sampled",
        {
            "code": 'FELA-35',
            "potash_bp": 1080,
            "soda_bp": 320,
            "sample_count": 28,
            "assay_cents": 46000,
            "tested_on": '2029-08-28',
        },
    ),
    (
        "feldspar_milling_run",
        "queued>failed",
        {
            "code": 'FELR-44',
            "mill_kind": 'ball',
            "mill_count": 3,
            "milled_grams": 46200000,
            "milling_cents": 108000,
            "milled_on": '2029-10-24',
        },
    ),
    (
        "feldspar_export_declaration",
        "rejected>drafted",
        {
            "code": 'FELD-53',
            "declaration_kind": 'alkali_content',
            "mine_count": 4,
            "declaration_cents": 33000,
            "declared_on": '2029-09-08',
        },
    ),
    (
        "feldspar_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'FELW-62',
            "warehouse_name": 'Feldspar bulk bag warehouse',
            "bulk_bag_count": 560,
            "stored_weight_grams": 47600000,
            "storage_cents": 58000,
            "received_on": '2029-09-11',
        },
    ),
    (
        "feldspar_bagging_order",
        "cancelled>requested",
        {
            "code": 'FELO-71',
            "bulk_bag_count": 560,
            "bagged_grams": 47600000,
            "bagging_cents": 71000,
            "ordered_on": '2029-09-15',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_feldspar_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
