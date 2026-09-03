"""Boundary depth for the industrial freight calculators.

Rows sit on exact fills, one unit past a started billable unit,
zero and full basis-point shares, and zero-priced legs; refusal
rows pin the exact message for every guarded input.
"""

import pytest

from manifestline.calculators_industrial import data_centre_rack_freight_cents as rack
from manifestline.calculators_industrial import medical_imaging_scanner_freight_cents as scanner
from manifestline.calculators_industrial import power_transformer_oil_freight_cents as oil
from manifestline.calculators_industrial import rolling_stock_haulage_cents as haulage
from manifestline.calculators_industrial import semiconductor_esd_freight_cents as esd
from manifestline.calculators_industrial import ship_engine_heavylift_cents as heavylift
from manifestline.calculators_industrial import turbine_blade_escort_cents as blade
from manifestline.errors import DomainError

# (calculator, args, exact cents)
EXACT = [
    (esd, (1, 1, 0, 0, 0, 0), 1),
    (esd, (1, 999, 10_000, 10_000, 1, 1), 1_999),
    (esd, (3, 333, 1, 1, 2, 77), 1_153),
    (esd, (7, 1_250, 1_429, 333, 7, 199), 10_226),
    (esd, (11, 864, 909, 125, 0, 500), 9_515),
    (esd, (17, 2_718, 5_883, 777, 13, 314), 52_611),
    (esd, (29, 1_999, 3_333, 9_999, 29, 1), 77_988),
    (esd, (64, 625, 156, 6_400, 31, 250), 48_150),
    (esd, (101, 101, 99, 99, 100, 101), 20_302),
    (esd, (250, 1_847, 4_000, 825, 249, 417), 580_821),
    (esd, (333, 777, 6_667, 111, 111, 333), 297_627),
    (esd, (840, 2_600, 1_250, 450, 420, 388), 2_359_245),
    (esd, (999, 13, 9_999, 3, 1, 9_999), 22_990),
    (blade, (1, 1, 1, 1, 1, 1, 1), 2),
    (blade, (1, 999_999, 137, 41, 1, 2, 31_000), 67_617),
    (blade, (1, 1_000_000, 137, 41, 3, 2, 31_000), 191_617),
    (blade, (1, 1_000_001, 137, 41, 1, 1, 0), 11_234),
    (blade, (3, 17_400_000, 159, 388, 4, 5, 44_250), 4_154_676),
    (blade, (6, 21_250_000, 88, 731, 6, 4, 52_750), 9_499_984),
    (blade, (9, 12_345_678, 201, 97, 11, 7, 18_900), 3_638_964),
    (blade, (14, 19_999_999, 64, 1_024, 14, 3, 61_125), 20_917_330),
    (blade, (22, 8_500_001, 173, 256, 25, 6, 39_400), 14_236_144),
    (blade, (36, 16_750_000, 149, 542, 36, 8, 47_600), 62_405_874),
    (blade, (5, 3_333_333, 0, 900, 9, 9, 12_345), 999_945),
    (blade, (8, 27_000_000, 111, 1, 8, 1, 99_999), 823_968),
    (blade, (17, 999_983, 271, 63, 19, 11, 7_777), 1_915_634),
    (haulage, (1, 1, 1, 1, 1), 2),
    (haulage, (1, 60_000_000, 60_000_000, 185_000, 12_500), 197_500),
    (haulage, (3, 20_000_000, 60_000_000, 171_300, 9_850), 200_850),
    (haulage, (3, 20_000_001, 60_000_000, 171_300, 9_850), 372_150),
    (haulage, (7, 38_500_000, 55_000_000, 204_750, 11_275), 1_102_675),
    (haulage, (11, 44_444_444, 66_666_666, 98_765, 4_321), 837_651),
    (haulage, (16, 31_250_000, 62_500_000, 150_000, 0), 1_200_000),
    (haulage, (19, 27_777_777, 50_000_000, 0, 13_579), 258_001),
    (haulage, (24, 52_000_000, 52_000_000, 231_400, 16_800), 5_956_800),
    (haulage, (33, 19_400_000, 58_200_000, 123_456, 7_890), 1_618_386),
    (haulage, (48, 41_700_000, 59_900_000, 188_250, 12_475), 6_999_300),
    (haulage, (57, 36_363_636, 72_727_272, 210_100, 9_999), 6_662_843),
    (haulage, (5, 11_111_111, 33_333_333, 77_777, 3_333), 172_219),
    (heavylift, (1, 1, 1, 1, 0), 1),
    (heavylift, (1, 320_000_000, 320_000_000, 485_000, 10_000), 970_000),
    (heavylift, (2, 199_999_999, 200_000_000, 333_333, 333), 688_866),
    (heavylift, (3, 280_500_000, 300_000_000, 512_750, 725), 1_649_773),
    (heavylift, (5, 145_250_000, 160_000_000, 298_400, 1_250), 1_678_500),
    (heavylift, (7, 96_800_000, 100_000_000, 187_650, 1), 1_313_681),
    (heavylift, (9, 410_000_000, 450_000_000, 725_900, 9_999), 13_065_547),
    (heavylift, (12, 264_300_000, 275_000_000, 461_275, 650), 5_895_095),
    (heavylift, (4, 88_888_888, 99_999_999, 123_457, 5), 494_075),
    (heavylift, (6, 175_000_000, 175_000_001, 0, 5_000), 0),
    (heavylift, (15, 132_600_000, 150_000_000, 264_800, 875), 4_319_550),
    (heavylift, (21, 57_400_000, 60_000_000, 141_900, 2_375), 3_687_626),
    (heavylift, (8, 301_250_000, 320_000_000, 499_999, 15), 4_005_992),
    (oil, (1, 1, 0, 1, 1, 1), 2),
    (oil, (1, 30_000_000, 0, 30_000_000, 215_000, 18_500), 233_500),
    (oil, (1, 30_000_001, 0, 30_000_000, 215_000, 18_500), 448_500),
    (oil, (2, 24_000_000, 5_000, 24_000_000, 199_900, 12_750), 225_400),
    (oil, (3, 17_333_333, 3_333, 20_000_000, 176_400, 9_999), 382_797),
    (oil, (6, 28_750_000, 8_750, 25_000_000, 228_600, 21_300), 356_400),
    (oil, (9, 12_400_000, 1_250, 15_000_000, 143_250, 7_425), 1_069_575),
    (oil, (14, 31_600_000, 6_666, 28_000_000, 246_800, 16_975), 1_718_450),
    (oil, (18, 23_900_000, 7_499, 30_000_000, 214_500, 18_475), 1_190_550),
    (oil, (25, 9_876_543, 2_468, 11_111_111, 98_765, 4_321), 1_787_030),
    (oil, (4, 40_000_000, 9_999, 10_000_000, 300_000, 25_000), 400_000),
    (oil, (7, 5_000_001, 9_000, 3_000_000, 111_111, 6_666), 268_884),
    (oil, (11, 19_250_000, 4_321, 17_500_000, 189_300, 13_580), 1_474_480),
    (rack, (1, 1, 1, 1, 0, 1), 1),
    (rack, (1, 12_000_000, 12_000_000, 96_500, 10_000, 7_200), 103_700),
    (rack, (10, 1_200_000, 12_000_000, 91_250, 1_000, 6_850), 98_100),
    (rack, (11, 1_200_000, 12_000_000, 91_250, 1_000, 6_850), 196_200),
    (rack, (17, 987_654, 9_876_540, 78_900, 5_883, 5_432), 217_552),
    (rack, (26, 1_450_000, 14_500_000, 108_400, 3_846, 8_175), 406_950),
    (rack, (39, 725_000, 8_700_000, 64_300, 7_692, 4_960), 406_000),
    (rack, (64, 1_093_750, 10_937_500, 89_700, 156, 7_005), 634_905),
    (rack, (87, 1_318_000, 11_500_000, 102_250, 4_598, 6_640), 1_294_740),
    (rack, (130, 845_000, 9_295_000, 73_800, 9_231, 3_875), 1_354_475),
    (rack, (260, 1_147_000, 12_000_000, 96_475, 4_038, 7_185), 3_166_300),
    (rack, (333, 666_667, 7_333_337, 55_555, 3_003, 2_222), 1_944_405),
    (rack, (7, 2_500_001, 5_000_000, 121_000, 1_429, 9_999), 503_998),
    (scanner, (1, 1, 1, 1, 0, 1), 1),
    (scanner, (1, 9_000_000, 9_000_000, 142_000, 1, 1_850), 143_850),
    (scanner, (1, 8_999_999, 9_000_000, 141_750, 999, 1_849), 143_599),
    (scanner, (2, 6_750_000, 7_500_000, 138_400, 1_000, 1_925), 278_725),
    (scanner, (2, 6_750_001, 7_500_000, 138_400, 1_001, 1_925), 280_650),
    (scanner, (3, 4_820_000, 5_000_000, 97_650, 12_345, 2_410), 324_280),
    (scanner, (5, 7_340_000, 8_250_000, 156_300, 98_765, 1_678), 947_622),
    (scanner, (8, 3_975_000, 4_500_000, 84_900, 250_001, 2_075), 1_200_025),
    (scanner, (11, 5_612_500, 6_000_000, 121_475, 333_333, 1_999), 2_003_891),
    (scanner, (14, 6_793_000, 9_000_000, 141_850, 384_999, 1_851), 2_698_535),
    (scanner, (19, 2_864_000, 3_250_000, 68_200, 47_500, 2_640), 1_422_520),
    (scanner, (23, 8_125_000, 8_500_000, 167_900, 512_750, 1_425), 4_592_725),
    (scanner, (4, 1_234_567, 9_876_543, 0, 0, 9_999), 0),
]

