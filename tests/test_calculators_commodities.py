"""Exact outcomes for the commodity calculators (part one).

Called directly, as with round 8: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
"""

import pytest

from manifestline.calculators_commodities import (
    REGISTRY,
    chickpea_calibre_premium_cents,
    coir_fibre_pith_cents,
    flax_fibre_retting_cents,
    hemp_bast_hurd_cents,
    lentil_split_yield_cents,
    maize_drying_shrink_cents,
    millet_dehull_cents,
    quinoa_saponin_wash_cents,
    ramie_degummed_cents,
    sesame_moisture_shrink_cents,
    sisal_leaf_fibre_cents,
    sorghum_tannin_discount_cents,
    soybean_crush_cents,
    tea_made_outturn_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "chickpea-calibre-premium",
        "coir-fibre-pith",
        "flax-fibre-retting",
        "hemp-bast-hurd",
        "lentil-split-yield",
        "maize-drying-shrink",
        "millet-dehull",
        "quinoa-saponin-wash",
        "ramie-degummed",
        "sesame-moisture-shrink",
        "sisal-leaf-fibre",
        "sorghum-tannin-discount",
        "soybean-crush",
        "tea-made-outturn",
    ]
    assert REGISTRY["maize-drying-shrink"].params == (
        "grams",
        "moisture_bp",
        "standard_bp",
        "tonne_cents",
        "drying_cents_per_tonne_point",
    )


def test_tea_made_outturn() -> None:
    # 50 t green leaf at 22% outturn is 11 t made tea at 3500.00, less
    # 2% moisture; 220 chests of 50 kg at 12.00.
    assert tea_made_outturn_cents(50_000_000, 2200, 350000, 200, 50_000, 1200) == (
        3_850_000 - 77_000 + 264_000
    )
    assert tea_made_outturn_cents(1_000_000, 10000, 1000, 0, 50_000, 100) == 3000
    with pytest.raises(DomainError) as caught:
        tea_made_outturn_cents(1000, 1, 350000, 200, 50_000, 1200)
    assert caught.value.message == "outturn yields no made tea"


def test_sesame_moisture_shrink() -> None:
    # 40 t at 14% shrinks to 37.391 t at the 8% standard, billing 38 t
    # at 1800.00 less 1.5% foreign matter; 1496 started 25 kg bags.
    assert sesame_moisture_shrink_cents(40_000_000, 1400, 800, 180000, 150, 25_000, 90) == (
        6_840_000 - 102_600 + 134_640
    )
    with pytest.raises(DomainError):
        sesame_moisture_shrink_cents(40_000_000, 1400, 10000, 180000, 150, 25_000, 90)


def test_flax_fibre_retting() -> None:
    # 12% fibre on 80 t straw is 9.6 t, billing 10 t at 2200.00;
    # retting on 80 straw tonnes at 90.00.
    assert flax_fibre_retting_cents(80_000_000, 1200, 220000, 9000) == 2_200_000 - 720_000
    with pytest.raises(DomainError) as caught:
        flax_fibre_retting_cents(80_000_000, 100, 220000, 9000)
    assert caught.value.message == "retting charges exceed flax fibre value"


def test_hemp_bast_hurd() -> None:
    # 25% bast and 55% hurd on 60 t stalk: 15 t at 1800.00 and 33 t at
    # 450.00, less decortication on 60 t at 120.00.
    assert hemp_bast_hurd_cents(60_000_000, 2500, 5500, 180000, 45000, 12000) == (
        2_700_000 + 1_485_000 - 720_000
    )
    with pytest.raises(DomainError):
        hemp_bast_hurd_cents(60_000_000, 6000, 5500, 180000, 45000, 12000)


def test_sisal_leaf_fibre() -> None:
    # 4% fibre on 500 t leaf is 20 t at 1500.00 less 3% drying;
    # 80 bales of 250 kg at 25.00.
    assert sisal_leaf_fibre_cents(500_000_000, 400, 150000, 300, 250_000, 2500) == (
        3_000_000 - 90_000 + 200_000
    )
    with pytest.raises(DomainError):
        sisal_leaf_fibre_cents(1000, 1, 150000, 300, 250_000, 2500)


def test_coir_fibre_pith() -> None:
    # 30% fibre on 100 t husk is 30 t at 900.00; 50% pith is 10,000
    # started 5 kg blocks at 1.80.
    assert coir_fibre_pith_cents(100_000_000, 3000, 5000, 90000, 5_000, 180) == (
        2_700_000 + 1_800_000
    )
    with pytest.raises(DomainError):
        coir_fibre_pith_cents(100_000_000, 6000, 5000, 90000, 5_000, 180)


