"""Exact outcomes for the allied freight calculators."""

import pytest

from manifestline.calculators_allied import REGISTRY
from manifestline.errors import DomainError, refuse


def _run(name: str, **values: int) -> int | list[int] | None:
    calculator = REGISTRY[name]
    missing = [param for param in calculator.params if param not in values]
    extra = [key for key in values if key not in calculator.params]
    if missing:
        raise refuse("missing_field", f"missing parameters: {', '.join(missing)}")
    if extra:
        raise refuse("unknown_field", f"unknown parameters: {', '.join(extra)}")
    return calculator.func(*(values[param] for param in calculator.params))


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "ballast-treatment-energy",
        "bonded-storage-duty",
        "chassis-pool-hire",
        "crew-change-lodging",
        "cross-dock-handling",
        "defence-escort-personnel",
        "demurrage-tier-charge",
        "empty-repositioning-leg",
        "ftz-duty-deferral",
        "hazmat-surcharge",
        "offshore-supply-day",
        "pallet-pool-balance",
        "pilotage-draught",
        "reefer-plug-days",
        "towage-bollard-pull",
        "transit-guarantee-premium",
    ]
    assert REGISTRY["pilotage-draught"].params == (
        "draught_mm",
        "free_draught_mm",
        "rate_cents",
        "boarding_cents",
    )
    assert REGISTRY["bonded-storage-duty"].params == (
        "value_cents",
        "duty_bp",
        "pallets",
        "weeks",
        "week_cents",
    )


def test_offshore_supply_day() -> None:
    # 12 days at 14500.00, weather allowance 10%, fuel 3200.00.
    assert (
        _run(
            "offshore-supply-day", days=12, day_cents=1_450_000, fuel_cents=320_000, weather_bp=1000
        )
        == 17_400_000 - 1_740_000 + 320_000
    )
    assert (
        _run("offshore-supply-day", days=1, day_cents=100_000, fuel_cents=0, weather_bp=10000) == 0
    )
    with pytest.raises(DomainError) as caught:
        _run("offshore-supply-day", days=1, day_cents=100, fuel_cents=0, weather_bp=10001)
    assert caught.value.code == "bad_value"


def test_towage_bollard_pull() -> None:
    # 65 t pull, 4 hours at 42.00 per tonne-hour, night uplift 25%.
    assert (
        _run("towage-bollard-pull", pull_tonnes=65, hours=4, rate_cents=4200, night_bp=2500)
        == 1_092_000 + 273_000
    )
    assert (
        _run("towage-bollard-pull", pull_tonnes=40, hours=2, rate_cents=3000, night_bp=0) == 240_000
    )


def test_pilotage_draught_rounds_up() -> None:
    # 12.55 m against 11.00 m free: 16 started 100 mm units at 85.00.
    assert (
        _run(
            "pilotage-draught",
            draught_mm=12550,
            free_draught_mm=11000,
            rate_cents=8500,
            boarding_cents=120_000,
        )
        == 16 * 8500 + 120_000
    )
    assert (
        _run(
            "pilotage-draught",
            draught_mm=9000,
            free_draught_mm=11000,
            rate_cents=8500,
            boarding_cents=120_000,
        )
        == 120_000
    )
    with pytest.raises(DomainError):
        _run("pilotage-draught", draught_mm=0, free_draught_mm=0, rate_cents=8500, boarding_cents=0)


def test_empty_repositioning_leg() -> None:
    # 80 empties, 420 km at 0.35, volume rebate 12%.
    assert (
        _run("empty-repositioning-leg", empties=80, kilometres=420, rate_cents=35, rebate_bp=1200)
        == 1_176_000 - 141_120
    )
    assert (
        _run("empty-repositioning-leg", empties=0, kilometres=420, rate_cents=35, rebate_bp=1200)
        == 0
    )


def test_pallet_pool_balance() -> None:
    # 500 issued, 320 returned, 14 days at 0.12 on the 180 balance.
    assert (
        _run("pallet-pool-balance", issued=500, returned=320, days=14, day_cents=12)
        == 180 * 14 * 12
    )
    assert _run("pallet-pool-balance", issued=320, returned=320, days=14, day_cents=12) == 0
    with pytest.raises(DomainError) as caught:
        _run("pallet-pool-balance", issued=100, returned=101, days=1, day_cents=12)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "returned pallets cannot exceed issued pallets",
    )


def test_hazmat_surcharge() -> None:
    # Freight 9600.00 at 18% class share, 160 packages at 6.50.
    assert (
        _run(
            "hazmat-surcharge",
            freight_cents=960_000,
            class_bp=1800,
            packages=160,
            package_cents=650,
        )
        == 172_800 + 104_000
    )
    with pytest.raises(DomainError):
        _run("hazmat-surcharge", freight_cents=100, class_bp=500, packages=0, package_cents=650)


def test_transit_guarantee_premium_floor() -> None:
    # Ceiling 30000.00 at 1.5% premium, floor 250.00, admin 75.00.
    assert (
        _run(
            "transit-guarantee-premium",
            ceiling_cents=3_000_000,
            premium_bp=150,
            minimum_cents=25_000,
            admin_cents=7500,
        )
        == 45_000 + 7500
    )
    assert (
        _run(
            "transit-guarantee-premium",
            ceiling_cents=1_000_000,
            premium_bp=150,
            minimum_cents=25_000,
            admin_cents=7500,
        )
        == 25_000 + 7500
    )