# (calculator, args, exact refusal message; every code is bad_value)
REFUSED = [
    (esd, (0, 100, 0, 0, 0, 0), "cassette_count must be positive"),
    (esd, (5, -1, 0, 0, 0, 0), "cassette_cents cannot be negative"),
    (esd, (5, 100, -1, 0, 0, 0), "shielded share cannot exceed 100%"),
    (esd, (5, 100, 10001, 0, 0, 0), "shielded share cannot exceed 100%"),
    (esd, (5, 100, 0, -1, 0, 0), "shield surcharge share cannot exceed 100%"),
    (esd, (5, 100, 0, 10001, 0, 0), "shield surcharge share cannot exceed 100%"),
    (esd, (5, 100, 0, 0, 6, 0), "more shock loggers than cassettes to carry them"),
    (esd, (5, 100, 0, 0, 0, -1), "logger_cents cannot be negative"),
    (blade, (0, 1000, 10, 10, 1, 1, 100), "blade_count must be positive"),
    (blade, (2, 0, 10, 10, 2, 1, 100), "blade_grams must be positive"),
    (blade, (2, 1000, -1, 10, 2, 1, 100), "tonne_km_cents cannot be negative"),
    (blade, (2, 1000, 10, 0, 2, 1, 100), "distance_km must be positive"),
    (blade, (2, 1000, 10, 10, 1, 1, 100), "every blade needs its own escort vehicle"),
    (blade, (2, 1000, 10, 10, 2, 0, 100), "escort_days must be positive"),
    (blade, (2, 1000, 10, 10, 2, 1, -1), "escort_day_cents cannot be negative"),
    (blade, (2, -5, 10, 10, 2, 1, 100), "blade_grams must be positive"),
    (haulage, (0, 100, 200, 100, 10), "vehicle_count must be positive"),
    (haulage, (2, 0, 200, 100, 10), "vehicle_grams must be positive"),
    (haulage, (2, 100, 0, 100, 10), "wagon_capacity_grams must be positive"),
    (haulage, (2, 201, 200, 100, 10), "a single vehicle exceeds wagon capacity"),
    (haulage, (2, 100, 200, -1, 10), "wagon_cents cannot be negative"),
    (haulage, (2, 100, 200, 100, -1), "brake_test_cents cannot be negative"),
    (haulage, (-1, 100, 200, 100, 10), "vehicle_count must be positive"),
    (haulage, (2, -9, 200, 100, 10), "vehicle_grams must be positive"),
    (heavylift, (0, 100, 200, 100, 0), "engine_count must be positive"),
    (heavylift, (2, 0, 200, 100, 0), "engine_grams must be positive"),
    (heavylift, (2, 100, 0, 100, 0), "crane_capacity_grams must be positive"),
    (heavylift, (2, 201, 200, 100, 0), "a single engine exceeds crane capacity"),
    (heavylift, (2, 100, 200, -1, 0), "lift_cents cannot be negative"),
    (heavylift, (2, 100, 200, 100, -1), "rigging share cannot exceed 100%"),
    (heavylift, (2, 100, 200, 100, 10001), "rigging share cannot exceed 100%"),
    (heavylift, (-3, 100, 200, 100, 0), "engine_count must be positive"),
    (oil, (0, 100, 0, 200, 100, 10), "unit_count must be positive"),
    (oil, (2, 0, 0, 200, 100, 10), "oil_grams_per_unit must be positive"),
    (oil, (2, 100, -1, 200, 100, 10), "retained oil share cannot exceed 100%"),
    (oil, (2, 100, 10001, 200, 100, 10), "retained oil share cannot exceed 100%"),
    (oil, (2, 100, 10000, 200, 100, 10), "retained oil leaves nothing to ship"),
    (oil, (2, 100, 0, 0, 100, 10), "tanker_capacity_grams must be positive"),
    (oil, (2, 100, 0, 200, -1, 10), "tanker_cents cannot be negative"),
    (oil, (2, 100, 0, 200, 100, -1), "spill_kit_cents cannot be negative"),
    (rack, (0, 100, 200, 100, 0, 10), "rack_count must be positive"),
    (rack, (2, 0, 200, 100, 0, 10), "rack_grams must be positive"),
    (rack, (2, 100, 0, 100, 0, 10), "vehicle_capacity_grams must be positive"),
    (rack, (2, 201, 200, 100, 0, 10), "a single rack exceeds vehicle capacity"),
    (rack, (2, 100, 200, -1, 0, 10), "vehicle_cents cannot be negative"),
    (rack, (2, 100, 200, 100, -1, 10), "shock-mounted share cannot exceed 100%"),
    (rack, (2, 100, 200, 100, 10001, 10), "shock-mounted share cannot exceed 100%"),
    (rack, (2, 100, 200, 100, 0, -1), "shock_mount_cents cannot be negative"),
    (scanner, (0, 100, 200, 100, 0, 10), "scanner_count must be positive"),
    (scanner, (2, 0, 200, 100, 0, 10), "scanner_grams must be positive"),
    (scanner, (2, 100, 0, 100, 0, 10), "deck_capacity_grams must be positive"),
    (scanner, (2, 201, 200, 100, 0, 10), "a single scanner exceeds deck capacity"),
    (scanner, (2, 100, 200, -1, 0, 10), "air_ride_cents cannot be negative"),
    (scanner, (2, 100, 200, 100, -1, 10), "coolant_grams cannot be negative"),
    (scanner, (2, 100, 200, 100, 0, -1), "coolant_kg_cents cannot be negative"),
    (scanner, (-2, 100, 200, 100, 0, 10), "scanner_count must be positive"),
]


