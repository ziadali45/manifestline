"""Exact outcomes for the marine and intermodal calculators."""

import pytest

from manifestline import calculators
from manifestline.errors import DomainError


def _run(name: str, **values: int) -> int | list[int] | None:
    return calculators.run(name, values)


def test_barge_tonne_km() -> None:
    assert _run("barge-tonne-km", tonnes=1200, kilometres=340, rate_cents=2, lock_cents=45000) == (
        1200 * 340 * 2 + 45000
    )


def test_short_sea_slot() -> None:
    # 40 slots at 185.00, bunker 12%, peak 5% on the gross.
    assert _run("short-sea-slot", slots=40, base_cents=18500, bunker_bp=1200, peak_bp=500) == (
        740000 + 88800 + 37000
    )


def test_ro_ro_lane_metres() -> None:
    assert _run("ro-ro-lane-metres", vehicles=25, length_mm=4600, gap_mm=600) == (
        25 * 4600 + 24 * 600
    )
    assert _run("ro-ro-lane-metres", vehicles=0, length_mm=4600, gap_mm=600) == 0
    assert _run("ro-ro-lane-metres", vehicles=1, length_mm=4600, gap_mm=600) == 4600


def test_intermodal_lift() -> None:
    assert (
        _run("intermodal-lift", lifts=60, lift_cents=4200, storage_days=3, day_cents=900)
        == 60 * 4200 + 60 * 3 * 900
    )


def test_agency_disbursement_floor() -> None:
    assert _run("agency-disbursement", port_cents=800000, agency_bp=250, minimum_cents=15000) == (
        20000
    )
    assert _run("agency-disbursement", port_cents=100000, agency_bp=250, minimum_cents=15000) == (
        15000
    )


def test_bunker_stem() -> None:
    # 450 t at 612.00, delivery 8500.00, levy 1.5% of fuel value.
    assert (
        _run("bunker-stem", tonnes=450, price_cents=61200, delivery_cents=850000, levy_bp=150)
        == 450 * 61200 + 850000 + 413100
    )


def test_salvage_award() -> None:
    assert _run("salvage-award", salved_cents=40000000, award_bp=1800, expenses_cents=250000) == (
        7200000 + 250000
    )
    with pytest.raises(DomainError):
        _run("salvage-award", salved_cents=100, award_bp=10001, expenses_cents=0)


def test_offshore_day_rate() -> None:
    # 20 days, 25% weather standby at 60% of the 18000.00 day rate.
    assert (
        _run("offshore-day-rate", days=20, day_cents=1800000, weather_bp=2500, standby_bp=6000)
        == 15 * 1800000 + 5 * 1080000
    )
    with pytest.raises(DomainError):
        _run("offshore-day-rate", days=20, day_cents=100, weather_bp=10001, standby_bp=0)


def test_towage_minimum() -> None:
    assert _run(
        "towage", bollard_pull_tonnes=65, hours=4, hour_cents=2900, minimum_cents=500000
    ) == (65 * 4 * 2900)
    assert _run(
        "towage", bollard_pull_tonnes=10, hours=1, hour_cents=900, minimum_cents=500000
    ) == (500000)


def test_pilotage() -> None:
    # 42000 GT at 0.85, night uplift 25%, boarding 1200.00.
    assert (
        _run("pilotage", gross_tonnage=42000, rate_cents=85, night_bp=2500, boarding_cents=120000)
        == 3570000 + 892500 + 120000
    )


def test_empty_reposition() -> None:
    assert _run("empty-reposition", empties=140, leg_cents=32000, triangulated_bp=3000) == (
        4480000 - 1344000
    )
    with pytest.raises(DomainError):
        _run("empty-reposition", empties=1, leg_cents=100, triangulated_bp=10001)


def test_pallet_pool_loss_rounds_up() -> None:
    # 1000 pallets, 30 days at 0.12, 2.5% loss at 18.00 replacement.
    assert (
        _run("pallet-pool", pallets=1000, days=30, day_cents=12, loss_bp=250, unit_cents=1800)
        == 360000 + 25 * 1800
    )
    assert _run("pallet-pool", pallets=10, days=1, day_cents=12, loss_bp=100, unit_cents=1800) == (
        120 + 1800
    )


def test_dg_handling() -> None:
    assert (
        _run("dg-handling", packages=320, class_cents=1450, segregation_bp=1000, docs_cents=7500)
        == 464000 + 46400 + 7500
    )


def test_transit_guarantee() -> None:
    # Duty 25000.00, VAT 20% on duty, guarantee at 100% of exposure.
    assert _run("transit-guarantee", duty_cents=2500000, vat_bp=2000, guarantee_bp=10000) == (
        3000000
    )
    assert _run("transit-guarantee", duty_cents=100001, vat_bp=0, guarantee_bp=5000) == 50001


def test_ftz_storage() -> None:
    assert (
        _run("ftz-storage", pallets=480, weeks=6, week_cents=1100, manipulation_cents=96000)
        == 480 * 6 * 1100 + 96000
    )


def test_ballast_treatment() -> None:
    assert _run("ballast-treatment", volume_m3=8500, rate_cents=140, sampling_cents=65000) == (
        1190000 + 65000
    )


def test_crew_change() -> None:
    # 14 crew, fare 620.00 + hotel 180.00, agency fee 8%.
    assert _run("crew-change", crew=14, fare_cents=62000, hotel_cents=18000, agency_bp=800) == (
        1120000 + 89600
    )


def test_defence_escort() -> None:
    assert (
        _run(
            "defence-escort",
            vehicles=6,
            escort_cents=450000,
            insurance_bp=120,
            cargo_cents=90000000,
        )
        == 2700000 + 1080000
    )


def test_marine_utilisation() -> None:
    assert _run("marine-utilisation", used=730, capacity=1000) == 7300
    assert _run("marine-utilisation", used=10, capacity=0) is None


def test_marine_refusals() -> None:
    with pytest.raises(DomainError):
        _run("barge-tonne-km", tonnes=-1, kilometres=10, rate_cents=2, lock_cents=0)
    with pytest.raises(DomainError):
        _run("bunker-stem", tonnes=0, price_cents=100, delivery_cents=0, levy_bp=0)
    with pytest.raises(DomainError):
        _run("towage", bollard_pull_tonnes=0, hours=1, hour_cents=100, minimum_cents=0)
    with pytest.raises(DomainError):
        calculators.run("barge-tonne-km", {"tonnes": 1})
