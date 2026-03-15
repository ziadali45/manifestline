"""Exact outcomes for the commodity calculators (part two).

Called directly, as with round 8: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
"""

import pytest

from manifestline.calculators_commodities2 import (
    REGISTRY,
    bentonite_activation_cents,
    cobalt_hydroxide_payable_cents,
    feldspar_alkali_premium_cents,
    kaolin_washed_brightness_cents,
    lead_concentrate_deduction_cents,
    limestone_cao_yield_cents,
    molybdenum_oxide_roasting_cents,
    perlite_expansion_cents,
    silica_sand_purity_cents,
    slate_slab_yield_cents,
    tin_concentrate_recovery_cents,
    tungsten_apt_conversion_cents,
    vanadium_slag_leach_cents,
    zinc_concentrate_payable_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "bentonite-activation",
        "cobalt-hydroxide-payable",
        "feldspar-alkali-premium",
        "kaolin-washed-brightness",
        "lead-concentrate-deduction",
        "limestone-cao-yield",
        "molybdenum-oxide-roasting",
        "perlite-expansion",
        "silica-sand-purity",
        "slate-slab-yield",
        "tin-concentrate-recovery",
        "tungsten-apt-conversion",
        "vanadium-slag-leach",
        "zinc-concentrate-payable",
    ]
    assert REGISTRY["zinc-concentrate-payable"].params == (
        "grams",
        "moisture_bp",
        "zinc_bp",
        "payable_bp",
        "zinc_tonne_cents",
        "treatment_tonne_cents",
        "silver_tonne_cents",
    )


def test_zinc_concentrate_payable() -> None:
    # 30 t at 10% moisture is 27 t dry; 52% zinc is 14.04 t at 2600.00,
    # 85% payable; silver credit 42.00 and treatment 180.00 a dry tonne.
    assert (
        zinc_concentrate_payable_cents(30_000_000, 1000, 5200, 8500, 260000, 18000, 4200)
        == 3_102_840 + 113_400 - 486_000
    )
    with pytest.raises(DomainError) as caught:
        zinc_concentrate_payable_cents(30_000_000, 1000, 100, 8500, 260000, 18000, 0)
    assert caught.value.message == "treatment charges exceed payable zinc value"


def test_lead_concentrate_deduction() -> None:
    # 25 t at 8% moisture is 23 t dry; 62% lead less the 3-point
    # deduction pays on 59%, 13.57 t at 2100.00; treatment 150.00/dry t.
    assert (
        lead_concentrate_deduction_cents(25_000_000, 800, 6200, 300, 210000, 15000)
        == 2_849_700 - 345_000
    )
    # Grade at or below the deduction pays nothing.
    with pytest.raises(DomainError):
        lead_concentrate_deduction_cents(25_000_000, 800, 300, 300, 210000, 15000)


def test_tin_concentrate_recovery() -> None:
    # 72% tin on 12.5 t is 9 t contained, 96% recovered is 8.64 t at
    # 32000.00 pro-rata; smelting on 13 started tonnes at 450.00.
    assert tin_concentrate_recovery_cents(12_500_000, 7200, 9600, 3_200_000, 45000) == (
        27_648_000 - 585_000
    )
    with pytest.raises(DomainError) as caught:
        tin_concentrate_recovery_cents(12_500_000, 100, 9600, 3_200_000, 45000)
    assert caught.value.message == "smelting charges exceed recovered tin value"


def test_cobalt_hydroxide_payable() -> None:
    # 18 t at 40% moisture is 10.8 t dry; 38% cobalt is 4.104 t at
    # 35000.00, 80% payable; freight on 18 wet tonnes at 220.00.
    assert (
        cobalt_hydroxide_payable_cents(18_000_000, 4000, 3800, 8000, 3_500_000, 22000)
        == 11_491_200 - 396_000
    )
    with pytest.raises(DomainError) as caught:
        cobalt_hydroxide_payable_cents(18_000_000, 4000, 10, 8000, 3_500_000, 22000)
    assert caught.value.message == "freight exceeds payable cobalt value"


def test_tungsten_apt_conversion() -> None:
    # 65% WO3 on 20 t is 13 t, 92% recovered is 11.96 t, 1.13x to APT
    # is 13.515 t billing 14 t at 28000.00; conversion 650.00 a tonne.
    assert tungsten_apt_conversion_cents(20_000_000, 6500, 9200, 2_800_000, 65000) == (
        39_200_000 - 1_300_000
    )
    with pytest.raises(DomainError) as caught:
        tungsten_apt_conversion_cents(20_000_000, 0, 9200, 2_800_000, 65000)
    assert caught.value.message == "conversion charges exceed APT value"


def test_molybdenum_oxide_roasting() -> None:
    # 54% Mo on 15 t is 8.1 t, 97% recovered is 7.857 t, 1.5x to oxide
    # is 11.786 t billing 12 t at 19000.00; roasting 380.00 a tonne.
    assert molybdenum_oxide_roasting_cents(15_000_000, 5400, 9700, 1_900_000, 38000) == (
        22_800_000 - 570_000
    )
    with pytest.raises(DomainError) as caught:
        molybdenum_oxide_roasting_cents(15_000_000, 0, 9700, 1_900_000, 38000)
    assert caught.value.message == "roasting charges exceed molybdenum oxide value"


