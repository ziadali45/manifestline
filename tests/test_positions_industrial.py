"""Position variants for the industrial consignments.

Rich and sparse variants per area assert the exact position dict
(head fields plus the eight aggregated values), with decoy rows
in uncounted states in the rich variant; empty
consignments from the shared rows, and unknown parents follow.
Child entities follow the catalogue layout of each area: lot,
test, receipt and packing order at fixed positions.
"""

import pytest

from commodity_rows import INDUSTRIAL_ROWS
from conftest import ACTOR, child_walker
from manifestline import catalog
from manifestline import services_industrial as svc
from manifestline.engine import Engine
from manifestline.errors import DomainError

# (area, position service)
AREAS = [
    ("semiconductor_logistics", svc.chip_consignment_position),
    ("wind_turbine_component_logistics", svc.turbine_component_consignment_position),
    ("rail_rolling_stock_logistics", svc.rolling_stock_consignment_position),
    ("ship_engine_logistics", svc.ship_engine_consignment_position),
    ("transformer_logistics", svc.power_transformer_consignment_position),
    ("data_centre_equipment_logistics", svc.data_centre_consignment_position),
    ("medical_imaging_logistics", svc.medical_imaging_consignment_position),
]


def _layout(area: str):
    entities = catalog.by_area(area)
    parent, lot, test, receipt, order = (entities[i] for i in (0, 1, 3, 5, 6))
    kinds = [f.name for f in parent.fields if f.required and f.kind == "enum"]
    count = next(f.name for f in parent.fields if f.kind == "count")
    cents = next(f.name for f in lot.fields if f.kind == "cents")
    grams = next(f.name for f in order.fields if f.kind == "grams")
    return parent, lot, test, receipt, order, kinds, count, cents, grams


def _position(engine, seed, index, head, passed, failed, lots, receipts, orders):
    area, service = AREAS[index]
    parent, lot, test, receipt, order, kinds, count, cents, grams = _layout(area)
    reference, kind_one, kind_two, declared = head
    fields = {"reference": reference, kinds[0]: kind_one, kinds[1]: kind_two}
    if declared is not None:
        fields[count] = declared
    row = seed(parent.name, **fields)
    walk = child_walker(engine, seed, parent.name, row["id"])
    for _ in range(passed):
        walk(test.name, "passed")
    for _ in range(failed):
        walk(test.name, "failed")
    for state, amount, value in lots:
        walk(lot.name, state, **{count: amount, cents: value})
    for state, amount in receipts:
        walk(receipt.name, state, **{count: amount})
    for state, amount, value in orders:
        walk(order.name, state, **{count: amount, grams: value})
    return service(engine, ACTOR, row["id"])


def _keys(index):
    area, _service = AREAS[index]
    _p, _l, _t, _r, _o, _kinds, count, _cents, grams = _layout(area)
    unit = count.removesuffix("_count") + "s"
    return (
        f"accepted_{unit}",
        "accepted_lot_cents",
        f"despatched_{unit}",
        f"despatched_{grams}",
        f"despatched_{unit}_bp",
        f"stored_{unit}",
        "test_pass_bp",
        "failed_tests",
    )


