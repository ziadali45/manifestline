"""Outcome tests for the chickpea_trade_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "chickpea_consignment",
        "cancelled>contracted",
        {
            "reference": 'CHK-753',
            "chickpea_kind": 'kabuli',
            "pack_kind": 'retail_pouch',
            "bag_count": 2800,
            "freight_cents": 1326000,
            "ship_on": '2030-06-14',
        },
    ),
    (
        "chickpea_harvest_lot",
        "rejected>received",
        {
            "code": 'CHL-23',
            "supplier_name": 'Mersin chickpea cooperative',
            "bag_count": 2800,
            "harvest_grams": 70000000,
            "lot_cents": 588000,
            "received_on": '2030-04-28',
        },
    ),
    (
        "chickpea_deskinning_batch",
        "failed>queued",
        {
            "code": 'CDB-34',
            "plant_name": 'Gaziantep deskinning plant',
            "batch_count": 14,
            "deskinned_grams": 64400000,
            "deskinning_cents": 224000,
            "deskinned_on": '2030-05-09',
        },
    ),
    (
        "chickpea_moisture_assay",
        "retested>sampled",
        {
            "code": 'CMA-45',
            "moisture_bp": 1040,
            "damaged_seed_bp": 210,
            "sample_count": 30,
            "assay_cents": 44000,
            "tested_on": '2030-05-15',
        },
    ),
    (
        "chickpea_flour_milling_run",
        "queued>failed",
        {
            "code": 'CFM-56',
            "grind_kind": 'besan',
            "mill_count": 3,
            "milled_grams": 61600000,
            "milling_cents": 196000,
            "milled_on": '2030-05-23',
        },
    ),
    (
        "chickpea_trade_declaration",
        "rejected>drafted",
        {
            "code": 'CTD-67',
            "declaration_kind": 'origin',
            "farm_count": 142,
            "declaration_cents": 32000,
            "declared_on": '2030-05-30',
        },
    ),
    (
        "chickpea_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'CWR-78',
            "warehouse_name": 'Izmir pulse warehouse',
            "bag_count": 2800,
            "stored_weight_grams": 70000000,
            "storage_cents": 118000,
            "received_on": '2030-06-04',
        },
    ),
    (
        "chickpea_packing_order",
        "cancelled>requested",
        {
            "code": 'CPO-89',
            "bag_count": 2800,
            "packed_grams": 70000000,
            "packing_cents": 168000,
            "ordered_on": '2030-06-09',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_chickpea_trade_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
