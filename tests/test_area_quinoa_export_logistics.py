"""Outcome tests for the quinoa_export_logistics catalogue area."""

from conftest import area_cases

BEHAVIOUR_CASES = (
    (
        "quinoa_consignment",
        "cancelled>contracted",
        {
            "reference": 'QNO-731',
            "seed_kind": 'tricolor',
            "pack_kind": 'retail_pouch',
            "bag_count": 2400,
            "freight_cents": 1845000,
            "ship_on": '2030-04-18',
        },
    ),
    (
        "quinoa_harvest_lot",
        "rejected>received",
        {
            "code": 'QHL-19',
            "supplier_name": 'Altiplano quinoa cooperative',
            "bag_count": 2400,
            "harvest_grams": 60000000,
            "lot_cents": 642000,
            "received_on": '2030-03-02',
        },
    ),
    (
        "quinoa_saponin_wash_batch",
        "failed>queued",
        {
            "code": 'QSW-28',
            "wash_station_name": 'Salar wash station',
            "batch_count": 16,
            "washed_grams": 57600000,
            "washing_cents": 198000,
            "washed_on": '2030-03-11',
        },
    ),
    (
        "quinoa_moisture_assay",
        "retested>sampled",
        {
            "code": 'QMA-37',
            "moisture_bp": 1120,
            "saponin_bp": 85,
            "sample_count": 32,
            "assay_cents": 52000,
            "tested_on": '2030-03-16',
        },
    ),
    (
        "quinoa_milling_run",
        "queued>failed",
        {
            "code": 'QMR-46',
            "grind_kind": 'whole_seed',
            "line_count": 4,
            "milled_grams": 55200000,
            "milling_cents": 234000,
            "milled_on": '2030-03-24',
        },
    ),
    (
        "quinoa_export_declaration",
        "rejected>drafted",
        {
            "code": 'QED-55',
            "declaration_kind": 'organic',
            "farm_count": 118,
            "declaration_cents": 41000,
            "declared_on": '2030-04-01',
        },
    ),
    (
        "quinoa_warehouse_receipt",
        "damaged>expected",
        {
            "code": 'QWR-64',
            "warehouse_name": 'Callao quinoa warehouse',
            "bag_count": 2400,
            "stored_weight_grams": 60000000,
            "storage_cents": 126000,
            "received_on": '2030-04-07',
        },
    ),
    (
        "quinoa_packing_order",
        "cancelled>requested",
        {
            "code": 'QPO-73',
            "bag_count": 2400,
            "packed_grams": 60000000,
            "packing_cents": 171000,
            "ordered_on": '2030-04-12',
        },
    ),
)


@area_cases(BEHAVIOUR_CASES)
def test_quinoa_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
