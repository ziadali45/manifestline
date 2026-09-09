"""Boundary and refusal depth for the secure cargo freight calculators.

Expected cents and refusal messages were computed by running the real
calculators; rows use distinct inputs, including started-kilogram,
half-up rounding, floor, share and cross-field edges.
"""

import pytest

from manifestline.calculators_secure_cargo import (
    REGISTRY,
    blood_component_freight_cents,
    bullion_insured_freight_cents,
    currency_vault_freight_cents,
    gemstone_parcel_freight_cents,
    organ_perfusion_freight_cents,
    vaccine_ultracold_freight_cents,
    watch_jewellery_freight_cents,
)
from manifestline.errors import DomainError

# vaccine_ultracold_freight_cents: arguments in registry order, then exact cents.
VACCINE_ROWS = [
    (1, 0, 0, 0, 0, 0, 0, 0),
    (1, 1, 1, 1, 0, 0, 1, 3),
    (3, 2711, 999, 1307, 41, 41, 193, 10019),
    (3, 2711, 1000, 1307, 41, 42, 193, 10019),
    (3, 2711, 1001, 1307, 0, 10000, 193, 11326),
    (7, 4999, 2000, 999, 10000, 10000, 0, 36991),
    (7, 4999, 2001, 999, 9999, 10000, 1, 37997),
    (16, 3125, 15999, 1441, 137, 251, 271, 77392),
    (29, 2873, 16000, 1441, 251, 251, 271, 114232),
    (43, 2609, 43501, 1213, 89, 90, 317, 179190),
]


@pytest.mark.parametrize("row", VACCINE_ROWS)
def test_vaccine_exact_rows(row: tuple[int, ...]) -> None:
    assert vaccine_ultracold_freight_cents(*row[:-1]) == row[-1]


# blood_component_freight_cents: arguments in registry order, then exact cents.
BLOOD_ROWS = [
    (1, 0, 1, 0, 0, 0, 0),
    (1, 1, 1, 1, 10000, 1, 5),
    (2, 1851, 3, 97, 1, 101, 4094),
    (5, 1739, 17, 89, 333, 2501, 13049),
    (11, 1901, 101, 103, 9999, 4999, 67624),
    (13, 1627, 257, 71, 5000, 12345, 71442),
    (23, 2011, 389, 113, 751, 7777, 104762),
    (37, 1499, 541, 67, 125, 3333, 96189),
    (53, 2203, 733, 131, 2500, 10001, 275979),
    (71, 1357, 911, 59, 875, 6543, 169772),
]


@pytest.mark.parametrize("row", BLOOD_ROWS)
def test_blood_exact_rows(row: tuple[int, ...]) -> None:
    assert blood_component_freight_cents(*row[:-1]) == row[-1]


# organ_perfusion_freight_cents: arguments in registry order, then exact cents.
ORGAN_ROWS = [
    (1, 0, 1, 0, 1, 0, 0),
    (1, 1, 1, 1, 1, 10000, 4),
    (2, 12501, 12, 3401, 12, 1, 106637),
    (3, 11999, 11, 3599, 12, 333, 159918),
    (5, 13117, 7, 3107, 24, 9999, 348643),
    (7, 10973, 18, 2711, 18, 500, 439317),
    (11, 14009, 5, 3907, 6, 1250, 415107),
    (13, 9811, 23, 2297, 23, 777, 877621),
    (17, 15239, 9, 4201, 10, 2500, 1127270),
    (19, 8707, 14, 1999, 15, 63, 701559),
]


@pytest.mark.parametrize("row", ORGAN_ROWS)
def test_organ_exact_rows(row: tuple[int, ...]) -> None:
    assert organ_perfusion_freight_cents(*row[:-1]) == row[-1]


# currency_vault_freight_cents: arguments in registry order, then exact cents.
CURRENCY_ROWS = [
    (1, 0, 1, 0, 0, 0),
    (1, 1, 1, 10000, 1, 3),
    (3, 2401, 999999, 1, 101, 7404),
    (7, 2299, 1234567, 35, 25001, 45415),
    (11, 2617, 7654321, 47, 49999, 114761),
    (17, 2101, 9999999, 99, 123457, 258174),
    (23, 2873, 11111111, 13, 77777, 158300),
    (31, 1931, 22222223, 61, 33333, 228750),
    (43, 3109, 33333331, 7, 99991, 257011),
    (59, 1717, 44444443, 83, 55555, 525747),
]


@pytest.mark.parametrize("row", CURRENCY_ROWS)
def test_currency_exact_rows(row: tuple[int, ...]) -> None:
    assert currency_vault_freight_cents(*row[:-1]) == row[-1]


