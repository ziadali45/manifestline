"""Exact outcomes for the specialist bulk-mineral calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_battery_minerals import (
    REGISTRY,
    ammonia_refrigerated_storage_cents,
    copper_concentrate_payable_cents,
    graphite_flake_purity_cents,
    gypsum_calcining_cents,
    lithium_carbonate_equivalent_cents,
    manganese_ore_premium_cents,
    methanol_bunkering_stem_cents,
    phosphate_rock_grade_cents,
    potash_granular_nutrient_cents,
    rare_earth_oxide_payable_cents,
    salt_iodisation_cents,
    soda_ash_bagging_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "ammonia-refrigerated-storage",
        "copper-concentrate-payable",
        "graphite-flake-purity",
        "gypsum-calcining",
        "lithium-carbonate-equivalent",
        "manganese-ore-premium",
        "methanol-bunkering-stem",
        "phosphate-rock-grade",
        "potash-granular-nutrient",
        "rare-earth-oxide-payable",
        "salt-iodisation",
        "soda-ash-bagging",
    ]
    assert REGISTRY["copper-concentrate-payable"].params == (
        "grams",
        "moisture_bp",
        "copper_bp",
        "payable_bp",
        "copper_tonne_cents",
        "treatment_tonne_cents",
    )
    assert REGISTRY["potash-granular-nutrient"].params == (
        "grams",
        "k2o_bp",
        "nutrient_tonne_cents",
        "granular_premium_bp",
        "fines_bp",
        "wagon_grams",
        "wagon_cents",
    )


def test_lithium_carbonate_equivalent() -> None:
    # 850 t of brine at 0.18% assay and 62% recovery holds 948.6 kg of
    # lithium, 5.049 t LCE billing 6 t at 18,500.00; freight on 850 t.
    assert lithium_carbonate_equivalent_cents(850_000_000, 18, 6200, 1_850_000, 4200) == (
        11_100_000 - 3_570_000
    )
    assert lithium_carbonate_equivalent_cents(1_000_000, 10000, 10000, 1000, 0) == 6000
    with pytest.raises(DomainError) as caught:
        lithium_carbonate_equivalent_cents(850_000_000, 1, 6200, 1_850_000, 4200)
    assert caught.value.message == "brine freight exceeds carbonate equivalent value"


def test_rare_earth_oxide_payable() -> None:
    # 42% TREO on 48.5 t is 20.37 t of oxide, billing 21 t at 42,500.00
    # and 88% payable; 194 drums of 250 kg at 38.50.
    assert rare_earth_oxide_payable_cents(48_500_000, 4200, 8800, 4_250_000, 250_000, 3850) == (
        78_540_000 + 746_900
    )
    assert rare_earth_oxide_payable_cents(250_000, 10000, 10000, 1000, 250_000, 100) == 1100


def test_graphite_flake_purity() -> None:
    # 36.4 t bills 37 t at 920.00; 96.5% purity clears the 95% threshold
    # for a 12.5% premium; 1456 bags of 25 kg at 1.45.
    assert graphite_flake_purity_cents(36_400_000, 9650, 9500, 92000, 1250, 25_000, 145) == (
        3_404_000 + 425_500 + 211_120
    )
    # Below threshold there is no premium, bags still bill.
    assert graphite_flake_purity_cents(1_000_000, 9400, 9500, 92000, 1250, 25_000, 145) == (
        92_000 + 5_800
    )


def test_phosphate_rock_grade() -> None:
    # 62.3 t bills 63 t at 185.00, pro-rata 30.5% P2O5 against the 32%
    # reference (floored), less 3.5% moisture through apply_bp.
    assert phosphate_rock_grade_cents(62_300_000, 3050, 3200, 18500, 350) == (1_110_867 - 38_880)
    assert phosphate_rock_grade_cents(1_000_000, 3200, 3200, 18500, 0) == 18_500
    with pytest.raises(DomainError):
        phosphate_rock_grade_cents(1_000_000, 3200, 0, 18500, 0)


def test_potash_granular_nutrient() -> None:
    # 60.5% K2O on 54.6 t is 33.033 t of nutrient, billing 34 t at
    # 620.00 with 8.5% granular premium and 4.2% fines; two wagons.
    assert potash_granular_nutrient_cents(54_600_000, 6050, 62000, 850, 420, 28_000_000, 64000) == (
        2_108_000 + 179_180 - 88_536 + 128_000
    )
    assert potash_granular_nutrient_cents(1_000_000, 10000, 62000, 0, 0, 28_000_000, 64000) == (
        62_000 + 64_000
    )


def test_ammonia_refrigerated_storage() -> None:
    # 18.4 t bills 19 t for 24 days at 1.85 a tonne-day; boil-off of
    # 0.04% a day is 176.64 kg, replaced as a started tonne at 685.00.
    assert ammonia_refrigerated_storage_cents(18_400_000, 24, 185, 4, 68500) == (84_360 + 68_500)
    assert ammonia_refrigerated_storage_cents(1_000_000, 1, 185, 0, 68500) == 185
    with pytest.raises(DomainError) as caught:
        ammonia_refrigerated_storage_cents(18_400_000, 21, 185, 500, 68500)
    assert caught.value.message == "boil-off cannot exceed the stored cargo"


def test_methanol_bunkering_stem() -> None:
    # 425 t at 485.00 with 18% green premium; 9 barge hours at 1250.00.
    assert methanol_bunkering_stem_cents(425_000_000, 50_000_000, 48500, 1800, 9, 125000) == (
        20_612_500 + 3_710_250 + 1_125_000
    )
    assert methanol_bunkering_stem_cents(1_000_000, 1_000_000, 48500, 0, 0, 125000) == 48_500
    with pytest.raises(DomainError) as caught:
        methanol_bunkering_stem_cents(40_000_000, 50_000_000, 48500, 1800, 9, 125000)
    assert caught.value.message == "stem below barge minimum"


def test_soda_ash_bagging() -> None:
    # 1275 t in 25 kg bags is 51,000 bags at 1.85 and 1275 pallets at
    # 42.00; 0.65% breakage bills 332 whole replacement bags.
    assert soda_ash_bagging_cents(1_275_000_000, 25_000, 185, 40, 4200, 65) == (
        9_435_000 + 5_355_000 + 61_420
    )
    assert soda_ash_bagging_cents(25_000, 25_000, 185, 40, 4200, 0) == 185 + 4200


def test_salt_iodisation() -> None:
    # 38.6 t bills 39 t at 124.00 less 2.8% moisture (rounded through
    # apply_bp); 25 g of iodate a tonne is 975 g, billing 1 kg at 48.50.
    assert salt_iodisation_cents(38_600_000, 12400, 25, 4850, 280) == (483_600 - 13_541 + 4_850)
    assert salt_iodisation_cents(1_000_000, 12400, 0, 4850, 0) == 12_400


def test_gypsum_calcining() -> None:
    # 81% yield on 46.8 t raw is 37.908 t of stucco, billing 38 t at
    # 168.00; 72 kiln hours at 38.50.
    assert gypsum_calcining_cents(46_800_000, 8100, 16800, 72, 3850) == (638_400 - 277_200)
    assert gypsum_calcining_cents(1_000_000, 10000, 16800, 0, 3850) == 16_800
    with pytest.raises(DomainError) as caught:
        gypsum_calcining_cents(46_800_000, 100, 16800, 72, 3850)
    assert caught.value.message == "calcining fuel exceeds stucco value"


def test_copper_concentrate_payable() -> None:
    # 28.5 t at 8% moisture is 26.22 t dry; 28% copper is 7.3416 t at
    # 9250.00, 96.5% payable (rounded through apply_bp); treatment on
    # 27 started dry tonnes at 85.00.
    assert copper_concentrate_payable_cents(28_500_000, 800, 2800, 9650, 925000, 8500) == (
        6_553_296 - 229_500
    )
    assert copper_concentrate_payable_cents(1_000_000, 0, 10000, 10000, 925000, 8500) == (
        925_000 - 8_500
    )
    with pytest.raises(DomainError) as caught:
        copper_concentrate_payable_cents(28_500_000, 800, 50, 9650, 925000, 8500)
    assert caught.value.message == "treatment charges exceed payable copper value"


def test_manganese_ore_premium() -> None:
    # 41.2 t bills 42 t; 46.5% Mn against a 44% base is 250 bp over at
    # 0.12 a bp a tonne on top of 185.00, less 3.2% silica allowance.
    assert manganese_ore_premium_cents(41_200_000, 4650, 4400, 18500, 12, 320) == (903_000 - 28_896)
    # At or below base grade there is no premium.
    assert manganese_ore_premium_cents(1_000_000, 4300, 4400, 18500, 12, 0) == 18_500


def test_round8_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        salt_iodisation_cents(38_600_000, -1, 25, 4850, 280)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "tonne_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        graphite_flake_purity_cents(36_400_000, 10001, 9500, 92000, 1250, 25_000, 145)
    with pytest.raises(DomainError):
        soda_ash_bagging_cents(0, 25_000, 185, 40, 4200, 65)