# Rich variants, aligned by area index: head, tests, lots,
# receipts, orders and the eight aggregated position values
RICH_HEADS = [
    ("CHP-731", "memory", "tape_reel", 731),
    ("WTB-731", "nacelle", "deck_barge", 43),
    ("RRS-731", "tram", "flat_wagon", 89),
    ("SEN-731", "two_stroke", "containerised", 23),
    ("PTR-731", "distribution", "barge", 31),
    ("DCE-731", "ups", "racked", 419),
    ("MED-731", "ct", "temperature_controlled", 27),
]
RICH_TESTS = [
    (7, 2),
    (5, 1),
    (8, 3),
    (6, 2),
    (9, 1),
    (11, 4),
    (7, 3),
]
RICH_LOTS = [
    [("accepted", 311, 18_447_300), ("accepted", 197, 11_882_650), ("inspected", 999, 999)],
    [("accepted", 19, 41_208_400), ("accepted", 13, 27_915_900), ("inspected", 999, 999)],
    [("accepted", 37, 58_913_700), ("accepted", 29, 44_207_150), ("inspected", 999, 999)],
    [("accepted", 11, 43_776_900), ("accepted", 7, 26_104_350), ("inspected", 999, 999)],
    [("accepted", 17, 25_391_800), ("accepted", 9, 13_028_450), ("inspected", 999, 999)],
    [("accepted", 173, 20_446_300), ("accepted", 131, 15_802_750), ("inspected", 999, 999)],
    [("accepted", 13, 52_608_400), ("accepted", 8, 31_977_650), ("inspected", 999, 999)],
]
RICH_RECEIPTS = [
    [("stored", 263), ("released", 118), ("expected", 999)],
    [("stored", 17), ("released", 9), ("expected", 999)],
    [("stored", 41), ("released", 23), ("expected", 999)],
    [("stored", 9), ("released", 5), ("expected", 999)],
    [("stored", 13), ("released", 7), ("expected", 999)],
    [("stored", 149), ("released", 67), ("expected", 999)],
    [("stored", 11), ("released", 6), ("expected", 999)],
]
RICH_ORDERS = [
    [
        ("despatched", 402, 91_778_000),
        ("despatched", 121, 27_913_500),
        ("barrier_sealed", 999, 999),
    ],
    [("despatched", 23, 388_410_000_000), ("despatched", 8, 129_870_000_000), ("lashed", 999, 999)],
    [
        ("despatched", 52, 2_184_600_000_000),
        ("despatched", 19, 798_300_000_000),
        ("brake_checked", 999, 999),
    ],
    [
        ("despatched", 14, 3_962_000_000_000),
        ("despatched", 4, 1_105_500_000_000),
        ("crated", 999, 999),
    ],
    [
        ("despatched", 19, 1_216_400_000_000),
        ("despatched", 6, 377_900_000_000),
        ("sheeted", 999, 999),
    ],
    [
        ("despatched", 238, 271_900_000_000),
        ("despatched", 97, 110_350_000_000),
        ("crated", 999, 999),
    ],
    [("despatched", 16, 108_800_000_000), ("despatched", 5, 33_250_000_000), ("crated", 999, 999)],
]
RICH_VALUES = [
    (508, 30_329_950, 523, 119_691_500, 7_155, 381, 7_778, 2),
    (32, 69_124_300, 31, 518_280_000_000, 7_209, 26, 8_333, 1),
    (66, 103_120_850, 71, 2_982_900_000_000, 7_978, 64, 7_273, 3),
    (18, 69_881_250, 18, 5_067_500_000_000, 7_826, 14, 7_500, 2),
    (26, 38_420_250, 25, 1_594_300_000_000, 8_065, 20, 9_000, 1),
    (304, 36_249_050, 335, 382_250_000_000, 7_995, 216, 7_333, 4),
    (21, 84_586_050, 21, 142_050_000_000, 7_778, 17, 7_000, 3),
]


def _expected(index, head, values):
    reference, kind_one, kind_two, declared = head
    area, _service = AREAS[index]
    _p, _l, _t, _r, _o, kinds, count, _cents, _grams = _layout(area)
    fields = {"reference": reference, kinds[0]: kind_one, kinds[1]: kind_two, count: declared}
    return fields | dict(zip(_keys(index), values, strict=True))


@pytest.mark.parametrize("index", range(7), ids=[area for area, _s in AREAS])
def test_position_rich(engine: Engine, seed, index: int) -> None:
    passed, failed = RICH_TESTS[index]
    result = _position(
        engine,
        seed,
        index,
        RICH_HEADS[index],
        passed,
        failed,
        RICH_LOTS[index],
        RICH_RECEIPTS[index],
        RICH_ORDERS[index],
    )
    assert result == _expected(index, RICH_HEADS[index], RICH_VALUES[index])