# bullion_insured_freight_cents: arguments in registry order, then exact cents.
BULLION_ROWS = [
    (1, 10000, 1, 10000, 1, 0, 1),
    (10000, 1, 7801, 10000, 1, 1, 7802),
    (12345, 9999, 7811, 45, 3, 6201, 452453),
    (54321, 9167, 7613, 67, 5, 5909, 2569495),
    (98765, 7500, 8107, 29, 7, 6607, 1787727),
    (111111, 5833, 7309, 83, 11, 5407, 3991217),
    (222223, 9990, 7907, 1, 13, 7103, 267874),
    (333331, 4167, 7001, 97, 17, 4801, 9514206),
    (444443, 8333, 8309, 17, 19, 7607, 5375894),
    (555557, 2500, 6703, 59, 23, 4201, 5589364),
]


@pytest.mark.parametrize("row", BULLION_ROWS)
def test_bullion_exact_rows(row: tuple[int, ...]) -> None:
    assert bullion_insured_freight_cents(*row[:-1]) == row[-1]


# gemstone_parcel_freight_cents: arguments in registry order, then exact cents.
GEM_ROWS = [
    (1, 0, 1, 0, 0, 0),
    (1, 1, 1, 10000, 0, 2),
    (1, 1, 1, 0, 10000, 2),
    (3, 3101, 999999, 5000, 5000, 1009303),
    (7, 2909, 1234567, 61, 27, 31227),
    (11, 3313, 7654321, 47, 31, 96146),
    (17, 2707, 9999999, 99, 1, 146019),
    (23, 3527, 11111111, 13, 87, 192232),
    (31, 2503, 22222223, 73, 19, 282037),
    (43, 3733, 33333331, 7, 93, 493852),
]


@pytest.mark.parametrize("row", GEM_ROWS)
def test_gem_exact_rows(row: tuple[int, ...]) -> None:
    assert gemstone_parcel_freight_cents(*row[:-1]) == row[-1]


# watch_jewellery_freight_cents: arguments in registry order, then exact cents.
WATCH_ROWS = [
    (1, 0, 1, 1, 1, 0, 1),
    (1, 1, 1, 1, 1, 10000, 3),
    (3, 1451, 3, 981, 999999, 1, 7396),
    (7, 1327, 19, 1103, 1234567, 55, 37036),
    (11, 1613, 11, 877, 7654321, 67, 78674),
    (17, 1201, 43, 1217, 9999999, 99, 171748),
    (23, 1823, 29, 761, 11111111, 13, 78442),
    (31, 1091, 97, 1319, 22222223, 73, 323986),
    (43, 2039, 43, 647, 33333331, 7, 138831),
    (59, 977, 151, 1423, 44444443, 83, 641405),
]


@pytest.mark.parametrize("row", WATCH_ROWS)
def test_watch_exact_rows(row: tuple[int, ...]) -> None:
    assert watch_jewellery_freight_cents(*row[:-1]) == row[-1]