@pytest.mark.parametrize("calculator,args,expected", EXACT)
def test_calculator_boundaries(calculator, args, expected) -> None:
    assert calculator(*args) == expected


@pytest.mark.parametrize("calculator,args,message", REFUSED)
def test_calculator_refusals(calculator, args, message) -> None:
    with pytest.raises(DomainError) as caught:
        calculator(*args)
    assert (caught.value.code, caught.value.message) == ("bad_value", message)


def test_started_unit_steps_are_exact() -> None:
    # One gram past an exact tonne bills a second tonne-kilometre block.
    assert blade(1, 1_000_001, 137, 41, 1, 1, 0) - blade(1, 1_000_000, 137, 41, 1, 1, 0) == 137 * 41
    # One gram past a wagon fill bills a whole extra wagon.
    assert (
        haulage(3, 20_000_001, 60_000_000, 171_300, 9_850)
        - haulage(3, 20_000_000, 60_000_000, 171_300, 9_850)
        == 171_300
    )
    # One gram past a tanker fill bills a whole extra tanker.
    assert (
        oil(5, 13_333_333, 0, 66_666_664, 150_000, 0)
        - oil(5, 13_333_333, 0, 66_666_665, 150_000, 0)
        == 150_000
    )
    # One gram of coolant past a kilogram bills a second started kilogram.
    assert (
        scanner(2, 6_750_000, 7_500_000, 138_400, 1_001, 1_925)
        - scanner(2, 6_750_000, 7_500_000, 138_400, 1_000, 1_925)
        == 1_925
    )
