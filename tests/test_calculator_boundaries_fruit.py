"""Boundary and refusal depth for the fruit calculators (banana through berry).

Each valid row is the exact cent outcome for its inputs, covering
started-tonne and started-pack rounding at, below and above exact
multiples, zero and full basis-point shares, zero prices and nets
that land exactly on zero. Refusal rows pin the stable code and
message for non-positive quantities, negative prices, shares past
100% and each calculator's own domain refusal.
"""

import pytest

from manifestline import calculators_fruit as fruit
from manifestline.errors import DomainError

# banana_cluster_packout_cents: inputs..., expected cents / refusal message
BANANA_VALID = [
    (2_000_000, 10_000, 123_400, 0, 40_000, 111, 252_350),
    (10_000, 1, 987_600, 0, 7, 333, 987_933),
    (1_000_001, 10_000, 50_000, 0, 1_000_001, 77, 100_077),
    (999_999, 10_000, 50_000, 10_000, 333_333, 91, 273),
    (12_345_678, 8_765, 98_765, 123, 12_345, 67, 1_131_811),
    (5_000_000, 5_000, 80_000, 0, 25_001, 200, 260_000),
    (8_000_000, 6_250, 110_000, 999, 16_000, 350, 604_605),
    (8_000_016, 6_250, 110_000, 1, 16_000, 350, 769_484),
    (64_000_000, 9_999, 142_300, 42, 18_250, 419, 10_538_383),
]
BANANA_REFUSALS = [
    (0, 8_000, 100_000, 100, 18_000, 400, "bunch_grams must be positive"),
    (5_000_000, 8_000, 100_000, 100, 0, 400, "carton_grams must be positive"),
    (5_000_000, 8_000, -1, 100, 18_000, 400, "tonne_cents cannot be negative"),
    (5_000_000, 8_000, 100_000, 100, 18_000, -1, "carton_cents cannot be negative"),
    (5_000_000, 10_001, 100_000, 100, 18_000, 400, "packout share cannot exceed 100%"),
    (9_999, 1, 100_000, 100, 18_000, 400, "packout yields no packed banana clusters"),
    (5_000_000, 0, 100_000, 100, 18_000, 400, "packout yields no packed banana clusters"),
]

# citrus_juice_yield_cents: inputs..., expected cents / refusal message
CITRUS_VALID = [
    (10_000_000, 10_000, 61_000, 0, 17_000, 0, 610_000),
    (10_000_000, 0, 61_000, 10_000, 17_000, 0, 170_000),
    (10_000_000, 6_000, 61_000, 4_000, 17_000, 4_100, 393_000),
    (10_000_000, 6_000, 61_000, 3_999, 17_001, 4_100, 393_004),
    (999_999, 5_000, 40_000, 2_500, 10_000, 1_000, 49_000),
    (1_000_001, 5_000, 40_000, 2_500, 10_000, 1_000, 48_000),
    (23_456_789, 5_432, 54_321, 1_234, 12_345, 2_345, 686_928),
    (6_000_000, 5_000, 20_000, 0, 0, 10_000, 0),
    (6_000_000, 5_000, 20_000, 5_000, 10_000, 15_000, 0),
]
CITRUS_REFUSALS = [
    (0, 5_000, 60_000, 2_000, 15_000, 4_000, "fruit_grams must be positive"),
    (5_000_000, 5_000, -1, 2_000, 15_000, 4_000, "juice_tonne_cents cannot be negative"),
    (5_000_000, 5_000, 60_000, 2_000, -1, 4_000, "peel_tonne_cents cannot be negative"),
    (5_000_000, 5_000, 60_000, 2_000, 15_000, -1, "waxing_tonne_cents cannot be negative"),
    (5_000_000, 10_001, 60_000, 0, 15_000, 4_000, "juice share cannot exceed 100%"),
    (
        5_000_000,
        7_500,
        60_000,
        2_501,
        15_000,
        4_000,
        "juice and peel shares exceed the citrus fruit",
    ),
    (1_000_000, 1_000, 10_000, 0, 15_000, 10_001, "waxing charges exceed citrus product value"),
]

