"""Exact outcomes for the round-six terminal and equipment calculators.

The functions are called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY`` (and so the CLI dispatch), after
which these cases can move to ``calculators.run`` unchanged.
"""

import pytest

from manifestline.calculators_consumer_equipment import (
    REGISTRY,
    beverage_case_deposit_cents,
    chassis_overstay_cents,
    cosmetics_dg_cents,
    dry_dock_blocking_cents,
    footwear_carton_cents,
    inland_depot_cents,
    lng_terminal_cents,
    oil_spill_response_cents,
    port_state_inspection_cents,
    rail_wagon_mileage_cents,
    shore_power_cents,
    vessel_charter_cents,
)
from manifestline.errors import DomainError


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "beverage-case-deposit",
        "chassis-pool-overstay",
        "cosmetics-dangerous-goods",
        "dry-dock-blocking",
        "footwear-carton-peak",
        "inland-depot-storage",
        "lng-terminal-regas",
        "oil-spill-response",
        "port-state-inspection",
        "rail-wagon-mileage",
        "shore-power-connection",
        "vessel-charter-hire",
    ]
    assert REGISTRY["rail-wagon-mileage"].params == (
        "wagons",
        "kilometres",
        "empty_km",
        "km_cents",
        "empty_bp",
    )
    assert REGISTRY["lng-terminal-regas"].params == (
        "grams",
        "tonne_cents",
        "sendout_days",
        "day_cents",
        "boiloff_bp",
    )


def test_beverage_case_deposit() -> None:
    # 8500 cases at 4.20; 580 unreturned empties keep the 1.80 deposit.
    assert beverage_case_deposit_cents(8500, 420, 7920, 180) == 3_570_000 + 580 * 180
    assert beverage_case_deposit_cents(8500, 420, 8500, 180) == 3_570_000
    with pytest.raises(DomainError) as caught:
        beverage_case_deposit_cents(8500, 420, 8501, 180)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "returned cases cannot exceed total cases",
    )


def test_cosmetics_dangerous_goods() -> None:
    # 3200 cartons at 9.65, 1150 aerosol at 4.10, insurance 0.85% of value.
    assert cosmetics_dg_cents(3200, 965, 1150, 410, 48_000_000, 85) == (
        3_088_000 + 471_500 + 408_000
    )
    with pytest.raises(DomainError):
        cosmetics_dg_cents(3200, 965, 3201, 410, 48_000_000, 85)


def test_footwear_carton_peak() -> None:
    # 24000 pairs at 3.15 plus 10% peak; 2000 cartons at 5.40 flat.
    assert footwear_carton_cents(24000, 315, 2000, 540, 1000) == (7_560_000 + 1_080_000 + 756_000)
    assert footwear_carton_cents(24000, 315, 0, 540, 0) == 7_560_000


def test_rail_wagon_mileage() -> None:
    # Per wagon: 12300 loaded km at 0.38, 6200 empty km at 40% of rate.
    assert rail_wagon_mileage_cents(42, 18500, 6200, 38, 4000) == 42 * (467_400 + 94_240)
    assert rail_wagon_mileage_cents(42, 18500, 0, 38, 4000) == 42 * 703_000
    with pytest.raises(DomainError):
        rail_wagon_mileage_cents(42, 18500, 18501, 38, 4000)


def test_chassis_pool_overstay() -> None:
    # 15 overstay days: first 7 at 18.00, remaining 8 at 32.00, 65 chassis.
    assert chassis_overstay_cents(65, 4, 19, 1800, 3200) == 65 * (7 * 1800 + 8 * 3200)
    assert chassis_overstay_cents(65, 4, 4, 1800, 3200) == 0
    assert chassis_overstay_cents(65, 4, 9, 1800, 3200) == 65 * 5 * 1800


def test_inland_depot_storage() -> None:
    # 340 boxes, 23 days at 14.50, customs 5% on storage; 680 lifts at 78.00.
    assert inland_depot_cents(340, 23, 1450, 680, 7800, 500) == (11_339_000 + 566_950 + 5_304_000)
    with pytest.raises(DomainError):
        inland_depot_cents(0, 23, 1450, 680, 7800, 500)


def test_dry_dock_blocking_rounds_up() -> None:
    # 184.2 m bills 185 m for 12 days at 42.00; 240 blocks at 185.00.
    assert dry_dock_blocking_cents(184_200, 4200, 12, 240, 18500) == (185 * 12 * 4200 + 240 * 18500)
    assert dry_dock_blocking_cents(184_000, 4200, 12, 0, 18500) == 184 * 12 * 4200


def test_vessel_charter_hire() -> None:
    # 45 days at 28500.00, commission 1.25%, off-hire 36 hours at 950.00.
    assert vessel_charter_cents(45, 2_850_000, 36, 95_000, 125) == (
        128_250_000 + 1_603_125 - 3_420_000
    )
    with pytest.raises(DomainError) as caught:
        vessel_charter_cents(1, 100_000, 2, 95_000, 0)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "off-hire credit cannot exceed charter hire",
    )


def test_port_state_inspection() -> None:
    # 14 deficiencies at 750.00 with 20% repeat uplift; 3 detention days.
    assert port_state_inspection_cents(14, 75_000, 3, 1_250_000, 2000) == (
        1_050_000 + 210_000 + 3_750_000
    )
    assert port_state_inspection_cents(0, 75_000, 0, 1_250_000, 2000) == 0
    with pytest.raises(DomainError):
        port_state_inspection_cents(0, 75_000, 1, 1_250_000, 2000)


def test_oil_spill_response() -> None:
    # 2450 m boom at 68.50; 18 skimmer days at 9400.00 less 35% recovery.
    assert oil_spill_response_cents(2_450_000, 6850, 18, 940_000, 3500) == (
        16_782_500 + 16_920_000 - 5_922_000
    )
    assert oil_spill_response_cents(999, 6850, 1, 940_000, 10000) == 6850


def test_shore_power_connection() -> None:
    # 486000 kWh at 0.18 plus 15% peak; 74 connection hours at 125.00.
    assert shore_power_cents(486_000, 18, 74, 12500, 1500) == (8_748_000 + 1_312_200 + 925_000)
    with pytest.raises(DomainError):
        shore_power_cents(0, 18, 74, 12500, 1500)


def test_lng_terminal_regas() -> None:
    # 62400 t at 185.00 less 1.8% boil-off; 9 send-out days at 24000.00.
    assert lng_terminal_cents(62_400_000_000, 18500, 9, 2_400_000, 180) == (
        1_154_400_000 - 20_779_200 + 21_600_000
    )
    assert lng_terminal_cents(1, 18500, 0, 2_400_000, 0) == 18500


def test_round6b_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        footwear_carton_cents(24000, 315, 2000, 540, 10001)
    assert caught.value.code == "bad_value"
    with pytest.raises(DomainError) as caught:
        chassis_overstay_cents(65, 4, -1, 1800, 3200)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "days cannot be negative",
    )
    with pytest.raises(DomainError):
        lng_terminal_cents(1000, 18500, 9, 2_400_000, -1)