# Refusals: calculator|arguments|stable code|exact message.
REFUSAL_ROWS = [
    "vaccine|0,31,85,14,111,222,26|bad_value|shipper_count must be positive",
    "vaccine|9,-1,85,14,111,222,26|bad_value|shipper_cents cannot be negative",
    "vaccine|9,31,-1,14,111,222,26|bad_value|dry_ice_grams cannot be negative",
    "vaccine|9,31,85,-2,111,222,26|bad_value|dry_ice_kg_cents cannot be negative",
    "vaccine|9,31,85,14,111,222,-1|bad_value|logger_cents cannot be negative",
    "vaccine|9,31,85,14,-1,222,26|bad_value|excursion share cannot exceed 100%",
    "vaccine|9,31,85,14,10001,222,26|bad_value|excursion share cannot exceed 100%",
    "vaccine|9,31,85,14,111,-1,26|bad_value|threshold share cannot exceed 100%",
    "vaccine|9,31,85,14,111,10001,26|bad_value|threshold share cannot exceed 100%",
    "vaccine|9,31,85,14,223,222,26|bad_value|temperature excursion exceeds the release threshold",
    "vaccine|9,31,85,14,10000,222,26|bad_value|temperature excursion exceeds the release threshold",
    "blood|0,18,32,9,431,90|bad_value|cooler_count must be positive",
    "blood|9,18,0,9,431,90|bad_value|distance_km must be positive",
    "blood|9,-1,32,9,431,90|bad_value|cooler_cents cannot be negative",
    "blood|9,18,32,-1,431,90|bad_value|km_cents cannot be negative",
    "blood|9,18,32,9,431,-1|bad_value|validation_cents cannot be negative",
    "blood|9,18,32,9,-1,90|bad_value|urgency share cannot exceed 100%",
    "blood|9,18,32,9,10001,90|bad_value|urgency share cannot exceed 100%",
    "organ|0,121,8,33,12,431|bad_value|case_count must be positive",
    "organ|4,121,0,33,12,431|bad_value|perfusion_hours must be positive",
    "organ|4,121,8,33,0,431|bad_value|max_hours must be positive",
    "organ|4,-1,8,33,12,431|bad_value|case_cents cannot be negative",
    "organ|4,121,8,-1,12,431|bad_value|hour_cents cannot be negative",
    "organ|4,121,8,33,12,-1|bad_value|standby share cannot exceed 100%",
    "organ|4,121,8,33,12,10001|bad_value|standby share cannot exceed 100%",
    "organ|4,121,13,33,12,431|bad_value|perfusion time exceeds the viable transport window",
    "currency|0,25,97,41,54|bad_value|cassette_count must be positive",
    "currency|9,25,0,41,54|bad_value|declared_cents must be positive",
    "currency|9,-1,97,41,54|bad_value|cassette_cents cannot be negative",
    "currency|9,25,97,41,-1|bad_value|escort_cents cannot be negative",
    "currency|9,25,97,-1,54|bad_value|cover share cannot exceed 100%",
    "currency|9,25,97,10001,54|bad_value|cover share cannot exceed 100%",
    "bullion|0,9167,76,41,6,60|bad_value|grams must be positive",
    "bullion|543,9167,76,41,0,60|bad_value|crate_count must be positive",
    "bullion|543,9167,-1,41,6,60|bad_value|gram_cents cannot be negative",
    "bullion|543,9167,76,41,6,-1|bad_value|crate_cents cannot be negative",
    "bullion|54321,-1,76,41,6,60|bad_value|fineness share cannot exceed 100%",
    "bullion|54321,10001,76,41,6,60|bad_value|fineness share cannot exceed 100%",
    "bullion|54321,9167,76,-1,6,60|bad_value|cover share cannot exceed 100%",
    "bullion|54321,9167,76,10001,6,60|bad_value|cover share cannot exceed 100%",
    "bullion|54321,0,76,41,6,60|bad_value|fineness yields no fine metal",
    "gem|0,32,97,41,23|bad_value|parcel_count must be positive",
    "gem|9,32,0,41,23|bad_value|declared_cents must be positive",
    "gem|9,-1,97,41,23|bad_value|parcel_cents cannot be negative",
    "gem|9,32,97,-1,23|bad_value|cover share cannot exceed 100%",
    "gem|9,32,97,10001,23|bad_value|cover share cannot exceed 100%",
    "gem|9,32,97,41,-1|bad_value|appraisal share cannot exceed 100%",
    "gem|9,32,97,41,10001|bad_value|appraisal share cannot exceed 100%",
    "watch|0,15,13,10,97,41|bad_value|box_count must be positive",
    "watch|9,15,0,10,97,41|bad_value|piece_count must be positive",
    "watch|9,15,13,10,0,41|bad_value|declared_cents must be positive",
    "watch|9,-1,13,10,97,41|bad_value|box_cents cannot be negative",
    "watch|9,15,13,-1,97,41|bad_value|piece_cents cannot be negative",
    "watch|9,15,13,10,97,-1|bad_value|cover share cannot exceed 100%",
    "watch|9,15,13,10,97,10001|bad_value|cover share cannot exceed 100%",
    "watch|9,15,8,10,97,41|bad_value|every presentation box must hold at least one piece",
    "gem|9,32,97,5000,5001|bad_value|cover and appraisal shares exceed the declared value",
    "gem|9,32,97,10000,1|bad_value|cover and appraisal shares exceed the declared value",
    "gem|9,32,97,1,10000|bad_value|cover and appraisal shares exceed the declared value",
    "bullion|9999,1,76,41,6,60|bad_value|fineness yields no fine metal",
    "bullion|1,9167,76,41,6,60|bad_value|fineness yields no fine metal",
]

CALCULATORS = {
    "vaccine": vaccine_ultracold_freight_cents,
    "blood": blood_component_freight_cents,
    "organ": organ_perfusion_freight_cents,
    "currency": currency_vault_freight_cents,
    "bullion": bullion_insured_freight_cents,
    "gem": gemstone_parcel_freight_cents,
    "watch": watch_jewellery_freight_cents,
}


@pytest.mark.parametrize("row", REFUSAL_ROWS)
def test_refusal_rows(row: str) -> None:
    name, args, code, message = row.split("|")
    args = tuple(map(int, args.split(",")))
    with pytest.raises(DomainError) as caught:
        CALCULATORS[name](*args)
    assert (caught.value.code, caught.value.message) == (code, message)


# Registry dispatch reaches the same functions with fresh inputs.
DISPATCH_ROWS = [
    ("vaccine-ultracold-freight", (31, 2903, 31001, 1297, 97, 98, 211), 138038),
    ("blood-component-freight", (31, 1697, 617, 79, 631, 4321), 112066),
    ("organ-perfusion-freight", (6, 11707, 10, 3113, 10, 631), 273240),
    ("currency-vault-freight", (31, 2311, 13579111, 37, 65431), 187315),
    ("bullion-insured-freight", (135791, 8765, 7507, 37, 9, 5701), 3357197),
    ("gemstone-parcel-freight", (31, 3011, 13579111, 37, 21), 172100),
    ("watch-jewellery-freight", (31, 1399, 47, 919, 13579111, 37), 136805),
]


@pytest.mark.parametrize("name,args,expected", DISPATCH_ROWS)
def test_registry_dispatch_exact(name: str, args: tuple[int, ...], expected: int) -> None:
    assert REGISTRY[name].func(*args) == expected