def test_ramie_degummed() -> None:
    # 18% degummed yield on 30 t stalk is 5.4 t, billing 6 t at
    # 3200.00; degumming on 30 t at 210.00.
    assert ramie_degummed_cents(30_000_000, 1800, 320000, 21000) == 1_920_000 - 630_000
    with pytest.raises(DomainError) as caught:
        ramie_degummed_cents(30_000_000, 100, 320000, 21000)
    assert caught.value.message == "degumming charges exceed ramie fibre value"


def test_quinoa_saponin_wash() -> None:
    # 25 t at 16% shrinks to 23.864 t at 12%, wash loss 4% leaves
    # 22.909 t billing 23 t at 2800.00; 917 started 25 kg bags.
    assert quinoa_saponin_wash_cents(25_000_000, 1600, 1200, 400, 280000, 25_000, 110) == (
        6_440_000 + 100_870
    )
    with pytest.raises(DomainError):
        quinoa_saponin_wash_cents(25_000_000, 1600, 10000, 400, 280000, 25_000, 110)


def test_lentil_split_yield() -> None:
    # 72% splits on 40 t is 28.8 t billing 29 t at 950.00; 18% hull
    # bills 8 t at 120.00; milling on 40 t at 65.00.
    assert lentil_split_yield_cents(40_000_000, 7200, 95000, 1800, 12000, 6500) == (
        2_755_000 + 96_000 - 260_000
    )
    with pytest.raises(DomainError):
        lentil_split_yield_cents(40_000_000, 9000, 95000, 1800, 12000, 6500)


def test_chickpea_calibre_premium() -> None:
    # 36.5 t bills 37 t at 1100.00; 36 seeds/100 g clears the 40
    # threshold for 6%, less 2.5% moisture; 1460 bags of 25 kg.
    assert (
        chickpea_calibre_premium_cents(36_500_000, 110000, 600, 36, 40, 250, 25_000, 95)
        == 4_070_000 + 244_200 - 101_750 + 138_700
    )
    # Smaller seed (50/100 g) earns no premium.
    assert (
        chickpea_calibre_premium_cents(36_500_000, 110000, 600, 50, 40, 250, 25_000, 95)
        == 4_070_000 - 101_750 + 138_700
    )


def test_soybean_crush() -> None:
    # 18.5% oil on 100 t bills 19 t at 1100.00; 78% meal at 420.00;
    # crush on 100 t at 180.00.
    assert soybean_crush_cents(100_000_000, 1850, 7800, 110000, 42000, 18000) == (
        2_090_000 + 3_276_000 - 1_800_000
    )
    with pytest.raises(DomainError) as caught:
        soybean_crush_cents(100_000_000, 100, 100, 110000, 42000, 18000)
    assert caught.value.message == "crush charges exceed soybean product value"


def test_maize_drying_shrink() -> None:
    # 80 t at 20% shrinks to 74.419 t at 14%, billing 75 t at 240.00;
    # drying 6 points on 80 t at 1.80 a tonne-point.
    assert maize_drying_shrink_cents(80_000_000, 2000, 1400, 24000, 180) == (1_800_000 - 86_400)
    # At standard moisture there is no shrink and no drying charge.
    assert maize_drying_shrink_cents(80_000_000, 1400, 1400, 24000, 180) == 1_920_000
    with pytest.raises(DomainError) as caught:
        maize_drying_shrink_cents(80_000_000, 9000, 1400, 24000, 180)
    assert caught.value.message == "drying charges exceed maize value"


def test_sorghum_tannin_discount() -> None:
    # 55.2 t bills 56 t at 260.00; 1.8% tannin over the 1% threshold
    # takes 5%, foreign matter 2%; two 28 t wagons at 580.00.
    assert (
        sorghum_tannin_discount_cents(55_200_000, 26000, 180, 100, 500, 200, 28_000_000, 58000)
        == 1_456_000 - 72_800 - 29_120 + 116_000
    )
    assert (
        sorghum_tannin_discount_cents(55_200_000, 26000, 80, 100, 500, 200, 28_000_000, 58000)
        == 1_456_000 - 29_120 + 116_000
    )


def test_millet_dehull() -> None:
    # 68% hulled on 20 t bills 14 t at 680.00; 22% bran bills 5 t at
    # 90.00; milling on 20 t at 75.00.
    assert millet_dehull_cents(20_000_000, 6800, 68000, 2200, 9000, 7500) == (
        952_000 + 45_000 - 150_000
    )
    with pytest.raises(DomainError) as caught:
        millet_dehull_cents(20_000_000, 100, 68000, 100, 9000, 7500)
    assert caught.value.message == "milling charges exceed hulled millet value"


def test_commodities_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        tea_made_outturn_cents(50_000_000, 2200, -1, 200, 50_000, 1200)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "tonne_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        flax_fibre_retting_cents(80_000_000, 10001, 220000, 9000)
    with pytest.raises(DomainError):
        soybean_crush_cents(0, 1850, 7800, 110000, 42000, 18000)