def test_vanadium_slag_leach() -> None:
    # 18% V2O5 on 40 t slag is 7.2 t, 85% recovered is 6.12 t billing
    # 7 t at 14000.00; leaching on 40 t at 160.00.
    assert vanadium_slag_leach_cents(40_000_000, 1800, 8500, 1_400_000, 16000) == (
        9_800_000 - 640_000
    )
    with pytest.raises(DomainError) as caught:
        vanadium_slag_leach_cents(40_000_000, 0, 8500, 1_400_000, 16000)
    assert caught.value.message == "leaching charges exceed recovered V2O5 value"


def test_slate_slab_yield() -> None:
    # 35% slab yield on 60 t block is 21 t at 480.00; 39 t of waste
    # disposed at 35.00 a tonne.
    assert slate_slab_yield_cents(60_000_000, 3500, 48000, 3500) == 1_008_000 - 136_500
    with pytest.raises(DomainError) as caught:
        slate_slab_yield_cents(60_000_000, 100, 48000, 3500)
    assert caught.value.message == "waste disposal exceeds slate slab value"


def test_limestone_cao_yield() -> None:
    # 94% CaCO3 on 200 t is 188 t contained, 56% to CaO is 105.28 t
    # billing 106 t at 380.00; quarrying on 200 t at 42.00.
    assert limestone_cao_yield_cents(200_000_000, 9400, 38000, 4200) == (4_028_000 - 840_000)
    with pytest.raises(DomainError) as caught:
        limestone_cao_yield_cents(200_000_000, 100, 38000, 4200)
    assert caught.value.message == "quarrying charges exceed limestone CaO value"


def test_silica_sand_purity() -> None:
    # 90 t at 320.00; 99.2% SiO2 clears 99% for 10%; 0.8% iron over
    # the 0.5% limit takes 4%; washing on 90 t at 45.00.
    assert (
        silica_sand_purity_cents(90_000_000, 9920, 9900, 32000, 1000, 80, 50, 400, 4500)
        == 2_880_000 + 288_000 - 115_200 - 405_000
    )
    # Clean sand below the silica threshold: neither premium nor penalty.
    assert (
        silica_sand_purity_cents(90_000_000, 9800, 9900, 32000, 1000, 40, 50, 400, 4500)
        == 2_880_000 - 405_000
    )


def test_feldspar_alkali_premium() -> None:
    # 45.5 t bills 46 t; alkali 8.2% + 3.4% is 160 bp over the 10%
    # base at 0.25 a bp a tonne on 280.00, less 3% iron allowance.
    assert feldspar_alkali_premium_cents(45_500_000, 820, 340, 1000, 28000, 25, 300) == (
        1_472_000 - 44_160
    )
    assert feldspar_alkali_premium_cents(1_000_000, 500, 300, 1000, 28000, 25, 0) == 28_000
    with pytest.raises(DomainError):
        feldspar_alkali_premium_cents(45_500_000, 9000, 3400, 1000, 28000, 25, 300)


def test_kaolin_washed_brightness() -> None:
    # 45% washed yield on 80 t crude is 36 t at 950.00; 88% brightness
    # clears 85% for 8%; 1440 bags of 25 kg at 0.85.
    assert (
        kaolin_washed_brightness_cents(80_000_000, 4500, 8800, 8500, 95000, 800, 25_000, 85)
        == 3_420_000 + 273_600 + 122_400
    )
    with pytest.raises(DomainError):
        kaolin_washed_brightness_cents(1000, 1, 8800, 8500, 95000, 800, 25_000, 85)


def test_bentonite_activation() -> None:
    # 38.6 t bills 39 t at 420.00 less 10% moisture; soda ash at
    # 30 kg a tonne is 1170 kg at 0.55.
    assert (
        bentonite_activation_cents(38_600_000, 7500, 6000, 42000, 1000, 30_000, 55)
        == 1_638_000 - 163_800 + 64_350
    )
    with pytest.raises(DomainError) as caught:
        bentonite_activation_cents(38_600_000, 5000, 6000, 42000, 1000, 30_000, 55)
    assert caught.value.message == "below swelling clay minimum"


def test_perlite_expansion() -> None:
    # 92% yield on 30 t crude is 27.6 t expanded; at 100 kg a cubic
    # metre that is 276 m3 at 65.00; 48 furnace hours at 92.00.
    assert perlite_expansion_cents(30_000_000, 9200, 100_000, 6500, 48, 9200) == (
        1_794_000 - 441_600
    )
    with pytest.raises(DomainError) as caught:
        perlite_expansion_cents(30_000_000, 100, 100_000, 6500, 48, 9200)
    assert caught.value.message == "furnace charges exceed expanded perlite value"


def test_commodities2_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        tin_concentrate_recovery_cents(12_500_000, 7200, 9600, -1, 45000)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "tin_tonne_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        zinc_concentrate_payable_cents(30_000_000, 1000, 10001, 8500, 260000, 18000, 4200)
    with pytest.raises(DomainError):
        perlite_expansion_cents(0, 9200, 100_000, 6500, 48, 9200)