def test_ftz_duty_deferral() -> None:
    # Duty 48000.00 deferred 6 months at 9% annual, handling 320.00.
    assert (
        _run(
            "ftz-duty-deferral",
            duty_cents=4_800_000,
            months=6,
            annual_bp=900,
            handling_cents=32_000,
        )
        == 432_000 * 6 // 12 + 32_000
    )
    assert (
        _run("ftz-duty-deferral", duty_cents=4_800_000, months=12, annual_bp=900, handling_cents=0)
        == 432_000
    )


def test_ballast_treatment_energy() -> None:
    # 8500 cbm at 1.40, efficiency saving 8%, energy 1860.00.
    assert _run(
        "ballast-treatment-energy",
        volume_cbm=8500,
        rate_cents=140,
        energy_cents=186_000,
        efficiency_bp=800,
    ) == (1_190_000 - 95_200 + 186_000)
    with pytest.raises(DomainError):
        _run(
            "ballast-treatment-energy",
            volume_cbm=0,
            rate_cents=140,
            energy_cents=0,
            efficiency_bp=0,
        )


def test_crew_change_lodging() -> None:
    # 14 crew, 3 nights at 95.00 plus 38.00 meals per night.
    assert (
        _run("crew-change-lodging", crew=14, nights=3, night_cents=9500, meals_cents=3800)
        == 14 * 3 * 13_300
    )
    assert _run("crew-change-lodging", crew=14, nights=0, night_cents=9500, meals_cents=3800) == 0


def test_defence_escort_personnel() -> None:
    # 18 personnel, 5 days at 240.00, hazard uplift 20%.
    assert (
        _run("defence-escort-personnel", personnel=18, days=5, day_cents=24_000, hazard_bp=2000)
        == 2_160_000 + 432_000
    )
    with pytest.raises(DomainError):
        _run("defence-escort-personnel", personnel=0, days=5, day_cents=24_000, hazard_bp=0)


def test_reefer_plug_days() -> None:
    # 120 plugs, 9 days at 18.50, power surcharge 15%.
    assert (
        _run("reefer-plug-days", plugs=120, days=9, day_cents=1850, power_bp=1500)
        == 1_998_000 + 299_700
    )
    assert _run("reefer-plug-days", plugs=0, days=9, day_cents=1850, power_bp=1500) == 0


def test_demurrage_tier_charge() -> None:
    # 11 days: first 5 at 75.00, remaining 6 at 140.00.
    assert (
        _run("demurrage-tier-charge", days=11, tier_days=5, first_cents=7500, second_cents=14_000)
        == 5 * 7500 + 6 * 14_000
    )
    assert (
        _run("demurrage-tier-charge", days=3, tier_days=5, first_cents=7500, second_cents=14_000)
        == 22_500
    )
    assert (
        _run("demurrage-tier-charge", days=0, tier_days=5, first_cents=7500, second_cents=14_000)
        == 0
    )


def test_chassis_pool_hire() -> None:
    # 40 chassis, 18 used days at 22.00, 6 idle days at 40% of rate.
    assert _run(
        "chassis-pool-hire", chassis=40, used_days=18, idle_days=6, day_cents=2200, idle_bp=4000
    ) == 40 * (39_600 + 5280)
    assert (
        _run(
            "chassis-pool-hire", chassis=40, used_days=18, idle_days=0, day_cents=2200, idle_bp=4000
        )
        == 40 * 39_600
    )


def test_cross_dock_handling() -> None:
    # 260 pallets at 9.75, 3400 cartons at 0.85, sort surcharge 10%.
    assert _run(
        "cross-dock-handling",
        pallets=260,
        pallet_cents=975,
        cartons=3400,
        carton_cents=85,
        sort_bp=1000,
    ) == (253_500 + 289_000 + 54_250)
    assert (
        _run(
            "cross-dock-handling",
            pallets=0,
            pallet_cents=975,
            cartons=0,
            carton_cents=85,
            sort_bp=1000,
        )
        == 0
    )


def test_bonded_storage_duty() -> None:
    # Value 96000.00 at 12% duty, 480 pallets for 6 weeks at 11.00.
    assert (
        _run(
            "bonded-storage-duty",
            value_cents=9_600_000,
            duty_bp=1200,
            pallets=480,
            weeks=6,
            week_cents=1100,
        )
        == 1_152_000 + 3_168_000
    )
    assert (
        _run(
            "bonded-storage-duty",
            value_cents=9_600_000,
            duty_bp=0,
            pallets=0,
            weeks=6,
            week_cents=1100,
        )
        == 0
    )


def test_allied_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        _run("reefer-plug-days", plugs=-1, days=9, day_cents=1850, power_bp=1500)
    assert (caught.value.code, caught.value.message) == ("bad_value", "plugs cannot be negative")
    with pytest.raises(DomainError) as caught:
        _run(
            "cross-dock-handling",
            pallets=10,
            pallet_cents=975,
            cartons=10,
            carton_cents=85,
            sort_bp=10001,
        )
    assert caught.value.code == "bad_value"
    with pytest.raises(DomainError) as caught:
        _run("chassis-pool-hire", chassis=40, used_days=18, idle_days=6, day_cents=2200)
    assert (caught.value.code, caught.value.message) == (
        "missing_field",
        "missing parameters: idle_bp",
    )
    with pytest.raises(DomainError) as caught:
        _run(
            "crew-change-lodging",
            crew=14,
            nights=3,
            night_cents=9500,
            meals_cents=3800,
            hotel_cents=9500,
        )
    assert (caught.value.code, caught.value.message) == (
        "unknown_field",
        "unknown parameters: hotel_cents",
    )
    with pytest.raises(DomainError):
        _run("demurrage-tier-charge", days=11, tier_days=0, first_cents=7500, second_cents=14_000)
    with pytest.raises(DomainError):
        _run("ftz-duty-deferral", duty_cents=100, months=0, annual_bp=900, handling_cents=0)
