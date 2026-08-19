"""Exact outcomes for the secure cargo calculators.

Called directly: integration wires ``REGISTRY`` into
``manifestline.calculators.REGISTRY``.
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


def test_registry_names_and_params() -> None:
    assert sorted(REGISTRY) == [
        "blood-component-freight",
        "bullion-insured-freight",
        "currency-vault-freight",
        "gemstone-parcel-freight",
        "organ-perfusion-freight",
        "vaccine-ultracold-freight",
        "watch-jewellery-freight",
    ]
    assert REGISTRY["vaccine-ultracold-freight"].params == (
        "shipper_count",
        "shipper_cents",
        "dry_ice_grams",
        "dry_ice_kg_cents",
        "excursion_bp",
        "threshold_bp",
        "logger_cents",
    )


def test_vaccine_ultracold_freight() -> None:
    # 480 shippers at 32.00, 126 started dry-ice kilograms at 14.50
    # and a 2.75 logger per shipper.
    assert vaccine_ultracold_freight_cents(480, 3200, 125_500, 1450, 120, 300, 275) == (
        1_536_000 + 182_700 + 132_000
    )
    # An excursion exactly at the threshold still releases.
    assert vaccine_ultracold_freight_cents(12, 3200, 1000, 1450, 300, 300, 275) == 43_150
    with pytest.raises(DomainError) as caught:
        vaccine_ultracold_freight_cents(480, 3200, 125_500, 1450, 301, 300, 275)
    assert caught.value.message == "temperature excursion exceeds the release threshold"


def test_blood_component_freight() -> None:
    # 360 coolers at 18.50 plus 840 km at 0.95, a 7.5% urgency share
    # on that base and 420.00 of validation.
    assert blood_component_freight_cents(360, 1850, 840, 95, 750, 42_000) == (
        745_800 + 55_935 + 42_000
    )
    assert blood_component_freight_cents(10, 1850, 100, 95, 0, 0) == 28_000


def test_organ_perfusion_freight() -> None:
    # 24 cases at 125.00 plus nine perfusion hours at 34.00 a case,
    # with a 5% standby share on the base.
    assert organ_perfusion_freight_cents(24, 12_500, 9, 3400, 12, 500) == (1_034_400 + 51_720)
    # Perfusion exactly at the viable window still ships.
    assert organ_perfusion_freight_cents(2, 12_500, 12, 3400, 12, 0) == 106_600
    with pytest.raises(DomainError) as caught:
        organ_perfusion_freight_cents(24, 12_500, 13, 3400, 12, 500)
    assert caught.value.message == "perfusion time exceeds the viable transport window"


def test_currency_vault_freight() -> None:
    # 180 cassettes at 24.00, 0.35% cover on 480,000.00 declared and
    # an 1850.00 escort.
    assert currency_vault_freight_cents(180, 2400, 48_000_000, 35, 185_000) == (
        432_000 + 168_000 + 185_000
    )
    assert currency_vault_freight_cents(5, 2400, 1_000_000, 0, 0) == 12_000


def test_bullion_insured_freight() -> None:
    # 2497.5 kg fine metal at 78.00 a gram carries 0.45% cover;
    # 96 sealed crates at 62.00.
    assert bullion_insured_freight_cents(2_500_000, 9990, 7800, 45, 96, 6200) == (
        87_662_250 + 595_200
    )
    assert bullion_insured_freight_cents(1000, 10_000, 7800, 100, 1, 6200) == 84_200
    with pytest.raises(DomainError) as caught:
        bullion_insured_freight_cents(10, 1, 7800, 45, 96, 6200)
    assert caught.value.message == "fineness yields no fine metal"


def test_gemstone_parcel_freight() -> None:
    # 140 parcels at 31.00, 0.6% cover and 0.25% appraisal on
    # 360,000.00 declared.
    assert gemstone_parcel_freight_cents(140, 3100, 36_000_000, 60, 25) == (
        434_000 + 216_000 + 90_000
    )
    assert gemstone_parcel_freight_cents(4, 3100, 2_000_000, 100, 0) == 32_400
    with pytest.raises(DomainError) as caught:
        gemstone_parcel_freight_cents(140, 3100, 36_000_000, 9000, 2000)
    assert caught.value.message == ("cover and appraisal shares exceed the declared value")


def test_watch_jewellery_freight() -> None:
    # 220 boxes at 14.50 and 260 pieces at 9.80, with 0.55% cover
    # on 280,000.00 declared.
    assert watch_jewellery_freight_cents(220, 1450, 260, 980, 28_000_000, 55) == (
        319_000 + 254_800 + 154_000
    )
    # Exactly one piece per box is allowed.
    assert watch_jewellery_freight_cents(220, 1450, 220, 980, 28_000_000, 55) == 688_600
    with pytest.raises(DomainError) as caught:
        watch_jewellery_freight_cents(220, 1450, 219, 980, 28_000_000, 55)
    assert caught.value.message == "every presentation box must hold at least one piece"


def test_secure_cargo_refusals() -> None:
    with pytest.raises(DomainError) as caught:
        currency_vault_freight_cents(180, -1, 48_000_000, 35, 185_000)
    assert (caught.value.code, caught.value.message) == (
        "bad_value",
        "cassette_cents cannot be negative",
    )
    with pytest.raises(DomainError):
        blood_component_freight_cents(360, 1850, 840, 95, 10_001, 42_000)
    with pytest.raises(DomainError):
        vaccine_ultracold_freight_cents(0, 3200, 125_500, 1450, 120, 300, 275)