# avocado_dry_matter_premium_cents: inputs..., expected cents / refusal message
AVOCADO_VALID = [
    (1, 100_000, 2_300, 2_300, 0, 4_000, 0, 100_000),
    (1_000_000, 100_000, 2_300, 2_300, 10_000, 1_000_000, 500, 200_500),
    (1_000_001, 100_000, 10_000, 0, 1, 500_000, 250, 200_770),
    (9_876_543, 234_567, 2_999, 2_100, 777, 3_999, 123, 2_831_739),
    (4_000_001, 150_000, 3_000, 3_000, 0, 4_000, 100, 850_100),
    (16_000_000, 200_000, 2_400, 2_400, 250, 8_000, 200, 3_680_000),
    (16_000_001, 200_000, 2_400, 2_399, 250, 8_000, 200, 3_885_200),
    (31_415_926, 271_828, 3_141, 2_718, 314, 4_242, 141, 10_015_875),
    (52_000_000, 310_000, 2_800, 2_000, 1_250, 4_500, 160, 19_983_960),
]
AVOCADO_REFUSALS = [
    (0, 200_000, 2_500, 2_300, 500, 4_000, 100, "grams must be positive"),
    (5_000_000, 200_000, 2_500, 2_300, 500, 0, 100, "tray_grams must be positive"),
    (5_000_000, -1, 2_500, 2_300, 500, 4_000, 100, "tonne_cents cannot be negative"),
    (5_000_000, 200_000, 2_500, 2_300, 500, 4_000, -1, "tray_cents cannot be negative"),
    (5_000_000, 200_000, 2_500, 2_300, 10_001, 4_000, 100, "premium share cannot exceed 100%"),
    (
        5_000_000,
        200_000,
        2_299,
        2_300,
        500,
        4_000,
        100,
        "dry matter is below the avocado export minimum",
    ),
]

# mango_hot_water_cents: inputs..., expected cents / refusal message
MANGO_VALID = [
    (10_000_000, 0, 190_000, 0, 5_000, 300, 2_500_000),
    (10_000, 9_999, 190_000, 0, 3, 271, 190_271),
    (1_000_001, 0, 90_000, 0, 1_000_001, 88, 180_088),
    (999_999, 0, 90_000, 89_999, 333_333, 77, 232),
    (4_000_000, 5_000, 100_000, 50_000, 4_000, 0, 0),
    (4_000_000, 5_000, 100_000, 49_999, 4_000, 10, 5_004),
    (20_000_000, 2_500, 160_000, 10_000, 7_500, 280, 2_760_000),
    (20_000_013, 2_500, 160_000, 10_000, 7_500, 280, 2_910_280),
    (58_000_000, 999, 205_400, 9_876, 6_400, 329, 12_997_374),
]
MANGO_REFUSALS = [
    (0, 800, 190_000, 12_000, 6_000, 300, "grams must be positive"),
    (5_000_000, 800, 190_000, 12_000, 0, 300, "carton_grams must be positive"),
    (5_000_000, 800, -1, 12_000, 6_000, 300, "tonne_cents cannot be negative"),
    (5_000_000, 800, 190_000, -1, 6_000, 300, "treatment_tonne_cents cannot be negative"),
    (5_000_000, 800, 190_000, 12_000, 6_000, -1, "carton_cents cannot be negative"),
    (5_000_000, 10_001, 190_000, 12_000, 6_000, 300, "shrink share cannot exceed 100%"),
    (1_000_000, 5_000, 10_000, 10_001, 6_000, 300, "treatment charges exceed mango fruit value"),
]

