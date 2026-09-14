"""Exact outcomes for the round-six freight calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_marine_works import (
    REGISTRY,
    canal_transit_toll_cents,
    equine_air_stall_cents,
    fertilizer_bagging_cents,
    floriculture_cold_chain_cents,
    livestock_voyage_cents,
    offshore_wind_install_cents,
    plastic_resin_silo_cents,
    polar_ice_escort_cents,
    seafood_reefer_cents,
    subsea_cable_lay_cents,
    sugar_bulk_storage_cents,
    tyre_stack_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "canal-transit-toll",
        "equine-air-stall",
        "fertilizer-bagging",
        "floriculture-cold-chain",
        "livestock-voyage-feed",
        "offshore-wind-install",
        "plastic-resin-silo",
        "polar-ice-escort",
        "seafood-reefer-cartons",
        "subsea-cable-lay",
        "sugar-bulk-storage",
        "tyre-stack-disposal",
    ]
    assert REGISTRY["canal-transit-toll"].params == (
        "tonnage_t",
        "tonne_cents",
        "beam_mm",
        "free_beam_mm",
        "excess_cents",
    )
    assert REGISTRY["equine-air-stall"].params == (
        "horses",
        "stall_cents",
        "grooms",
        "days",
        "groom_day_cents",
        "quarantine_bp",
    )


def test_offshore_wind_install() -> None:
    # 8 lifts at 25000.00; 26 vessel days at 40000.00 less 15% weather.
    assert offshore_wind_install_cents(8, 2_500_000, 26, 4_000_000, 1500) == (
        20_000_000 + 104_000_000 - 15_600_000
    )
    assert offshore_wind_install_cents(1, 100_000, 1, 100_000, 10000) == 100_000
    with pytest.raises(DomainError) as caught:
        offshore_wind_install_cents(1, 100, 1, 100, 10001)
    assert caught.value.code == "bad_value"


def test_subsea_cable_lay_rounds_up() -> None:
    # 42.35 km bills 43 km at 12000.00, burial 20%, 6 splices at 4500.00.
    assert subsea_cable_lay_cents(42_350_000, 1_200_000, 2000, 6, 450_000) == (
        51_600_000 + 10_320_000 + 2_700_000
    )
    assert subsea_cable_lay_cents(1_000_000, 1_200_000, 0, 0, 450_000) == 1_200_000


def test_canal_transit_toll() -> None:
    # 38000 t at 8.50; beam 16.70 m over free: 167 units at 120.00.
    assert canal_transit_toll_cents(38000, 850, 48900, 32200, 12000) == (32_300_000 + 167 * 12000)
    assert canal_transit_toll_cents(38000, 850, 30000, 32200, 12000) == 32_300_000
    with pytest.raises(DomainError):
        canal_transit_toll_cents(0, 850, 48900, 32200, 12000)


def test_polar_ice_escort() -> None:
    # 2400 km at 95.00 plus 25% ice share; 9 escort days at 8500.00.
    assert polar_ice_escort_cents(2400, 9500, 2500, 9, 850_000) == (
        22_800_000 + 5_700_000 + 7_650_000
    )
    assert polar_ice_escort_cents(2400, 9500, 0, 0, 850_000) == 22_800_000


def test_livestock_voyage_feed() -> None:
    # 1200 head at 185.00; 86.4 t fodder bills 87 t at 420.00; vet 9500.00.
    assert livestock_voyage_cents(1200, 18500, 86_400_000, 42000, 950_000) == (
        22_200_000 + 87 * 42000 + 950_000
    )
    assert livestock_voyage_cents(1200, 18500, 0, 42000, 0) == 22_200_000


def test_fertilizer_bagging() -> None:
    # 48.25 t in 50 kg bags is 965 bags at 36.50, less 4% caking.
    assert fertilizer_bagging_cents(48_250_000, 50_000, 3650, 400) == 3_522_250 - 140_890
    assert fertilizer_bagging_cents(50_000, 50_000, 3650, 0) == 3650
    with pytest.raises(DomainError):
        fertilizer_bagging_cents(48_250_000, 0, 3650, 400)


def test_sugar_bulk_storage() -> None:
    # 12750 t at 28.50 plus 6 weeks storage at 0.95 per tonne-week.
    assert sugar_bulk_storage_cents(12_750_000_000, 2850, 6, 95) == (36_337_500 + 12750 * 6 * 95)
    assert sugar_bulk_storage_cents(1, 2850, 0, 95) == 2850


def test_plastic_resin_silo() -> None:
    # 18450 kg at 1.40 less 3% contamination; 14 silo days at 225.00.
    assert plastic_resin_silo_cents(18_450_000, 140, 14, 22500, 300) == (
        2_583_000 - 77_490 + 315_000
    )
    assert plastic_resin_silo_cents(1000, 140, 0, 22500, 0) == 140


def test_tyre_stack_disposal() -> None:
    # 4200 at 6.85 plus 380 oversize at 9.40, disposal levy 6% on both.
    assert tyre_stack_cents(4200, 685, 380, 940, 600) == 3_234_200 + 194_052
    with pytest.raises(DomainError) as caught:
        tyre_stack_cents(100, 685, 101, 940, 600)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "oversize tyres cannot exceed total tyres",
    )


def test_equine_air_stall() -> None:
    # 18 stalls at 4850.00, 6 grooms for 4 days at 320.00, quarantine 12%.
    assert equine_air_stall_cents(18, 485_000, 6, 4, 32000, 1200) == (
        8_730_000 + 768_000 + 1_047_600
    )
    assert equine_air_stall_cents(18, 485_000, 0, 4, 32000, 0) == 8_730_000


def test_floriculture_cold_chain() -> None:
    # 95000 stems at 0.38 less 7% shrink; 11 pre-cool hours at 185.00.
    assert floriculture_cold_chain_cents(95000, 38, 11, 18500, 700) == (
        3_610_000 - 252_700 + 203_500
    )
    with pytest.raises(DomainError):
        floriculture_cold_chain_cents(0, 38, 11, 18500, 700)


def test_seafood_reefer_cartons() -> None:
    # 6400 cartons at 12.75; frozen 4800 carry 9%; ice 2400.00.
    assert seafood_reefer_cents(6400, 1275, 4800, 900, 240_000) == (8_160_000 + 550_800 + 240_000)
    with pytest.raises(DomainError):
        seafood_reefer_cents(6400, 1275, 6401, 900, 240_000)


def test_round6_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        polar_ice_escort_cents(2400, -1, 2500, 9, 850_000)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "km_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        livestock_voyage_cents(0, 18500, 0, 42000, 0)
    with pytest.raises(DomainError):
        sugar_bulk_storage_cents(1000, 2850, 6, -95)
