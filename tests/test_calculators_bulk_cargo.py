"""Exact outcomes for the bulk cargo calculators.

Called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
"""

import pytest

from manifestline.calculators_bulk_cargo import (
    REGISTRY,
    alumina_calcination_freight_cents,
    bauxite_available_alumina_cents,
    bitumen_heated_drum_cents,
    ethanol_denatured_freight_cents,
    iron_ore_export_grade_freight_cents,
    sulphur_degassing_freight_cents,
    urea_granule_premium_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "alumina-calcination-freight",
        "bauxite-available-alumina",
        "bitumen-heated-drum",
        "ethanol-denatured-freight",
        "iron-ore-export-grade-freight",
        "sulphur-degassing-freight",
        "urea-granule-premium",
    ]
    assert REGISTRY["iron-ore-export-grade-freight"].params == (
        "ore_grams",
        "iron_bp",
        "reference_bp",
        "tonne_cents",
        "moisture_bp",
        "wagon_grams",
        "wagon_cents",
    )
    assert REGISTRY["bauxite-available-alumina"].params == (
        "ore_grams",
        "alumina_bp",
        "silica_bp",
        "tonne_cents",
        "washing_bp",
        "barge_grams",
        "barge_cents",
    )
    assert REGISTRY["alumina-calcination-freight"].params == (
        "hydrate_grams",
        "yield_bp",
        "tonne_cents",
        "soda_bp",
        "soda_limit_bp",
        "bag_grams",
        "bag_cents",
    )
    assert REGISTRY["urea-granule-premium"].params == (
        "urea_grams",
        "tonne_cents",
        "premium_bp",
        "granule_bp",
        "threshold_bp",
        "moisture_bp",
        "pallet_grams",
        "pallet_cents",
    )
    assert REGISTRY["sulphur-degassing-freight"].params == (
        "sulphur_grams",
        "purity_bp",
        "tonne_cents",
        "degassing_tonne_cents",
        "hopper_grams",
        "hopper_cents",
    )
    assert REGISTRY["bitumen-heated-drum"].params == (
        "bitumen_grams",
        "tonne_cents",
        "heating_bp",
        "polymer_bp",
        "polymer_tonne_cents",
        "drum_grams",
        "drum_cents",
    )
    assert REGISTRY["ethanol-denatured-freight"].params == (
        "ethanol_grams",
        "purity_bp",
        "water_bp",
        "tonne_cents",
        "denaturant_bp",
        "tank_grams",
        "tank_cents",
    )