# pineapple_crown_trim_cents: inputs..., expected cents / refusal message
PINEAPPLE_VALID = [
    (10_000_000, 0, 95_000, 0, 950_000),
    (10_000, 9_999, 95_000, 0, 95_000),
    (1_000_001, 0, 95_000, 0, 190_000),
    (999_999, 0, 95_000, 94_999, 1),
    (4_000_000, 5_000, 100_000, 50_000, 0),
    (4_000_000, 5_000, 100_000, 49_999, 4),
    (25_000_000, 2_000, 88_000, 7_000, 1_585_000),
    (25_000_012, 2_000, 88_000, 7_000, 1_666_000),
    (91_000_000, 1_234, 102_300, 4_567, 7_768_403),
]
PINEAPPLE_REFUSALS = [
    (0, 1_800, 95_000, 6_800, "fruit_grams must be positive"),
    (5_000_000, 1_800, -1, 6_800, "tonne_cents cannot be negative"),
    (5_000_000, 1_800, 95_000, -1, "trimming_tonne_cents cannot be negative"),
    (5_000_000, 10_001, 95_000, 6_800, "crown share cannot exceed 100%"),
    (5_000_000, 10_000, 95_000, 6_800, "crown share leaves no pineapple fruit"),
    (9_999, 9_999, 95_000, 6_800, "crown share leaves no pineapple fruit"),
    (1_000_000, 5_000, 10_000, 10_001, "trimming charges exceed pineapple fruit value"),
]

# grape_bunch_packout_cents: inputs..., expected cents / refusal message
GRAPE_VALID = [
    (3_000_000, 10_000, 210_000, 0, 10_000, 240, 702_000),
    (20_000, 1, 210_000, 0, 3, 199, 210_199),
    (1_000_001, 10_000, 60_000, 0, 500_000, 63, 120_189),
    (999_999, 10_000, 60_000, 10_000, 333_333, 57, 171),
    (9_876_543, 7_654, 198_765, 432, 7_654, 210, 1_728_907),
    (6_000_000, 5_000, 90_000, 0, 10_001, 150, 315_000),
    (16_000_000, 6_250, 175_000, 888, 8_000, 275, 1_938_350),
    (16_000_016, 6_250, 175_000, 2, 8_000, 275, 2_268_640),
    (55_000_000, 9_998, 231_400, 17, 9_250, 288, 14_417_524),
]
GRAPE_REFUSALS = [
    (0, 8_600, 220_000, 350, 8_500, 265, "bunch_grams must be positive"),
    (5_000_000, 8_600, 220_000, 350, 0, 265, "carton_grams must be positive"),
    (5_000_000, 8_600, -1, 350, 8_500, 265, "tonne_cents cannot be negative"),
    (5_000_000, 8_600, 220_000, 350, 8_500, -1, "carton_cents cannot be negative"),
    (5_000_000, 10_001, 220_000, 350, 8_500, 265, "packout share cannot exceed 100%"),
    (5_000_000, 8_600, 220_000, 10_001, 8_500, 265, "shatter share cannot exceed 100%"),
    (9_999, 1, 220_000, 350, 8_500, 265, "packout yields no packed grape bunches"),
]

# berry_precool_cents: inputs..., expected cents / refusal message
BERRY_VALID = [
    (10_000_000, 0, 400_000, 0, 400, 50, 5_250_000),
    (10_000, 9_999, 400_000, 0, 1, 37, 400_037),
    (1_000_001, 0, 120_000, 0, 1_000_001, 66, 240_066),
    (999_999, 0, 120_000, 119_999, 333_333, 44, 133),
    (4_000_000, 5_000, 100_000, 50_000, 500, 0, 0),
    (4_000_000, 5_000, 100_000, 49_999, 500, 9, 36_004),
    (20_000_000, 1_500, 350_000, 20_000, 500, 55, 7_420_000),
    (20_000_011, 1_500, 350_000, 20_000, 500, 55, 7_750_055),
    (44_000_000, 333, 429_900, 17_777, 450, 52, 22_618_656),
]
BERRY_REFUSALS = [
    (0, 600, 410_000, 18_600, 400, 48, "grams must be positive"),
    (5_000_000, 600, 410_000, 18_600, 0, 48, "punnet_grams must be positive"),
    (5_000_000, 600, -1, 18_600, 400, 48, "tonne_cents cannot be negative"),
    (5_000_000, 600, 410_000, -1, 400, 48, "precooling_tonne_cents cannot be negative"),
    (5_000_000, 600, 410_000, 18_600, 400, -1, "punnet_cents cannot be negative"),
    (5_000_000, 10_001, 410_000, 18_600, 400, 48, "mould share cannot exceed 100%"),
    (1_000_000, 5_000, 10_000, 10_001, 400, 48, "precooling charges exceed berry fruit value"),
]

