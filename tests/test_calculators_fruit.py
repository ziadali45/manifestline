"""Exact outcomes for the fruit calculators (banana through berry).

Called directly; integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
"""

import pytest

from manifestline.calculators_fruit import (
    REGISTRY,
    avocado_dry_matter_premium_cents,
    banana_cluster_packout_cents,
    berry_precool_cents,
    citrus_juice_yield_cents,
    grape_bunch_packout_cents,
    mango_hot_water_cents,
    pineapple_crown_trim_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "avocado-dry-matter-premium",
        "banana-cluster-packout",
        "berry-precool",
        "citrus-juice-yield",
        "grape-bunch-packout",
        "mango-hot-water",
        "pineapple-crown-trim",
    ]
    assert REGISTRY["avocado-dry-matter-premium"].params == (
        "grams",
        "tonne_cents",
        "dry_matter_bp",
        "threshold_bp",
        "premium_bp",
        "tray_grams",
        "tray_cents",
    )


def test_banana_cluster_packout() -> None:
    # 82% packout on 48 t of bunches is 39.36 t, billing 40 t at
    # 1450.00 less 2.5% rejects; 2187 started 18 kg cartons at 4.20.
    assert banana_cluster_packout_cents(48_000_000, 8_200, 145_000, 250, 18_000, 420) == (
        5_800_000 - 145_000 + 918_540
    )
    assert banana_cluster_packout_cents(1_000_000, 10_000, 1_000, 0, 50_000, 100) == 3000
    with pytest.raises(DomainError) as caught:
        banana_cluster_packout_cents(1_000, 1, 145_000, 250, 18_000, 420)
    assert caught.value.message == "packout yields no packed banana clusters"


def test_citrus_juice_yield() -> None:
    # 48% juice on 60 t bills 29 t at 620.00 and 22% peel bills
    # 14 t at 180.00, less waxing on 60 fruit tonnes at 45.00.
    assert citrus_juice_yield_cents(60_000_000, 4_800, 62_000, 2_200, 18_000, 4_500) == (
        1_798_000 + 252_000 - 270_000
    )
    with pytest.raises(DomainError) as caught:
        citrus_juice_yield_cents(60_000_000, 8_000, 62_000, 3_000, 18_000, 4_500)
    assert caught.value.message == "juice and peel shares exceed the citrus fruit"


def test_avocado_dry_matter_premium() -> None:
    # 24.5 t bills 25 t at 2850.00; dry matter over the 23%
    # threshold earns 6%, and 6125 started 4 kg trays at 1.35.
    assert avocado_dry_matter_premium_cents(24_500_000, 285_000, 2_650, 2_300, 600, 4_000, 135) == (
        7_125_000 + 427_500 + 826_875
    )
    with pytest.raises(DomainError) as caught:
        avocado_dry_matter_premium_cents(24_500_000, 285_000, 2_100, 2_300, 600, 4_000, 135)
    assert caught.value.message == "dry matter is below the avocado export minimum"


def test_mango_hot_water() -> None:
    # 8% shrink on 36 t leaves 33.12 t, billing 34 t at 1980.00
    # less treatment on 36 t at 124.00; 5520 cartons at 3.10.
    assert mango_hot_water_cents(36_000_000, 800, 198_000, 12_400, 6_000, 310) == (
        6_732_000 - 446_400 + 1_711_200
    )
    with pytest.raises(DomainError) as caught:
        mango_hot_water_cents(36_000_000, 10_000, 198_000, 12_400, 6_000, 310)
    assert caught.value.message == "hot water shrink leaves no mango fruit"


def test_pineapple_crown_trim() -> None:
    # 18% crown on 72 t leaves 59.04 t, billing 60 t at 960.00
    # less trimming on 72 fruit tonnes at 68.00.
    assert pineapple_crown_trim_cents(72_000_000, 1_800, 96_000, 6_800) == (5_760_000 - 489_600)
    with pytest.raises(DomainError) as caught:
        pineapple_crown_trim_cents(72_000_000, 10_000, 96_000, 6_800)
    assert caught.value.message == "crown share leaves no pineapple fruit"


def test_grape_bunch_packout() -> None:
    # 86% packout on 42 t is 36.12 t, billing 37 t at 2240.00
    # less 3.5% shatter; 4250 started 8.5 kg cartons at 2.65.
    assert grape_bunch_packout_cents(42_000_000, 8_600, 224_000, 350, 8_500, 265) == (
        8_288_000 - 290_080 + 1_126_250
    )
    with pytest.raises(DomainError) as caught:
        grape_bunch_packout_cents(1_000, 1, 224_000, 350, 8_500, 265)
    assert caught.value.message == "packout yields no packed grape bunches"


def test_berry_precool() -> None:
    # 6% mould on 18 t leaves 16.92 t, billing 17 t at 4120.00
    # less precooling on 18 t at 186.00; 42300 punnets at 0.48.
    assert berry_precool_cents(18_000_000, 600, 412_000, 18_600, 400, 48) == (
        7_004_000 - 334_800 + 2_030_400
    )
    with pytest.raises(DomainError) as caught:
        berry_precool_cents(18_000_000, 10_000, 412_000, 18_600, 400, 48)
    assert caught.value.message == "mould share leaves no sound berries"


def test_fruit_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        banana_cluster_packout_cents(48_000_000, 8200, -1, 250, 18_000, 420)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "tonne_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        citrus_juice_yield_cents(60_000_000, 10001, 62000, 2200, 18000, 4500)
    with pytest.raises(DomainError):
        avocado_dry_matter_premium_cents(0, 285000, 2650, 2300, 600, 4000, 135)