def test_iron_ore_export_grade_freight() -> None:
    # 80 t at 62% iron against a 58% reference is 85.517 t payable,
    # billing 86 started tonnes at 120.00, less 8% moisture; two
    # started 60 t wagons at 450.00.
    assert iron_ore_export_grade_freight_cents(
        80_000_000, 6200, 5800, 12000, 800, 60_000_000, 45000
    ) == (1_032_000 - 82_560 + 90_000)
    assert iron_ore_export_grade_freight_cents(1_000_000, 5800, 5800, 1000, 0, 1_000_000, 100) == (
        1100
    )
    with pytest.raises(DomainError) as caught:
        iron_ore_export_grade_freight_cents(1000, 1, 10000, 12000, 0, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "iron grade yields no payable ore"
    with pytest.raises(DomainError) as caught:
        iron_ore_export_grade_freight_cents(0, 6200, 5800, 12000, 0, 1000, 100)
    assert caught.value.message == "ore_grams must be positive"
    with pytest.raises(DomainError) as caught:
        iron_ore_export_grade_freight_cents(1_000_000, 10001, 5800, 12000, 0, 1000, 100)
    assert caught.value.message == "iron share cannot exceed 100%"


def test_bauxite_available_alumina() -> None:
    # 100 t at 90.00 with 48% available alumina less 5% reactive
    # silica values at 43%, less 3% washing; five started 20 t
    # barges at 380.00.
    assert bauxite_available_alumina_cents(
        100_000_000, 4800, 500, 9000, 300, 20_000_000, 38000
    ) == (387_000 - 11_610 + 190_000)
    assert bauxite_available_alumina_cents(1_000_000, 10000, 0, 1000, 0, 1_000_000, 100) == 1100
    with pytest.raises(DomainError) as caught:
        bauxite_available_alumina_cents(1_000_000, 4800, 4800, 9000, 0, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "reactive silica consumes the available alumina"
    with pytest.raises(DomainError) as caught:
        bauxite_available_alumina_cents(0, 4800, 500, 9000, 0, 1000, 100)
    assert caught.value.message == "ore_grams must be positive"
    with pytest.raises(DomainError) as caught:
        bauxite_available_alumina_cents(1_000_000, 10001, 0, 9000, 0, 1000, 100)
    assert caught.value.message == "available alumina share cannot exceed 100%"


def test_alumina_calcination_freight() -> None:
    # 150 t hydrate at 65% yield is 97.5 t calcined, billing 98
    # started tonnes at 420.00; 65 big bags of 1.5 t at 26.00.
    assert alumina_calcination_freight_cents(
        150_000_000, 6500, 42000, 320, 400, 1_500_000, 2600
    ) == (4_116_000 + 169_000)
    # Soda exactly at the limit is accepted.
    assert alumina_calcination_freight_cents(1_000_000, 10000, 1000, 0, 0, 1_000_000, 100) == 1100
    with pytest.raises(DomainError) as caught:
        alumina_calcination_freight_cents(1_000_000, 6500, 42000, 401, 400, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "soda content exceeds the calcined alumina limit"
    with pytest.raises(DomainError) as caught:
        alumina_calcination_freight_cents(1000, 1, 42000, 0, 400, 1000, 100)
    assert caught.value.message == "hydrate yields no calcined alumina"
    with pytest.raises(DomainError) as caught:
        alumina_calcination_freight_cents(0, 6500, 42000, 0, 400, 1000, 100)
    assert caught.value.message == "hydrate_grams must be positive"


def test_urea_granule_premium() -> None:
    # 60 t at 380.00 earns the 4% premium at 92% granules against a
    # 90% threshold, less 1% moisture on the premium value; 60
    # one-tonne pallets at 18.00.
    assert urea_granule_premium_cents(60_000_000, 38000, 400, 9200, 9000, 100, 1_000_000, 1800) == (
        2_280_000 + 91_200 - 23_712 + 108_000
    )
    # Granules exactly at the threshold earn the premium.
    assert urea_granule_premium_cents(1_000_000, 1000, 500, 9000, 9000, 0, 1_000_000, 100) == (
        1000 + 50 + 100
    )
    with pytest.raises(DomainError) as caught:
        urea_granule_premium_cents(1_000_000, 38000, 400, 9200, 0, 0, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "granule threshold cannot be zero"
    with pytest.raises(DomainError) as caught:
        urea_granule_premium_cents(0, 38000, 400, 9200, 9000, 0, 1000, 100)
    assert caught.value.message == "urea_grams must be positive"
    with pytest.raises(DomainError) as caught:
        urea_granule_premium_cents(1_000_000, 38000, 10001, 9200, 9000, 0, 1000, 100)
    assert caught.value.message == "granule premium share cannot exceed 100%"


def test_sulphur_degassing_freight() -> None:
    # 90 t at 160.00 and 99.5% purity, less degassing at 12.00 a
    # tonne; two started 60 t hoppers at 520.00.
    assert sulphur_degassing_freight_cents(90_000_000, 9950, 16000, 1200, 60_000_000, 52000) == (
        1_432_800 - 108_000 + 104_000
    )
    assert sulphur_degassing_freight_cents(1_000_000, 10000, 1000, 0, 1_000_000, 100) == 1100
    with pytest.raises(DomainError) as caught:
        sulphur_degassing_freight_cents(1_000_000, 10000, 1000, 2000, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "degassing charges exceed sulphur value"
    with pytest.raises(DomainError) as caught:
        sulphur_degassing_freight_cents(0, 9950, 16000, 0, 1000, 100)
    assert caught.value.message == "sulphur_grams must be positive"
    with pytest.raises(DomainError) as caught:
        sulphur_degassing_freight_cents(1_000_000, 10001, 16000, 0, 1000, 100)
    assert caught.value.message == "sulphur purity share cannot exceed 100%"


def test_bitumen_heated_drum() -> None:
    # 40 t at 520.00 plus a 6% heating surcharge and polymer at 4%
    # of 300.00 a tonne; 200 drums of 200 kg at 14.00.
    assert bitumen_heated_drum_cents(40_000_000, 52000, 600, 400, 30000, 200_000, 1400) == (
        2_080_000 + 124_800 + 48_000 + 280_000
    )
    # Heating and polymer shares totalling 100% are accepted.
    assert bitumen_heated_drum_cents(1_000_000, 1000, 6000, 4000, 1000, 1_000_000, 100) == (
        1000 + 600 + 400 + 100
    )
    with pytest.raises(DomainError) as caught:
        bitumen_heated_drum_cents(1_000_000, 52000, 6000, 4001, 30000, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "heating and polymer shares exceed the bitumen"
    with pytest.raises(DomainError) as caught:
        bitumen_heated_drum_cents(0, 52000, 600, 400, 30000, 1000, 100)
    assert caught.value.message == "bitumen_grams must be positive"
    with pytest.raises(DomainError) as caught:
        bitumen_heated_drum_cents(1_000_000, 52000, 10001, 0, 30000, 1000, 100)
    assert caught.value.message == "heating surcharge share cannot exceed 100%"


def test_ethanol_denatured_freight() -> None:
    # 50 t denatured at 2% is 51 t at 680.00 and 99.5% purity, less
    # 0.3% water; three started 20 t tanks at 460.00.
    assert ethanol_denatured_freight_cents(50_000_000, 9950, 30, 68000, 200, 20_000_000, 46000) == (
        3_450_660 - 10_352 + 138_000
    )
    # Purity and water shares totalling 100% are accepted.
    assert ethanol_denatured_freight_cents(1_000_000, 9700, 300, 1000, 0, 1_000_000, 100) == (
        970 - 29 + 100
    )
    with pytest.raises(DomainError) as caught:
        ethanol_denatured_freight_cents(1_000_000, 9701, 300, 68000, 0, 1000, 100)
    assert caught.value.code == "bad_value"
    assert caught.value.message == "purity and water shares exceed the ethanol"
    with pytest.raises(DomainError) as caught:
        ethanol_denatured_freight_cents(0, 9950, 300, 68000, 0, 1000, 100)
    assert caught.value.message == "ethanol_grams must be positive"
    with pytest.raises(DomainError) as caught:
        ethanol_denatured_freight_cents(1_000_000, 9950, 30, 68000, 10001, 1000, 100)
    assert caught.value.message == "denaturant share cannot exceed 100%"