_TABLES = [
    (fruit.banana_cluster_packout_cents, BANANA_VALID, BANANA_REFUSALS),
    (fruit.citrus_juice_yield_cents, CITRUS_VALID, CITRUS_REFUSALS),
    (fruit.avocado_dry_matter_premium_cents, AVOCADO_VALID, AVOCADO_REFUSALS),
    (fruit.mango_hot_water_cents, MANGO_VALID, MANGO_REFUSALS),
    (fruit.pineapple_crown_trim_cents, PINEAPPLE_VALID, PINEAPPLE_REFUSALS),
    (fruit.grape_bunch_packout_cents, GRAPE_VALID, GRAPE_REFUSALS),
    (fruit.berry_precool_cents, BERRY_VALID, BERRY_REFUSALS),
]
_VALID_CASES = [(fn, row) for fn, rows, _ in _TABLES for row in rows]
_VALID_IDS = [f"{fn.__name__}-{index}" for fn, rows, _ in _TABLES for index in range(len(rows))]
_REFUSAL_CASES = [(fn, row) for fn, _, rows in _TABLES for row in rows]
_REFUSAL_IDS = [f"{fn.__name__}-{index}" for fn, _, rows in _TABLES for index in range(len(rows))]


@pytest.mark.parametrize(("fn", "row"), _VALID_CASES, ids=_VALID_IDS)
def test_calculator_exact_boundary_outcomes(fn, row) -> None:
    assert fn(*row[:-1]) == row[-1]


@pytest.mark.parametrize(("fn", "row"), _REFUSAL_CASES, ids=_REFUSAL_IDS)
def test_calculator_refusals(fn, row) -> None:
    with pytest.raises(DomainError) as caught:
        fn(*row[:-1])
    assert caught.value.code == "bad_value"
    assert caught.value.message == row[-1]


def test_registry_binds_each_calculator_with_its_params() -> None:
    # Both lists follow sorted registry-name order.
    functions = [
        fruit.avocado_dry_matter_premium_cents,
        fruit.banana_cluster_packout_cents,
        fruit.berry_precool_cents,
        fruit.citrus_juice_yield_cents,
        fruit.grape_bunch_packout_cents,
        fruit.mango_hot_water_cents,
        fruit.pineapple_crown_trim_cents,
    ]
    params = [
        "grams tonne_cents dry_matter_bp threshold_bp premium_bp tray_grams tray_cents",
        "bunch_grams packout_bp tonne_cents reject_bp carton_grams carton_cents",
        "grams mould_bp tonne_cents precooling_tonne_cents punnet_grams punnet_cents",
        "fruit_grams juice_bp juice_tonne_cents peel_bp peel_tonne_cents waxing_tonne_cents",
        "bunch_grams packout_bp tonne_cents shatter_bp carton_grams carton_cents",
        "grams shrink_bp tonne_cents treatment_tonne_cents carton_grams carton_cents",
        "fruit_grams crown_bp tonne_cents trimming_tonne_cents",
    ]
    entries = [fruit.REGISTRY[name] for name in sorted(fruit.REGISTRY)]
    assert [entry.func for entry in entries] == functions
    assert [" ".join(entry.params) for entry in entries] == params