# Sparse variants, aligned by area index: head, tests, lots,
# receipts, orders and the eight aggregated position values
SPARSE_HEADS = [
    ("CHP-742", "sensor", "wafer_shipper", 97),
    ("WTB-742", "gearbox", "rail_wagon", 11),
    ("RRS-742", "locomotive", "ship_deck", 7),
    ("SEN-742", "auxiliary", "breakbulk", None),
    ("PTR-742", "rectifier", "rail_wagon", 0),
    ("DCE-742", "switchgear", "palletised", 53),
    ("MED-742", "angiography", "shock_mounted", 9),
]
SPARSE_TESTS = [
    (0, 3),
    (4, 0),
    (1, 1),
    (2, 2),
    (0, 0),
    (3, 5),
    (5, 0),
]
SPARSE_LOTS = [
    [("accepted", 41, 2_309_775), ("rejected", 53, 777)],
    [("accepted", 14, 30_664_250)],
    [("accepted", 3, 4_918_625), ("received", 999, 999)],
    [("accepted", 5, 19_847_275)],
    [("accepted", 2, 2_914_675)],
    [("accepted", 61, 7_319_925)],
    [("accepted", 4, 15_884_275), ("rejected", 2, 555)],
]
SPARSE_RECEIPTS = [
    [("released", 29), ("damaged", 999)],
    [("stored", 6)],
    [("received", 5)],
    [("stored", 4), ("released", 1)],
    [("expected", 3)],
    [("released", 44), ("stored", 8)],
    [("damaged", 7)],
]
SPARSE_ORDERS = [
    [("filled", 88, 12_345_000)],
    [("despatched", 13, 201_555_000_000), ("cancelled", 999, 999)],
    [("coupled", 6, 251_000_000_000)],
    [("despatched", 6, 1_688_250_000_000)],
    [("despatched", 1, 63_750_000_000)],
    [("despatched", 71, 80_125_000_000), ("foamed", 999, 999)],
    [("braced", 8, 54_400_000_000)],
]
SPARSE_VALUES = [
    (41, 2_309_775, 0, 0, 0, 29, 0, 3),
    (14, 30_664_250, 13, 201_555_000_000, 11_818, 6, 10_000, 0),
    (3, 4_918_625, 0, 0, 0, 0, 5_000, 1),
    (5, 19_847_275, 6, 1_688_250_000_000, None, 5, 5_000, 2),
    (2, 2_914_675, 1, 63_750_000_000, None, 0, None, 0),
    (61, 7_319_925, 71, 80_125_000_000, 13_396, 52, 3_750, 5),
    (4, 15_884_275, 0, 0, 0, 0, 10_000, 0),
]


@pytest.mark.parametrize("index", range(7), ids=[area for area, _s in AREAS])
def test_position_sparse(engine: Engine, seed, index: int) -> None:
    passed, failed = SPARSE_TESTS[index]
    result = _position(
        engine,
        seed,
        index,
        SPARSE_HEADS[index],
        passed,
        failed,
        SPARSE_LOTS[index],
        SPARSE_RECEIPTS[index],
        SPARSE_ORDERS[index],
    )
    assert result == _expected(index, SPARSE_HEADS[index], SPARSE_VALUES[index])


@pytest.mark.parametrize("index", range(7), ids=[area for area, _s in AREAS])
def test_position_empty_consignment(engine: Engine, seed, index: int) -> None:
    area, service = AREAS[index]
    parent = _layout(area)[0]
    row = INDUSTRIAL_ROWS[parent.name]
    seeded = seed(parent.name, **row)
    head = {k: v for k, v in row.items() if k not in ("freight_cents", "ship_on")}
    expected = head | {key: None if key == "test_pass_bp" else 0 for key in _keys(index)}
    assert service(engine, ACTOR, seeded["id"]) == expected


@pytest.mark.parametrize("index", range(7), ids=[area for area, _s in AREAS])
def test_position_unknown_parent(engine: Engine, index: int) -> None:
    area, service = AREAS[index]
    parent = _layout(area)[0].name
    missing = f"{parent}-999999"
    with pytest.raises(DomainError) as caught:
        service(engine, ACTOR, missing)
    assert (caught.value.code, caught.value.message) == (
        "not_found",
        f"{parent} {missing} not found",
    )
